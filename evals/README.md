# Evals

Trigger evals: does a skill's `description` fire on the prompts it should, and stay quiet on the ones it should not?
Each `<skill>.json` is a list of queries paired with the expected outcome, checked against `skills/<skill>/SKILL.md`.

```json
[{ "query": "prompt pengguna", "should_trigger": true }]
```

## Running

```bash
./evals/run.sh                              # every eval set
./evals/run.sh evals/linux-sysadmin.json    # one of them
```

The runner is `scripts/run_eval.py` from the [skill-creator](https://github.com/anthropics/claude-code) plugin; set `SKILL_CREATOR` if the plugin lives somewhere else.
Each query is sent to `claude -p` three times by default, so a full pass costs real tokens and a few minutes.
For a cheaper or stricter run, call `run_eval.py` yourself with `--runs-per-query`, `--model`, or `--trigger-threshold`; `run.sh` only takes file paths.

A query passes when it triggers in at least half the runs (or stays below that when `should_trigger` is `false`).
Results print as JSON per skill.

## Notes

Skills that only run on demand have no eval set — `tf-u-talking-about` sets `disable-model-invocation: true`, so there is no automatic triggering to measure.
The negative cases are deliberately near misses (a DSpace database question in the DSpace API set, an Alpine question in the Linux set) because that is where descriptions overlap and misfire.
