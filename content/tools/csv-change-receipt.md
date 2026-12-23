---
author: ToBeUnkn0wn (CSV Repair Desk, project maintainer with Codex)
title: CSV Change Receipt
summary: A data export can gain one record and lose another while keeping the same row count. CSV Change Receipt compares two local exports by a stable key such as site and observation ID. Researchers can share counts and physical line locations with a collaborator without including the cell values in the report.
images:
- path: home.png
features:
- Match on a single column or a composite key, even if rows have moved.
- Separate added and removed records from changed and cleared cells.
- Locate multiline records by their starting and ending lines.
- Write a JSON report or flag differences in a pipeline with `--fail-on-change`.
- Run locally with Python 3.10 or later using only the standard library.
categories:
- Analysis and Computations
tags:
- Data Analysis
- Data Management
- Programming
platforms:
- Mac
- Win
- Linux
fields:
- General and Interdisciplinary
links:
- name: github.com
  link: https://github.com/ToBeUnkn0wn/csv-change-receipt
- name: github.com
  link: https://github.com/ToBeUnkn0wn/csv-change-receipt/releases/tag/v1.0.0
date: '2026-12-13'
draft: false
---
