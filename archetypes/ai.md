---
title: "{{ replace .Name "-" " " | title }}"
ai_kind: mcp-server # mcp-server, agent-skill, plugin or agent
summary: ""
features:
  - ""
categories:
  - ""
tags:
  - AI
fields:
  - ""
platforms:
  - ""
links:
  - name: GitHub
    link:
source: # URL of the source code
clients: # AI apps it works with, see clients in scripts/triage/taxonomy.yaml
  - ""
runs: local # local, remote or both
auth: none # none, optional-key, required-key or account
install: # copied from the project's README
  - client: Any MCP client
    lang: json
    code: |
      {}
pricing: free
open_source: true
author:
date: {{ .Date }}
draft: false
---
