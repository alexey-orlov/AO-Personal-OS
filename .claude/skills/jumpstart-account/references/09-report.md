# 9 · Check and report

**Run the checks**
1. `db_get accounts/<slug>` and save the document's data as `<out_dir>/accounts/<slug>.json`.
2. Run:
   `python3 .claude/skills/jumpstart-account/scripts/check_account.py --doc <out_dir>/accounts/<slug>.json --account-page "<kit>/accounts/<slug>.json"`
   - Add `--tracking <file>` when re-checking a sent account.
3. FAIL blocks delivery: fix it and re-run.
4. WARN needs a decision: fix it, or say in the report why it stays.

**Deliver as each part lands**
1. The tracker row: a link, plus the two or three findings that matter.
2. The customer and account one-pagers (`SendUserFile`), each looked at.
3. The Teams note, ready to paste.

**Final report**
- Lead with the answer: fit or not, which Jumpstart, and the strongest reason why now.
- A row-by-row table: row, what was found or changed, and what it says now.
- One line for each claim the gate narrowed or dropped.
- What only Alex can settle, e.g. "confirm the Unifier scope with Brian".
- Sources for every new fact.

**Keep the homes in sync**
- Fold the account into the wiki with `context-update`, and update the registry's Folded version.
- Once the run saved a file in the account's OneDrive folder, `set` `folders/<slug>` `{url, path, updated_at}` (the tracker contract) so the page's Folder column links it.
- When Alex corrects something that generalizes, write the rule to its home and say where in one line:
  - `research-standards.md`;
  - a card here;
  - the message-writing playbook.
