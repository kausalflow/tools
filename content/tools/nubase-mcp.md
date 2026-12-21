---
author: Nubase Team
title: Nubase MCP
summary: A research team can connect a coding assistant to a self-hosted PostgreSQL project, inspect the schema and check read-only SQL for aggregate results. Review queries and use non-sensitive sample data. Self-hosting is available under Apache 2.0. Infrastructure and model charges can apply.
images:
- path: home.png
categories:
- Analysis and Computations
tags:
- Data Management
platforms:
- Web
fields:
- Computer Science
links:
- name: github.com
  link: https://github.com/OtterMind/Nubase/blob/main/docs/mcp.md
ai_kind: mcp-server
clients:
- Claude Code
- Codex
source: https://github.com/OtterMind/Nubase
runs: local
auth: required-key
install:
- client: Terminal
  lang: text
  code: Use npx nubase_cli with local stdio as described in the official MCP guide. Configure project access locally.
date: '2026-12-21'
draft: false
---
