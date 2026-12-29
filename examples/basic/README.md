---
type: Example
title: Render the test chart
description: Render the chart and read its one object.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Basic

```sh
helm template test oci://ghcr.io/krateo-blueprints/charts/test-critical-action --version 0.1.0
```
