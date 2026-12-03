---
description: Answer a question using only the wiki, with citations
argument-hint: <question>
---

Answer this question using only the wiki: $ARGUMENTS

Rules:

- Read `CLAUDE.md` first for the schema.
- Start with `wiki/index.md` to find relevant pages, then read those pages.
- Use only information found in `wiki/` pages. Do not use general knowledge, and do not read `raw/` directly. The wiki is the scope of this command.
- Cite every claim with the wiki page it came from, as a wikilink, e.g. `[[sourdough-starter]]`.
- If the wiki does not answer the question, or answers only part of it, say so plainly. Name what is missing and which page would need to be ingested or created to answer it. Do not fill the gap from outside knowledge.
- If wiki pages contradict each other on the point, report both claims and their citations.
- This command is read-only. Do not create, edit, or log anything.

Answer format: a direct answer first, then the supporting points with citations, then a short "Gaps" line if anything was missing.
