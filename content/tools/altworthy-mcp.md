---
author: Robert Keus
title: Altworthy MCP
summary: Researchers comparing software can ask an AI assistant for alternatives to Gmail, check who owns each product and follow dated sources for licensing and prices. I founded Altworthy. The ten lookup tools are free and limited to 1,000 products returned per person or address each day. Submissions, corrections and status checks need OAuth.
images:
- path: home.png
features:
- Find replacements for Big Tech apps
- Compare up to four products
- Check parent companies against dated sources
categories:
- Productivity
- Project Research
platforms:
- Web
fields:
- General and Interdisciplinary
links:
- name: altworthy.com
  link: https://altworthy.com/agents
- name: github.com
  link: https://github.com/robertkeus/altworthy-mcp
ai_kind: mcp-server
clients:
- Claude
- Claude Code
- Codex
- VS Code
- Any MCP client
runs: remote
auth: none
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport http altworthy https://altworthy.com/mcp
date: '2027-01-01'
draft: false
---
