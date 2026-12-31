#!/usr/bin/env bash
# The note is written as text and nothing else, and a test item cannot carry the contract. Each check is also run on a copy of the chart with
# the protection taken out, where it must notice.
# Usage: hack/check_values.sh <stamped chart directory>
set -euo pipefail
chart="$1"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

render() { # <chart> <note>
  jq -n --arg n "$2" '{note: $n}' > "$work/v.json"
  helm template t "$1" -f "$work/v.json" 2>&1
}
stays_text() { # <chart>: a permitted note comes out as the same text
  local out
  out="$(render "$1" 'Checked: 31.12. (yes), no_1-2')" && grep -qxF '  note: "Checked: 31.12. (yes), no_1-2"' <<< "$out"
}
refused() { # <chart> <note>: refused, because of the note
  local out
  if out="$(render "$1" "$2")"; then return 1; fi
  grep -q 'note' <<< "$out" && grep -qiE 'pattern|length' <<< "$out"
}
bad=('two
lines' '{{ .Release.Name }}' 'a "quote"' 'a \ backslash' "$(printf 'a%.0s' $(seq 121))")
contract_refused() { # <schema>: hidden in the form, and refused on every test item
  jq -e '.properties.blueprintContract | (.title | contains("(should be hidden)")) and any(."x-kubernetes-validations"[]?; .rule == "false")' "$1" > /dev/null
}
die() { echo "::error::$*"; exit 1; }

stays_text "$chart" || die "a permitted note does not come out as the same text"
for n in "${bad[@]}"; do refused "$chart" "$n" || die "this note is not refused for its form: ${n:0:40}"; done
out="$(helm template t "$chart")"
grep -qxF '  note: ""' <<< "$out" || die "without a note the ConfigMap does not hold an empty one"
contract_refused "$chart/values.schema.json" || die "a test item could carry blueprintContract"
echo "ok: the note is text, the contract is not a setting"

cp -R "$chart" "$work/open"
jq 'del(.properties.note.pattern, .properties.note.maxLength)' "$chart/values.schema.json" > "$work/open/values.schema.json"
for n in "${bad[@]}"; do if refused "$work/open" "$n"; then die "planted: without the pattern and the limit the note still counts as refused"; fi; done
cp -R "$chart" "$work/raw"
sed 's/ | quote }}/ }}/' "$chart/templates/configmap.yaml" > "$work/raw/templates/configmap.yaml"
if stays_text "$work/raw"; then die "planted: a note without quotes was not noticed"; fi
jq 'del(.properties.blueprintContract."x-kubernetes-validations")' "$chart/values.schema.json" > "$work/s1.json"
jq '.properties.blueprintContract.title = "Contract"' "$chart/values.schema.json" > "$work/s2.json"
for s in s1 s2; do if contract_refused "$work/$s.json"; then die "planted: a contract that is open or shown was not noticed"; fi; done
echo "ok: the planted faults were noticed"
