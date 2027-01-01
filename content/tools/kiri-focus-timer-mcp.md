---
author: Project Kiri
title: Kiri Focus Timer MCP
summary: Plan a reading session in Claude or ChatGPT. Allow 20 minutes for a paper, 10 for notes and 10 for a paragraph. With two 20-minute blocks and a five-minute break, a 09:00 start gives you a 09:45 finish. Open the link on a laptop and press Start. The timer and brown noise are free without a Kiri account. Other sounds have previews and optional paid upgrades. I make Kiri.
images:
- path: home.png
features:
- Split a task list into timed blocks and see the finish time including breaks.
- Open a browser timer with a chosen focus length, break and sound.
- Browse ten background sounds.
categories:
- Productivity
tags:
- Focus
- Noise
- Writing
platforms:
- Web
fields:
- General and Interdisciplinary
links:
- name: project-kiri.com
  link: https://project-kiri.com/ai-apps
ai_kind: mcp-server
clients:
- Claude
- ChatGPT
runs: remote
auth: none
install:
- client: Terminal
  lang: text
  code: 'In Claude, open Settings and choose Connectors. Find Kiri Focus Timer or add https://api.project-kiri.com/mcp as a custom connector.

    In ChatGPT, open Plugins and select +, then Add custom MCP server. Enter https://api.project-kiri.com/mcp and choose no authentication. Availability depends on your plan and workspace permissions.

    Try asking for a plan with 20 minutes of reading, 10 of notes and 10 of writing, starting at 09:00 with 20-minute blocks and five-minute breaks.'
date: '2027-01-01'
draft: false
---
