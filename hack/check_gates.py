#!/usr/bin/env python3
"""Every chart declares the number of critical actions written here (none only on purpose), and every gated capability names the chart's own kind,
grants what it gates, and has a usable label and level.

Usage: check_gates.py values.yaml                  check the file
       check_gates.py --self-test values.yaml      also plant each fault and require the check to refuse it
"""
import copy
import re
import sys

import yaml

# How many capabilities of each chart carry a `gate`. Change it together with the chart: a gate lost or added by accident is then refused.
# test-critical-action: 2 up to 0.1.x, 0 from 0.2.0.
EXPECTED = {"test-critical-action": 0}
PLURAL = "testcriticalactions"
LEVEL = "urn:krateo:loa:2"
VERBS = {"create", "update", "patch", "delete", "deletecollection", "connect"}


def faults(values, expected=EXPECTED):
    out, gated = [], 0
    for cap in values["blueprintContract"]["capabilities"]:
        gate = cap.get("gate")
        if gate is None:
            continue
        gated += 1
        name = cap.get("name", "?")
        if cap.get("enforcement") != "acr" or cap.get("requiresAcr") != LEVEL:
            out.append(f"{name}: enforcement acr and requiresAcr {LEVEL} are needed")
        label = gate.get("label", "")
        if not 1 <= len(label) <= 160 or re.search(r'["\\;\x00-\x1f\x7f\u2028\u2029]', label):
            out.append(f"{name}: label")
        for op in gate.get("operations", []):
            if op.get("group") != "composition.krateo.io" or op.get("resource") != PLURAL:
                out.append(f"{name}: an operation outside the chart's own kind")
            for verb in op.get("verbs", []):
                granted = any(op.get("group") in r.get("apiGroups", []) and op.get("resource") in r.get("resources", [])
                              and verb in r.get("verbs", []) for r in cap.get("rules", []))
                if verb not in VERBS or not granted:
                    out.append(f"{name}: verb {verb} is not granted by the capability")
    chart = values["blueprintContract"].get("blueprint", {}).get("name")
    if chart not in expected:
        out.append(f"{chart}: not in the list of expected critical actions")
    elif gated != expected[chart]:
        out.append(f"{chart}: {gated} capabilities have a gate, the list says {expected[chart]}")
    return out


def with_sample_gates(values):
    """A copy that declares the two actions of 0.1.x, so that the rules on a gate are tried also while the chart declares none."""
    out = copy.deepcopy(values)
    for cap in out["blueprintContract"]["capabilities"]:
        verbs = {"delete-item": ["delete"], "change-item": ["update", "patch"]}.get(cap["name"])
        if verbs:
            cap["gate"] = {"label": "Sample", "operations": [{"group": "composition.krateo.io", "resource": PLURAL, "verbs": verbs}]}
    return out


def self_test(values):
    name = values["blueprintContract"]["blueprint"]["name"]
    sample, two = with_sample_gates(values), {name: 2}
    if faults(sample, two):
        sys.exit("self-test: the sample with two gates is refused: " + "; ".join(faults(sample, two)))

    def gated(v):
        return [c for c in v["blueprintContract"]["capabilities"] if "gate" in c]

    plants = {
        "another kind": lambda v: gated(v)[0]["gate"]["operations"][0].update(resource="configmaps", group=""),
        "not granted": lambda v: gated(v)[0]["rules"][0].update(verbs=["get"]),
        "label with a quote": lambda v: gated(v)[0]["gate"].update(label='a "b"'),
        "another level": lambda v: gated(v)[0].update(requiresAcr="gold"),
        "one gate lost": lambda v: gated(v)[0].pop("gate"),
        "every gate lost": lambda v: [c.pop("gate") for c in gated(v)],
        "a chart that is not in the list": lambda v: v["blueprintContract"]["blueprint"].update(name="other"),
    }
    for what, plant in plants.items():
        bad = copy.deepcopy(sample)
        plant(bad)
        if not faults(bad, two):
            sys.exit(f"self-test: {what} was not refused")
        print(f"self-test: {what} refused")
    if not faults(values, {name: EXPECTED[name] + 1}):
        sys.exit("self-test: a number that differs from the list was not refused")
    print("self-test: a number that differs from the list refused")


def main():
    with open(sys.argv[-1]) as handle:
        values = yaml.safe_load(handle)
    found = faults(values)
    if found:
        sys.exit("\n".join(found))
    if sys.argv[1] == "--self-test":
        self_test(values)
    print("gates ok")


if __name__ == "__main__":
    main()
