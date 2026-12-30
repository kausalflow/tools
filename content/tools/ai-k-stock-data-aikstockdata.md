---
author: 유수변
title: AI K-Stock Data (aikstockdata)
summary: 'Free, keyless Korean stock data for research and AI agents: T+1 settled closing prices for KOSPI, KOSDAQ and KONEX listings, DART disclosure receipt times with the market session, and earnings as JSON/CSV files. Also exposes a remote MCP server (12 read-only tools) at https://mcp.aikstockdata.com/mcp. Not real-time; ETFs are not covered. For economics and finance researchers who need Korean market data without an API key.'
images:
- path: home.png
features:
- Daily settled closing prices (T+1) for KOSPI, KOSDAQ and KONEX; ETFs not covered
- DART disclosure receipt times and market session
- Earnings including provisional figures
- JSON, CSV and OpenAPI 3.1, no sign-up or API key
- Remote MCP server with 12 read-only tools
categories:
- Datasets
tags:
- Data Research
platforms:
- Web
fields:
- AI
- Business
links:
- name: aikstockdata.com
  link: https://aikstockdata.com
- name: github.com
  link: https://github.com/na77tech-creator/aikstockdata
ai_kind: mcp-server
clients:
- Claude
- Claude Code
- ChatGPT
- Cursor
- Any MCP client
source: https://github.com/na77tech-creator/aikstockdata
runs: remote
auth: none
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport http aikstockdata https://mcp.aikstockdata.com/mcp
date: '2026-12-30'
draft: false
---
