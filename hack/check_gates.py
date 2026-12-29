#!/usr/bin/env python3
"""Every gated capability names this chart's own kind, grants what it gates, and has a usable label and level.

Usage: check_gates.py values.yaml                  check the file
       check_gates.py --self-test values.yaml      also plant each fault and require the check to refuse it
"""
import copy
import re
import sys

import yaml

PLURAL = "testcriticalactions"
LEVEL = "urn:krateo:loa:2"
VERBS = {"create", "update", "patch", "delete", "deletecollection", "connect"}


def faults(values):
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
    if gated == 0:
        out.append("no capability has a gate")
    return out


def main():
    with open(sys.argv[-1]) as handle:
        values = yaml.safe_load(handle)
    found = faults(values)
    if found:
        sys.exit("\n".join(found))
    if sys.argv[1] == "--self-test":
        def first(v):
            return next(c for c in v["blueprintContract"]["capabilities"] if "gate" in c)
        plants = {
            "another kind": lambda c: c["gate"]["operations"][0].update(resource="configmaps", group=""),
            "not granted": lambda c: c["rules"][0].update(verbs=["get"]),
            "label with a quote": lambda c: c["gate"].update(label='a "b"'),
            "another level": lambda c: c.update(requiresAcr="gold"),
        }
        for what, plant in plants.items():
            bad = copy.deepcopy(values)
            plant(first(bad))
            if not faults(bad):
                sys.exit(f"self-test: {what} was not refused")
            print(f"self-test: {what} refused")
    print("gates ok")


if __name__ == "__main__":
    main()
