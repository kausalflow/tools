---
title: GetYouTubeTranscript MCP Server
ai_kind: mcp-server
summary: "A hosted MCP server that lets AI assistants read YouTube video transcripts with timestamps in any caption language, search YouTube, and list a channel's or playlist's videos, so lectures, talks and interviews can be quoted, summarised and compared."
features:
- Timestamped transcripts of public YouTube videos in any caption language
- Translated transcripts with timestamps kept aligned
- YouTube video and channel search, plus search within one channel
- Channel uploads and playlist listings
- Video details and comments
- Remote server, no local install; API key or OAuth sign-in
categories:
- Project Research
- Datasets
tags:
- AI
- LLM
- Data Research
fields:
- General and Interdisciplinary
- Social Science
- Arts and Humanities
platforms:
- Any
links:
- name: Website
  link: https://getyoutubetranscript.com/youtube-mcp-server
- name: GitHub
  link: https://github.com/tubeagentkit/youtube-mcp
source: https://github.com/tubeagentkit/youtube-mcp
clients:
- Claude
- Claude Code
- ChatGPT
- Cursor
- VS Code
- Any MCP client
runs: remote
auth: required-key
install:
- client: Claude Code
  lang: bash
  code: 'claude mcp add --transport http youtube-transcript https://getyoutubetranscript.com/api/mcp --header "Authorization: Bearer YOUR_API_KEY"'
- client: Any MCP client
  lang: json
  code: |
    {
      "mcpServers": {
        "youtube-transcript": {
          "url": "https://getyoutubetranscript.com/api/mcp",
          "headers": { "Authorization": "Bearer YOUR_API_KEY" }
        }
      }
    }
pricing: freemium
open_source: false
author: pushkarsingh32
date: 2026-12-19T23:30:00+05:30
draft: false
---

Claude and ChatGPT can also connect with OAuth sign-in instead of an API key. Calls use credits; see [pricing](https://getyoutubetranscript.com/pricing) for plans. The repository holds the server manifest, a bundled `youtube` skill and setup docs (MIT); the server itself is hosted.
