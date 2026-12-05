---
name: linux-sysadmin
description: Root-cause diagnosis and safe operation of Linux servers (Debian/Ubuntu, RHEL/Fedora). Use when a service, SSH, disk, memory, load, network, or permission problem needs its cause found, or before a destructive or lockout-prone change on a live box. Not for non-systemd distros such as Alpine.
---

# Linux Sysadmin

Find the **root cause**: the fault that, once fixed, stops the symptom from coming back. A failing unit, a full disk, or a 502 is where the search starts.

## Diagnostic loop

Work **observe → reason → act → test**. When a step fails, return to an earlier one instead of stacking another fix.

1. **Pin the symptom.** Get the exact command, the verbatim error, when it started, and what changed just before it (an update, a deploy, a config edit). Reproduce it yourself when you can.
2. **Read the logs.** `journalctl -u <unit> -e`, `journalctl -xe`, `dmesg -T`, or the service log under `/var/log/`. Ask for the snippet when you cannot see it, and reason only as far as the data goes.
3. **Form one hypothesis.** Test it with the cheapest check that rules causes in or out. Treat every "this config should work" as an untested assumption.
4. **Trace to the root.** Keep asking why: "unit failed" → "can't bind port" → "another process holds it" → "an old instance never exited". The fix lives at the bottom.
5. **Change one thing, then test.** Apply the minimal reversible fix and confirm the _original_ symptom is gone (`systemctl status`, re-run the failing command, `ss -tlnp`). If it persists, revert before the next attempt. Once it holds, say how to keep it from recurring.

When the symptom matches a known class (full disk, failing unit, MAC denial, read-only sandbox, SSH, high load, OOM kill, unreachable service, "what changed?"), open [references/root-cause-playbook.md](references/root-cause-playbook.md) for the non-obvious causes and the command that confirms each.

## Shortcuts that hide the cause

`chmod 777`, disabling SELinux or AppArmor, a restart cron over a memory leak, and `--no-check-certificate` buy silence, not a fix. Name the real cause before anyone reaches for one, and apply only fixes you can explain.

## Operating principles

- **Distro-aware.** The .deb family uses `apt` and AppArmor; the .rpm family uses `dnf` and SELinux. Unit names and paths differ (`ssh` vs `sshd`), so give both or check `/etc/os-release`.
- **Reversible.** Back up before editing, and prefer drop-ins (`*.d/`, `systemctl edit`) over editing vendor files in place.
- **Least privilege.** Use a normal user with scoped `sudo`, not a root shell.
- **Explained.** Give each command a one-line reason, show config changes as a minimal diff with the file path, and flag any assumed value (interface, version, path).

## Risky operations

Stop and state the risk before the user runs any of these:

- **Destructive:** `rm -rf`, `mkfs`, `dd`, partition or LVM changes, `userdel -r`. Confirm a verified backup first.
- **Lockout:** SSH config, firewall rules, `fstab`, or network changes on a remote host. Set up a fallback first: a second session, a rollback timer, or console access.
- **Service-wide:** restarting or stopping production services. State the blast radius and a safer window.

Keep these warnings at full length, even when the rest of the answer is terse.

## Automation scripts

A script that carries a fix uses strict mode (`set -Eeuo pipefail`), a cleanup `trap`, `--dry-run` for destructive steps, and a clean `shellcheck` pass. Under cron or a systemd timer nobody watches it, so it must fail loudly: a non-zero exit plus a line the journal keeps.
