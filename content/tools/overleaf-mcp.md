---
title: Overleaf MCP
ai_kind: mcp-server
summary: "Gives AI assistants read and write access to Overleaf projects through Overleaf's Git integration: list and read files, parse the LaTeX structure and write changes back."
features:
- List, read and write files in Overleaf projects
- Parses sections and document structure from LaTeX
- Several projects at once
categories:
- Publishing and Sharing
tags:
- Writing
- AI
fields:
- General and Interdisciplinary
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/mjyoo2/OverleafMCP
source: https://github.com/mjyoo2/OverleafMCP
clients:
- Claude
- Any MCP client
runs: local
auth: account
install:
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "overleaf": {
          "command": "npx",
          "args": ["-y", "@mjyoo2/overleaf-mcp"],
          "env": {
            "OVERLEAF_PROJECT_ID": "YOUR_OVERLEAF_PROJECT_ID",
            "OVERLEAF_GIT_TOKEN": "YOUR_OVERLEAF_GIT_TOKEN"
          }
        }
      }
    }
pricing: free
open_source: true
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---

Overleaf's Git integration, and so a Git token, needs a paid Overleaf plan.
