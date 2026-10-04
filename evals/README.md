# Evals

A trigger eval checks a skill's `description`.
It must start the skill on the right prompts, and keep it quiet on the wrong ones.
Each `<skill>.json` holds a list of queries and the expected outcome for each one.
The runner checks them against `skills/<skill>/SKILL.md`.

```json
[{ "query": "prompt pengguna", "should_trigger": true }]
```

## Running

```bash
./evals/run.sh                              # every eval set
./evals/run.sh evals/linux-sysadmin.json    # one of them
```

`run.sh` calls `scripts/run_eval.py` from the [skill-creator](https://github.com/anthropics/claude-code) plugin.
Set `SKILL_CREATOR` if the plugin lives somewhere else.

By default the runner sends each query to `claude -p` three times.
A full pass therefore costs real tokens and several minutes.
For a cheaper or stricter run, call `run_eval.py` yourself with `--runs-per-query`, `--model`, or `--trigger-threshold`.
`run.sh` itself takes file paths only.

A query passes when it triggers in at least half the runs.
A query with `should_trigger` set to `false` passes when it stays below that rate.
The runner prints the results as JSON, one block per skill.

## Notes

A skill that runs on demand only has no eval set.
`tf-u-talking-about` sets `disable-model-invocation: true`, so it has no automatic triggering to measure.

The negative cases are near misses on purpose.
One eval set asks a DSpace database question against the DSpace API skill, and another asks an Alpine question against the Linux skill.
Descriptions overlap and misfire exactly there.
