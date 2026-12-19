---
title: Zotero MCP
ai_kind: mcp-server
summary: "Connects your Zotero library to Claude and other AI assistants: search your papers, read full texts and annotations, and add or tag items, with optional semantic search over the whole library."
features:
- Search the library by title, author, tag, collection or full text
- Read PDF full text, notes and annotations
- Add papers by DOI, URL, ISBN or BibTeX and manage collections and tags
- Optional semantic search with local or OpenAI/Gemini embeddings
- Works from the local Zotero database or through the Zotero web API
categories:
- Project Research
tags:
- Reference Management
- AI
- LLM
fields:
- General and Interdisciplinary
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/54yyyu/zotero-mcp
source: https://github.com/54yyyu/zotero-mcp
clients:
- Claude
- Claude Code
- Cursor
- Any MCP client
runs: local
auth: none
install:
- client: Terminal
  lang: bash
  code: |
    uv tool install zotero-mcp-server
    zotero-mcp setup   # configures Claude Desktop
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "zotero": {
          "command": "zotero-mcp",
          "env": { "ZOTERO_LOCAL": "true" }
        }
      }
    }
pricing: free
open_source: true
alternatives_to: []
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---

Turn on Zotero's local API first: in Zotero 7 or later, open Settings, Advanced, and allow other applications on this computer to communicate with Zotero.
