---
type: Architecture
title: test-critical-action overview
description: What the test chart declares.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Overview

The chart renders one ConfigMap, `<release>-blueprint-descriptor`, holding the contract and the test item's note. Up to 0.1.x the contract declares these critical
actions on the chart own kind, `testcriticalactions`, each at level `urn:krateo:loa:2`.

| capability | verbs | label |
|---|---|---|
| `delete-item` | delete | Deleting a test item |
| `change-item` | update, patch | Changing a test item |
