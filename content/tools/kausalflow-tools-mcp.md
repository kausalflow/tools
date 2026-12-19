---
title: KausalFlow Tools MCP
ai_kind: mcp-server
summary: "This directory as an MCP server: ask your AI assistant for research tools, MCP servers or skills for a task, or for alternatives to a product, and get answers with links. Free, read-only, no account."
features:
- Plain-language search over every entry in this directory
- Finds alternatives to a named product, open-source and free ones first
- Filters by price, open source, platform, field, kind and AI client
- Remote server, nothing to install
categories:
- Project Research
tags:
- AI
- Research Guide
fields:
- General and Interdisciplinary
platforms:
- Any
links:
- name: Setup guide
  link: https://tools.kausalflow.com/ai/
source: https://github.com/kausalflow/tools/tree/master/workers/mcp
clients:
- Claude
- Claude Code
- ChatGPT
- Cursor
- VS Code
- Any MCP client
runs: remote
auth: none
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport http kausalflow-tools https://kausalflow-tools-mcp.leima.workers.dev
- client: Claude
  lang: text
  code: "Settings > Connectors > Add custom connector, URL: https://kausalflow-tools-mcp.leima.workers.dev"
pricing: free
open_source: true
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---
