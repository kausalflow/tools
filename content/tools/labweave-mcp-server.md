---
title: Labweave MCP Server
ai_kind: mcp-server
summary: "Lets AI assistants look up what an experiment costs at an outside lab and who can run it, from the prices, turnaround times and services that core facilities and contract labs in the US and Europe publish."
features:
- Compare published lab prices for one kind of experiment
- Find contract labs by service and place
- Find research groups by topic and place
- List published computational findings that still need testing in a lab
- Prepare a quote request that you check and send yourself
categories:
- Project Research
- Datasets
tags:
- AI
- LLM
fields:
- Life Science
platforms:
- Any
links:
- name: GitHub
  link: https://github.com/founden-bot/labweave-mcp
- name: Setup guide
  link: https://labweave.co/assistants
source: https://github.com/founden-bot/labweave-mcp
clients:
- Claude
- Claude Code
- ChatGPT
- Cursor
- Any MCP client
runs: both
auth: none
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport http labweave https://labweave.co/api/mcp
- client: Cursor
  lang: json
  code: |
    {"mcpServers": {"labweave": {"url": "https://labweave.co/api/mcp"}}}
pricing: free
open_source: true
author: Labweave
date: 2026-12-26T20:30:00+01:00
draft: false
---

The tools only read. Prices are what each lab prints on its own page, so many labs that print none are missing, and a lab confirms its price in its own quote.
