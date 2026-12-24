---
author: Beeblio Team
title: Beeblio MCP
summary: Beeblio MCP connects compatible AI assistants to an authenticated Beeblio Cloud research workspace. Researchers can use the assistant they already have to search scholarly literature, work with project files and evidence matrices, manage references, submit scientific analysis jobs and export documents. The remote server requires a Beeblio account and OAuth authorization; the hosted workspace offers limited free credits and optional paid plans. Suggested by the Beeblio Team.
images:
- path: home.png
features:
- Search scholarly literature and save citations
- Read and edit research files and evidence matrices
- Submit analysis jobs and check saved script and figure outputs
- Export project documents
- OAuth authorization for the hosted workspace
categories:
- Analysis and Computations
- Project Research
- Publishing and Sharing
tags:
- Data Analysis
- Data Management
- Reference Management
- Visualization
platforms:
- Web
fields:
- General and Interdisciplinary
links:
- name: beeblio.org
  link: https://beeblio.org/blog/using-beeblio-on-your-existing-agent?utm_source=kausalflow&utm_medium=directory&utm_campaign=research-mcp
- name: beeblio.org
  link: https://beeblio.org/api/mcp
ai_kind: mcp-server
clients:
- Claude
- ChatGPT
runs: remote
auth: account
install:
- client: Terminal
  lang: text
  code: 'Remote Streamable HTTP MCP URL: https://beeblio.org/api/mcp

    Add as a custom connector in a compatible MCP client, then sign in to Beeblio and authorize access. See the linked setup guide for client-specific instructions.'
date: '2026-12-24'
draft: false
---
