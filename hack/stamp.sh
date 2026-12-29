#!/usr/bin/env bash
# Copies the chart to a new temporary directory with the CHART_VERSION placeholder stamped, and prints the directory.
# Usage: hack/stamp.sh [version]
set -euo pipefail
src="$(cd "$(dirname "$0")/.." && pwd)/helm/test-critical-action"
out="$(mktemp -d)/test-critical-action"
cp -R "$src" "$out"
sed "s/CHART_VERSION/${1:-0.0.0}/g" "$src/Chart.yaml" > "$out/Chart.yaml"
echo "$out"
