---
description: Read-only health check of the wiki; reports problems in chat
---

Run a health check on the wiki. This command is **strictly read-only**: do not create, edit, rename, delete, or log anything, and do not touch `raw/`. Write your findings only as the report in this chat.

First read `CLAUDE.md` for the schema, then read `wiki/index.md` and every page in `wiki/`.

Check for these problems:

1. **Orphan pages**: wiki pages that no other page links to with `[[wikilinks]]` and that are not in the index. List each one.
2. **Broken links**: any `[[target]]` where `wiki/target.md` does not exist. List the page containing the link and the missing target.
3. **Pages with no sources**: pages with no Sources section, an empty one, or one that does not cite a `raw/` filename. List each one.
4. **Sources that do not exist**: Sources entries that point to a `raw/` file not present in `raw/`. List each one.
5. **Contradictions**: claims on different pages (or within one page) that conflict. Quote both claims with their page names.
6. **Index gaps**: pages in `wiki/` missing from `wiki/index.md`, and index entries pointing to pages that do not exist.
7. **Format violations**: missing one-line summary under the title, missing Related section, or a file name that is not lower-kebab-case.

Report format:

- A summary line with the count of problems per check.
- A section per check, listing each finding with its file path. Write "None" for checks with no findings.
- Do not propose or apply fixes in this run; the user decides what to do next.
