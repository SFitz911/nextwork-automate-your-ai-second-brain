---
description: Append a dated entry to wiki/log.md from a short note
argument-hint: <short note>
---

Append one entry to the bottom of `wiki/log.md` from this note: $ARGUMENTS

Rules:

- If `$ARGUMENTS` is empty, stop and ask the user for the note.
- Use today's date in `YYYY-MM-DD` format.
- Use this heading format, with a short action word (e.g. `note`, `ingest`, `update`, `lint`, `setup`) that fits the note:

  ```markdown
  ## [YYYY-MM-DD] note | <short subject taken from the note>

  - <the note, restated as one or two bullet lines>
  ```

- Append only. Do not edit, reorder, or delete any existing entry in `wiki/log.md`.
- Do not modify any other file, and do not read or write `raw/`.
- After writing, tell the user the heading that was appended.
