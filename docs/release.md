---
type: Runbook
title: Releasing test-critical-action
description: How a version is published.
resource: test-critical-action
tags:
  - krateo
  - test-fixture
timestamp: 2026-12-28T00:00:00+00:00
---
# Release

Tag a plain `X.Y.Z` on `main` after `lint` passed on that commit. `release-oci.yaml` pushes
`oci://ghcr.io/krateo-blueprints/charts/test-critical-action` at that version and lists it nowhere. A new package is private
until its visibility is changed once in the package settings.
