#!/usr/bin/env bash
# Runs the eval cases under evals/<plugin>/ against plugins/<plugin>/.
# `claude plugin eval` only reads an eval dir inside the plugin root, and these
# cases are not shipped with the plugin, so a copy of the plugin is staged with
# the cases laid over it. Results land in evals/results/<timestamp>/ (ignored).
#   bash evals/run.sh [plugin] [options passed on to `claude plugin eval`]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
plugin="product"
if [[ $# -gt 0 && $1 != -* ]]; then plugin="$1"; shift; fi
stage="$(mktemp -d)"; trap 'rm -rf "$stage"' EXIT
rsync -a "$root/plugins/$plugin/" "$stage/$plugin/"
rsync -a --exclude results "$root/evals/$plugin/" "$stage/$plugin/evals/"
# A run gets an empty home folder, so a PyYAML installed for the user is not
# seen there and every settings script would fail. Lay this machine's copy beside
# the scripts that import it, in the staged copy only; the plugin is untouched.
yaml_dir="$(python3 -c 'import yaml, os; print(os.path.dirname(yaml.__file__))')"
while IFS= read -r dir; do
  rsync -a --exclude '*.so' --exclude __pycache__ "$yaml_dir/" "$dir/yaml/"
done < <(grep -rlE '^\s*(import yaml|from yaml)' "$stage/$plugin" --include='*.py' | xargs -n1 dirname | sort -u)
out="$root/evals/results/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$out"
# --no-publish: the report stays on this machine. --ablation none: one arm, the plugin.
claude plugin eval "$stage/$plugin" --trust-plugin --no-publish --ablation none --keep-temp \
  --allow-tools Bash Write Edit --output-dir "$out" --json "$out/result.json" "$@" || code=$?
# --keep-temp leaves each run's trace where the result names it; copy it beside
# the result, as runs/<case>-<n>.jsonl, so a failure can be read afterwards.
python3 - "$out" <<'PY' || true
import json, os, shutil, sys
out = sys.argv[1]
doc = json.load(open(os.path.join(out, "result.json")))
os.makedirs(os.path.join(out, "runs"), exist_ok=True)
for case in doc.get("cases", []):
    for i, run in enumerate(case.get("arms", {}).get("with", []), 1):
        src = run.get("tracePath") or ""
        if os.path.isfile(src):
            shutil.copy(src, os.path.join(out, "runs", f"{case['name']}-{i}.jsonl"))
PY
echo "results: $out"
exit "${code:-0}"
