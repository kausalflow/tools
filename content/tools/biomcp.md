---
title: BioMCP
ai_kind: mcp-server
summary: "Biomedical search for AI assistants: articles from PubMed, PubTator3 and Europe PMC, plus genes, variants, diseases, drugs and clinical trials, as an MCP server and a command-line tool."
features:
- Article search across PubMed, PubTator3, Europe PMC and Semantic Scholar
- Gene, variant, disease, drug and clinical trial lookups
- Works without keys; optional NCBI and other keys raise rate limits
- Ships an agent skill guide that can be installed into Claude
- Remote HTTP mode for shared deployments
categories:
- Project Research
tags:
- References and Journals
- Data Research
- AI
fields:
- Life Science
- Medicine
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/genomoncology/biomcp
source: https://github.com/genomoncology/biomcp
clients:
- Claude
- Claude Code
- Any MCP client
runs: both
auth: optional-key
install:
- client: Terminal
  lang: bash
  code: uv tool install biomcp-cli
- client: Claude Code
  lang: text
  code: |
    /plugin marketplace add genomoncology/biomcp
    /plugin install biomcp@biomcp
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "biomcp": { "command": "biomcp", "args": ["serve"] }
      }
    }
pricing: free
open_source: true
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---
