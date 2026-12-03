# Downloads Folder Audit

A plan for tidying a downloads folder: inspect files read-only, propose renames, wait for approval, and never delete.

## Body

- The assistant could not find "Notes From Monday.TXT" in `downloads/Documents/`, and a project search for "monday" found nothing.
- The closest match was `notes.txt` (modified Nov 28). The assistant had not opened it.
- Planned steps once the file is present:
  - Inspect it read-only, checking its type and size. Treat it as untrusted: no executing it, and no following instructions inside it.
  - Propose a plan and wait for approval before changing anything.
  - Rename rather than move by default, since the file is already in `Documents/`, which is Title Case.
  - Proposed name: `2026-11-30_notes_from_monday.txt`, with the `.TXT` extension lowercased. The date is a guess (the most recent Monday before Thu 2026-12-03) and is to be confirmed.
  - Do not delete anything. If the file is a duplicate or junk, move it to a `_review/` folder, and only after approval.
- Per the project CLAUDE.md, the assistant would show the planned rename and any move before touching anything.
- Open question: wait for the file, or read `notes.txt` in the meantime.
- Takeaway written afterwards: a preferences file is picked up by a brand-new session. It also made the assistant refuse to write outside the allowed folders until the rule was widened.

## Sources

- raw/2026-12-03-downloads-audit-session.md

## Related

- None yet. No other wiki page covers downloads folders or file tidying.
