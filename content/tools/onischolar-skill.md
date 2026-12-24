---
author: OniScholar
title: onischolar Skill
summary: The agent skill for OniScholar, a research library re-architected for AI, with every paper as Markdown beside its PDF. It is for researchers who work with Claude Code, Codex and other agents. With it, an agent can search the local library, read PDF text with page numbers, write notes and tags back to each paper, build bibliographies in any CSL style, and check and typeset manuscripts to PDF. It works through the library's Markdown files and the oni command line included with OniScholar Desktop, which must be installed and open. Submitted by the makers of OniScholar.
images:
- path: home.png
features:
- Searches the library and reads papers with page markers
- Adds papers by DOI, arXiv ID, PMID or ISBN, and imports PDF, BibTeX and RIS files
- Writes notes and tags back to the library
- Renders bibliographies for Word, WPS or LaTeX in any CSL style
- Checks manuscripts for citations without a source and typesets them to PDF
categories:
- Project Research
- Publishing and Sharing
tags:
- AI
- LLM
- Reference Management
- References and Journals
- Writing
platforms:
- Mac
- Win
fields:
- General and Interdisciplinary
links:
- name: github.com
  link: https://github.com/onischolar/skills
- name: onischolar.com
  link: https://onischolar.com/skills/onischolar/install.md
ai_kind: agent-skill
clients:
- Claude Code
- Codex
- Any skills host
source: https://github.com/onischolar/skills
runs: local
auth: none
install:
- client: Terminal
  lang: text
  code: 'Install the onischolar Skill from https://onischolar.com/skills/onischolar/install.md


    # Or run the command line included with OniScholar Desktop

    oni setup claude   # Claude Code

    oni setup codex    # Codex'
date: '2026-12-24'
draft: false
---
