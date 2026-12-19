---
title: Jupyter MCP Server
ai_kind: mcp-server
summary: "Lets an AI assistant work inside a running Jupyter notebook: read and edit cells, run code and see outputs, including plots, in JupyterLab or JupyterHub."
features:
- Read, insert, edit and run notebook cells
- Sees outputs, including images
- Works with local JupyterLab, JupyterHub and remote sandboxes
- Docker image for production use
categories:
- Analysis and Computations
tags:
- Data Analysis
- Programming
- AI
fields:
- General and Interdisciplinary
- Computer Science
- Statistics
platforms:
- Mac
- Win
- Linux
links:
- name: GitHub
  link: https://github.com/datalayer/jupyter-mcp-server
source: https://github.com/datalayer/jupyter-mcp-server
clients:
- Claude
- Claude Code
- Cursor
- VS Code
- Any MCP client
runs: local
auth: none
install:
- client: Claude Code
  lang: text
  code: |
    /plugin marketplace add datalayer/jupyter-mcp-server
    /plugin install datalayer
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "jupyter": {
          "command": "uvx",
          "args": ["jupyter-mcp-server@latest"],
          "env": {
            "JUPYTER_URL": "http://localhost:8888",
            "JUPYTER_TOKEN": "MY_TOKEN"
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
