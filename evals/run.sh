#!/usr/bin/env bash
# Trigger evals for the skills in this repo.
# Each evals/<skill>.json is checked against skills/<skill>/SKILL.md.
set -Eeuo pipefail

# The runner itself lives in the skill-creator plugin; override SKILL_CREATOR if yours sits elsewhere.
SKILL_CREATOR="${SKILL_CREATOR:-$HOME/.claude/plugins/marketplaces/claude-plugins-official/plugins/skill-creator/skills/skill-creator}"
RUN_EVAL="$SKILL_CREATOR/scripts/run_eval.py"
if [[ ! -f $RUN_EVAL ]]; then
	echo "run_eval.py not found at $RUN_EVAL — install the skill-creator plugin or set SKILL_CREATOR" >&2
	exit 1
fi

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)

# run_eval.py registers the skill under the nearest .claude/ above its cwd, so give it a throwaway one.
# Without this it would write into the user's global ~/.claude/commands.
work=$(mktemp -d)
mkdir -p "$work/.claude"
trap 'rm -rf -- "$work"' EXIT

# With no argument every eval set runs; otherwise only the files given on the command line.
sets=("$@")
if [[ ${#sets[@]} -eq 0 ]]; then
	sets=("$repo"/evals/*.json)
fi

status=0
for set_file in "${sets[@]}"; do
	name=$(basename -- "$set_file" .json)
	skill="$repo/skills/$name"
	if [[ ! -f $skill/SKILL.md ]]; then
		echo "skip $name — no skills/$name/SKILL.md" >&2
		continue
	fi
	echo "== $name"
	(cd "$work" && PYTHONPATH="$SKILL_CREATOR" python3 "$RUN_EVAL" \
		--eval-set "$set_file" --skill-path "$skill" --verbose) || status=1
done
exit $status
