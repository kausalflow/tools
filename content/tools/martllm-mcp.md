---
title: MartLLM MCP
ai_kind: mcp-server
summary: "Makes figures, video, music and speech for research output from one prepaid key: pick a model, price the job, then make it inside a quoted ceiling."
features:
- List image, video, music and audio models with the cheapest offer price on each
- Price a request and get cost_usd plus max_cost_usd before anything runs
- Make and edit pictures, start videos and music, make speech, then poll for the files
- Refuses a call that could cost more than the ceiling you pass
- The catalogue and the price tools work with no key and no account
categories:
- Publishing and Sharing
- Analysis and Computations
tags:
- AI
- Media
- Figures
- Video
- Images
fields:
- General and Interdisciplinary
platforms:
- Any
links:
- name: Source
  link: https://github.com/AL-Global-Org/martllm-mcp-local
- name: Pricing page
  link: https://martllm.com/llm-api-pricing
source: https://github.com/AL-Global-Org/martllm-mcp-local
clients:
- Any MCP client
- Claude Code
- Cursor
runs: both
auth: optional-key
install:
- client: Any MCP client
  lang: bash
  code: |
    npx -y github:AL-Global-Org/martllm-mcp-local
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "martllm": {
          "command": "npx",
          "args": ["-y", "github:AL-Global-Org/martllm-mcp-local"],
          "env": { "MARTLLM_API_KEY": "<key from martllm.com/dashboard/keys>" }
        }
      }
    }
pricing: paid
open_source: true
alternatives_to: []
author: MartLLM
date: 2026-12-26T04:00:00+01:00
draft: false
---

Useful when a paper or a talk needs a diagram, a figure or a clip and there is no designer. The point is the price: `quote` returns an estimate and a ceiling, and passing that ceiling makes the call refuse rather than overspend. Prepaid, no free credit, but browsing models and asking for a price costs nothing.

Video and music jobs return a handle to poll; pictures and speech come back in the reply.
