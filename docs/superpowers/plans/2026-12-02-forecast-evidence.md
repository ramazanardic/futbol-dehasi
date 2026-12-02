# Forecast Evidence Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans.

**Goal:** Measure frozen forecasts and compare a coherent HT/FT candidate.
**Architecture:** Keep the existing per-AI ledger, isolating verified rows; run a read-only historical challenger.
**Tech Stack:** Python, NumPy, pandas, pytest.
**Spec:** docs/superpowers/specs/2026-12-02-forecast-evidence.md

- Test time, exact market/source identity, frozen rows, legacy exclusion and settlement.
- Wire verified evidence through the shared CLV ledger and run the suite.
- Test probability coherence and score-event definitions; compare the candidate on aligned held-out matches.
- Publish results with limits, without changing the serving model or odds rules.
