---
description: Ingest one raw note into wiki concept pages, index, and log
argument-hint: <raw-filename>
---

Ingest the raw note `raw/$ARGUMENTS`.

First read `CLAUDE.md` and follow its schema exactly (page format, naming, traceability, index and log rules).

If `$ARGUMENTS` is empty, or `raw/$ARGUMENTS` does not exist, stop and tell the user. Do not guess a different file.

Steps:

1. Read `raw/$ARGUMENTS`. Never edit, rename, or delete anything in `raw/`.
2. Identify the distinct concepts the note covers. One concept per page.
3. For each concept, convert it to a lower-kebab-case file name and check `wiki/`:
   - If `wiki/<name>.md` does not exist, create it using the page format in `CLAUDE.md`.
   - If it exists, update it. Add the new claims, keep existing content that is still supported, and add the source to its Sources section.
4. Every claim you write must come from this raw note (or from a raw note already cited on that page). Do not add facts the raw notes do not state. If the note conflicts with an existing page, record both claims with their sources and flag the conflict; do not silently overwrite.
5. Add `[[wikilinks]]` to the Related section of each touched page, and link back from the related pages. Only link to pages that exist in `wiki/` or that you create in this run.
6. Update `wiki/index.md`: add a line for each new page and refresh the summary of each updated page. Keep the list sorted alphabetically.
7. Append an entry to the bottom of `wiki/log.md` using the heading format `## [YYYY-MM-DD] ingest | raw/$ARGUMENTS` (use today's date), followed by bullets listing pages created and updated. Never edit earlier entries.
8. Report back: the raw file ingested, the pages created, the pages updated, and any conflicts flagged.
