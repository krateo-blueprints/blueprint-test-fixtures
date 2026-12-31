---
type: Configuration
title: test-critical-action values
description: The values of the chart.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Configuration

| value | type | default | limits |
|---|---|---|---|
| `note` | string | empty | optional; one line of at most 120 characters: letters without accents, digits, spaces and `. , : ( ) _ -`. Written into the ConfigMap |

`blueprintContract` in [values.yaml](../helm/test-critical-action/values.yaml) is the blueprint contract (v2). It is part of the chart, not a
setting: the form does not show it, and a test item that carries it is refused. `global` is set by Helm and by the platform.
