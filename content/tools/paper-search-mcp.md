---
title: Paper Search MCP
ai_kind: mcp-server
summary: "One MCP server for searching and downloading papers from many sources, including arXiv, PubMed, bioRxiv, medRxiv, Semantic Scholar, OpenAlex, CORE and Google Scholar. Free sources come first; API keys are optional."
features:
- Searches more than a dozen open and public paper sources
- Downloads and reads open-access PDFs
- Optional free API keys raise rate limits for Semantic Scholar, OpenAlex and CORE
- Also usable as a command-line tool
categories:
- Project Research
tags:
- References and Journals
- Systematic Review
- AI
fields:
- General and Interdisciplinary
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/openags/paper-search-mcp
source: https://github.com/openags/paper-search-mcp
clients:
- Claude
- Claude Code
- Cursor
- Any MCP client
runs: local
auth: optional-key
install:
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "paper-search": { "command": "uvx", "args": ["paper-search-mcp"] }
      }
    }
- client: Terminal
  lang: bash
  code: pip install paper-search-mcp
pricing: free
open_source: true
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---
