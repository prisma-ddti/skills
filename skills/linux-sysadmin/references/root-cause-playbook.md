# Root-Cause Playbook

A map from a surface symptom to the _non-obvious_ root causes behind it, with the command that confirms each. In every table, the cheapest discriminating check comes first.

## "Disk is full" but the numbers don't add up

| Observation                                                   | Real root cause                                                                             | Confirm                                                        | Fix                                                              |
| ------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------------- |
| `df` says 100% full, `du -xhd1` doesn't account for it        | A deleted file is still held open by a running process; space frees only when the fd closes | `sudo lsof +L1` (link count 0, still open)                     | Restart the holding process; don't just `rm` again               |
| `df` shows space free, writes still fail with `No space left` | **Inode** exhaustion, not bytes — millions of tiny files                                    | `df -i` (IUse% at 100%)                                        | Find and prune the offending dir (often a cache/session/maildir) |
| One filesystem full, others fine                              | A mount you forgot about, or logs/journal unbounded                                         | `du -xhd1 /var \| sort -h \| tail` ; `journalctl --disk-usage` | Rotate logs; cap journal with `SystemMaxUse=`                    |

The `-x` on `du` matters — it stays on one filesystem so a mounted volume doesn't skew the count.

## Service won't start / keeps restarting

| Symptom in `systemctl status` / `journalctl -u`              | Root cause                                                                     | Confirm                                                                                            |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------- |
| `Address already in use`                                     | Stale instance or another daemon holds the port                                | `ss -tlnp \| grep :<port>`                                                                         |
| `Permission denied` reading config/socket, runs fine as root | Service user lacks access, **or** SELinux/AppArmor denial                      | `sudo -u <svcuser> <cmd>` ; `journalctl -b \| grep -iE 'avc\|apparmor'`                            |
| Starts then exits 0/203/217                                  | `ExecStart` path wrong, missing binary, or `User=`/`WorkingDirectory=` invalid | `systemd-analyze verify <unit>` ; `systemctl cat <unit>`                                           |
| Config changes ignored                                       | Edited the unit but never reloaded                                             | `sudo systemctl daemon-reload` then restart                                                        |
| `start request repeated too quickly`                         | Crash loop hitting `StartLimit`; the _real_ error is earlier in the log        | `journalctl -u <unit> --since "10 min ago"` and read the FIRST failure, not the rate-limit message |

The rate-limit message is a symptom of a symptom — always scroll back to the first crash in the cycle.

## Permission denied that root doesn't see → suspect MAC

If it works as root but fails as the service, and Unix permissions look correct, it is almost always SELinux (.rpm) or AppArmor (.deb):

```bash
journalctl -b | grep -iE 'avc|apparmor|denied'   # the denial, with the path/port it wanted
```

- **.rpm / SELinux** — common with a non-default port or path. Fix the label/policy, don't disable enforcement:
    - Custom SSH/web port: `sudo semanage port -a -t <type> -p tcp <port>`
    - Wrong file context after moving files in: `sudo restorecon -Rv /path`
- **.deb / AppArmor** — `sudo aa-status`; adjust the profile under `/etc/apparmor.d/`, reload with `apparmor_parser -r`.

Disabling SELinux/AppArmor "to make it work" hides the real misconfiguration and is the classic symptom-patch to call out.

## "Read-only file system" when the path is clearly writable → the unit's own sandbox

A service fails to write to a directory it owns, Unix permissions are correct, and SELinux/AppArmor show no denial. The cause is often **systemd's own filesystem protection inside the unit** — the daemon's config mounts the path read-only for the service, so the fix is to edit that config, not the filesystem.

The tell is the _error class_: `Read-only file system` (EROFS) with correct ownership points at a read-only mount/sandbox, not at perms — `Permission denied` (EACCES) is the ownership/MAC case above.

```bash
systemctl cat <unit>                                              # see the hardening directives in context
systemctl show <unit> -p ProtectSystem -p ReadOnlyPaths -p ReadWritePaths -p ProtectHome
```

Common culprits: `ProtectSystem=strict` (whole tree read-only), `ProtectSystem=full` (`/usr`, `/boot`, `/etc` read-only), `ReadOnlyPaths=`, or `ProtectHome=`. Fix by carving out exactly the path the service needs to write, via a drop-in override — don't disable the protection wholesale:

```bash
sudo systemctl edit <unit>          # creates an override.conf drop-in
```

```ini
[Service]
ReadWritePaths=/var/lib/myapp /var/log/myapp
```

```bash
sudo systemctl daemon-reload && sudo systemctl restart <unit>
```

Relaxing `ProtectSystem` entirely also "works", but throws away the hardening; `ReadWritePaths=` keeps it and grants only the exception actually needed — the minimal reversible fix.

## SSH: `sshd` won't start, or a valid key is refused

Test config with `sudo sshd -t`, and keep the current session open until a second login works. A custom port on .rpm needs an SELinux label, as in the MAC section above.

| Symptom                                                    | Root cause                                                                              | Confirm                                                                    |
| ---------------------------------------------------------- | --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `Missing privilege separation directory: /run/sshd`        | `sshd` ran outside its unit, and only the unit creates that tmpfs directory             | `ls -ld /run/sshd` ; `systemctl is-active ssh.socket ssh.service`          |
| New `Port` ignored, or `Address already in use` on port 22 | `ssh.socket` owns the listening port, not `sshd_config`                                 | `ss -tlnp \| grep ':22'` shows `systemd` as the holder                     |
| `Permission denied (publickey)` with the correct key       | `StrictModes` ignores keys when the home dir or `~/.ssh` is writable by group or others | `journalctl -u ssh -u sshd \| grep -i 'bad ownership'` ; `ls -ld ~ ~/.ssh` |
| Same refusal on .rpm, modes correct                        | Wrong SELinux label on a copied-in `~/.ssh`                                             | `ls -Z ~/.ssh`                                                             |

**`/run/sshd`** is .deb only; .rpm uses `/usr/share/empty.sshd`. The unit's `RuntimeDirectory=sshd` creates it at start and removes it at stop, so the error hits `sshd -t` after the service stopped, a container without systemd, and `ssh.socket` hosts (Ubuntu 22.10+) before the first connection since boot. For a one-off test, `sudo install -d -m 0755 /run/sshd` is right, since reboot clears it. In a container, create it in the entrypoint. A boot-time `mkdir` hides why `sshd` runs outside its unit.

**Port under `ssh.socket`.** Ubuntu 24.04 reads `Port` and `ListenAddress` on unit reload: `sudo systemctl daemon-reload && sudo systemctl restart ssh.socket`. On 22.10 to 23.10, set `ListenStream=` in a `ssh.socket` drop-in. Restarting `ssh.service` alone keeps the old port.

**Key modes.** `chmod go-w ~ && chmod 700 ~/.ssh && chmod 600 ~/.ssh/authorized_keys`, plus `restorecon -Rv ~/.ssh` on .rpm. Keep `StrictModes` on: it stops anyone who can write to the home dir from planting a key.

## High load / slow box

Distinguish _what kind_ of busy before optimizing anything (`pidstat`/`iostat` come from the `sysstat` package, not installed by default on minimal servers):

| `uptime` load high + ... | Root cause class                                                     | Confirm                                     |
| ------------------------ | -------------------------------------------------------------------- | ------------------------------------------- |
| high `%us` in `top`      | CPU-bound application                                                | `pidstat 1` for the offending PID           |
| high `%wa` (iowait)      | Disk I/O bottleneck, not CPU                                         | `iostat -xz 1 3` (look at `%util`, `await`) |
| load high but CPUs idle  | Processes stuck in **D** state (uninterruptible I/O), often NFS/disk | `ps -eo state,pid,cmd \| grep '^D'`         |
| `%sy` high               | Syscall/interrupt storm, context-switch thrash                       | `vmstat 1` (cs, in columns)                 |

Load average counts runnable _and_ uninterruptible tasks, so a high number with idle CPUs points at I/O, not compute.

## Out of memory / process killed mysteriously

A process vanishing with no app-level error is usually the kernel OOM killer:

```bash
journalctl -k | grep -i 'killed process'    # which PID, and the oom_score that doomed it
```

Root cause is rarely "not enough RAM" alone — look for a leak (RSS growing over time), an unbounded cache, or a missing `MemoryMax=`/cgroup limit letting one service starve the rest. `free -h` showing low free but high `available` is normal (page cache), not a problem.

## Network: "it can't connect"

Walk the layers; stop at the first that fails — that is the root cause, everything below it is consequence:

```bash
ip a                       # 1. does the interface have the expected address?
ip r                       # 2. is there a route (default gateway)?
ping -c3 <gateway>         # 3. L2/L3 to the gateway
dig <name>  +short         # 4. does DNS resolve? (empty = DNS, not the app)
ss -tlnp | grep :<port>    # 5. is the service even listening, and on which address?
curl -sI http://<host>:<port>   # 6. application-layer response
```

Two classic root causes that masquerade as "the app is down":

- Service bound to `127.0.0.1` instead of `0.0.0.0`/a real address — listening, but only to itself. `ss -tlnp` shows the bind address.
- DNS resolves but to a stale/wrong IP — compare `dig` output against the expected host.

## What changed? — the fastest root-cause question

When something worked yesterday and not today, the cause is usually a change, not entropy:

```bash
journalctl --since "yesterday" -p warning      # what the system logged around the break
sudo find /etc -type f -newermt '-2 days' 2>/dev/null   # config files edited recently
rpm -qa --last | head     # (.rpm) recently installed/updated packages
zcat -f /var/log/apt/history.log* | grep -A1 'Start-Date' | tail   # (.deb) recent apt actions
```

Pin the change, and you usually have the cause.
