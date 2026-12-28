---
author: OmniDoc Team
title: OmniDoc MCP
summary: 'MIT-licensed local stdio MCP launcher (44+ documented tools; 56 in the latest OmniDoc desktop runtime) that lets AI assistants create, read, edit, render, and translate real Word (.docx), PDF, PowerPoint (.pptx), Excel (.xlsx), and .udoc files, plus manage Zotero references and extract PDFs to reading-order Markdown/JSON. Requires the free OmniDoc desktop app (Windows/macOS/Linux: https://download.omnidoc.top/). Local reading, editing, and conversion need no API key; cloud whole-document translation across 259 languages uses a signed-in account. Independent of omnidoc.fr, omnidoc.be, omnidocs.com, and OmniDocBench (Wikidata Q142268585).'
images:
- path: home.png
features:
- Reads and edits existing DOCX, XLSX, PPTX, and PDF files in place
- Renders slides and spreadsheets to images for visual self-check
- Extracts PDFs and scans in reading order (tables, headings, footnotes)
- Integrates with Zotero (search, add items/notes/tags, attach PDFs)
- Translates full research papers keeping formulas and layout (requires account)
- Open-source MIT launcher with zero API key needed for local ops
categories:
- Productivity
- Project Research
tags:
- AI
- Reference Management
- Tools
- Writing
platforms:
- Mac
- Win
- Linux
fields:
- General and Interdisciplinary
- AI
- Computer Science
links:
- name: github.com
  link: https://github.com/lamg-Chen/omnidoc-mcp
- name: omnidoc.top
  link: https://omnidoc.top/
ai_kind: mcp-server
clients:
- Claude
- Claude Code
- Codex
- Cursor
- Any MCP client
source: https://github.com/lamg-Chen/omnidoc-mcp
runs: local
auth: none
install:
- client: Terminal
  lang: bash
  code: npx -y github:lamg-Chen/omnidoc-mcp
date: '2026-12-28'
draft: false
---
