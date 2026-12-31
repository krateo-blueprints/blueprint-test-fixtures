---
type: Log
title: test-critical-action changelog
description: Changes by version.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Changelog

## 0.2.0

No critical action: neither deleting nor changing a test item asks for more. Nothing else in the chart changes.

## 0.1.0

Two critical actions: deleting a test item; changing a test item (update and patch).

One field, `note`, a short text to change. A test item cannot carry `blueprintContract`.
