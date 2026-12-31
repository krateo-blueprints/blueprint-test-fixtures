---
type: Usage
title: Using test-critical-action
description: Register the chart by its address and version.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Usage

Register `oci://ghcr.io/krateo-blueprints/charts/test-critical-action` at a published version.

After a 0.1.x version is approved, a platform that enforces critical actions asks a person for the second factor when they change a test item (for
example its note) or delete it. Creating one is not a critical action.
