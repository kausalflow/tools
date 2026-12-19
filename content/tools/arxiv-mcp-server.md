---
title: arXiv MCP Server
ai_kind: mcp-server
summary: "Lets AI assistants search arXiv, download papers and read them section by section from the original LaTeX, with BibTeX generated from arXiv metadata."
features:
- Search arXiv with date and category filters
- Download papers and read sections from the original LaTeX source
- BibTeX entries from arXiv metadata
- Bundled research skill when installed as a Claude Code or Codex plugin
categories:
- Project Research
tags:
- References and Journals
- AI
- LLM
fields:
- General and Interdisciplinary
- Physical Sciences
- Computer Science
- Mathematics
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/blazickjp/arxiv-mcp-server
source: https://github.com/blazickjp/arxiv-mcp-server
clients:
- Claude
- Claude Code
- Codex
- VS Code
- Any MCP client
runs: local
auth: none
install:
- client: Claude Code
  lang: bash
  code: claude mcp add --transport stdio --scope user arxiv -- uvx arxiv-mcp-server
- client: Codex
  lang: bash
  code: codex mcp add arxiv -- uvx arxiv-mcp-server
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "arxiv": { "command": "uvx", "args": ["arxiv-mcp-server"] }
      }
    }
pricing: free
open_source: true
author: LM
date: 2026-12-19T07:00:00+01:00
draft: false
---

Needs [uv](https://docs.astral.sh/uv/), which provides `uvx`. The package is on PyPI; an unrelated npm package has the same name.
