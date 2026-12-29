---
author: ztxtech
title: AION Forecast Audit
summary: 'AION is an MIT-licensed time-series research harness for AI agents. This self-contained agent skill audits forecast backtests: it compares two runs on the same eligible origins and targets, reports missing and off-schedule forecasts, and computes paired weighted MAE differences by horizon so a change in history window is not credited for dropping harder examples. Submitted by the AION maintainer.'
images:
- path: home.png
features:
- Checks that compared forecast runs use the same eligible origins, targets and schedule
- Reports valid, missing, nonfinite and off-schedule counts alongside coverage
- Computes own-sample and paired weighted MAE on shared forecasts, split by horizon
- Bundles the comparator as a self-contained Node.js script with a complete input contract
categories:
- Analysis and Computations
- Project Research
tags:
- AI
- Data Analysis
- Statistical Software
- Open Science
- Programming
platforms:
- Mac
- Win
- Linux
fields:
- Computer Science
- Statistics
- General and Interdisciplinary
links:
- name: ztxtech.github.io
  link: https://ztxtech.github.io/aion/
- name: github.com
  link: https://github.com/ztxtech/aion
ai_kind: agent-skill
clients:
- Claude Code
- Codex
- Cursor
- Gemini CLI
- Any skills host
source: https://github.com/ztxtech/aion
runs: local
auth: none
install:
- client: Terminal
  lang: bash
  code: npx skills add ztxtech/aion --skill ztxtech-aion-forecast-audit
date: '2026-12-20'
draft: false
---
