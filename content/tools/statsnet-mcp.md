---
author: Alex Morgan
title: Statsnet MCP
summary: 'Background check any company in the world: registration, executives, courts and finances. World background check for any company — registration details, executives, government contracts, courts, and finances.'
features:
- Company registration details worldwide
- Executives and owners
- Court cases
- Financials
- Government contracts
categories:
- Project Research
tags:
- Data Research
platforms:
- Web
fields:
- Business
links:
- name: statsnet.co
  link: https://statsnet.co
- name: statsnet.co
  link: https://statsnet.co/mcp
ai_kind: mcp-server
clients:
- Any MCP client
source: https://github.com/usenetstate/statsnet-mcp
runs: remote
auth: optional-key
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport http statsnet https://statsnet.co/mcp
date: '2027-01-01'
draft: false
---
