# write-note Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: daily note, gate, LLM, notes directory, referenced note, rule doc, rule script, tag, vault, wiki.

These rules tell how `gate.py` of the write-note skill examines the inputs before a run writes a file.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the write-note skill runs the script, and the script writes no file:

```
python gate.py --notes pr-fix_0709 --tags
```

`--notes` gives the name of the note on the `notes:` line of the prompt, and `--tags` tells that the prompt has a `tags:` line.
Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A FAIL makes the exit status 2, and the run stops.
A WARN does not change the exit status.

## 1. config.yaml Gives the LLM Wiki

- **Rule**: `config.yaml` gives `llmWikiDir`, and a directory is at that path.
- **Cause**: The skill writes into the LLM wiki, and many workspaces write into the same vault.
  Without the vault, the skill has no directory for the daily note.
- **Exceptions**: None.
- **Result**: FAIL.
  The `[PASS]` line also gives the notes directory, the directory of the daily notes.
  It is the `noteDir` of `config.yaml`, from the root of the workspace.
  When `config.yaml` has no `noteDir`, it is `{llmWikiDir}/write-note`.
- **Correct**: `llmWikiDir: D:/Notes/CountLlmWiki`, and the directory is there.
- **Incorrect**: `config.yaml` has no `llmWikiDir`.
- **The message**: `[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: set llmWikiDir in config.local.yaml to that vault, and run gen_config.py`.

## 2. The Referenced Note Is in the Notes Directory or the LLM Wiki

- **Rule**: When the prompt has a `notes:` line, one file of the notes directory or of the LLM wiki has the name on that line.
  The script looks first for `<name>.md` in the notes directory, and then for `<name>.md` in each directory of the wiki.
- **Cause**: The daily note gets a link to the referenced note.
  A link to a file that is not there, or to the incorrect one of two files, is a broken link.
- **Exceptions**: A prompt without a `notes:` line.
- **Result**: FAIL.
  The `[PASS]` line gives the path of the note from the root of the wiki, for the `Note:` line.
  For a note that is not in the wiki, for example in a notes directory out of the wiki, the line gives the absolute path.
- **Correct**: `notes: pr-fix_0709`, and the wiki has `write-note/pr-fix_0709.md`.
- **Correct**: `notes: pr-fix_0709`, `noteDir: report/write-note`, and the workspace has `report/write-note/pr-fix_0709.md`.
- **Incorrect**: `notes: pr-fix_0709`, and no file of the wiki has this name, or two files have it.
- **The message**: `[FAIL] rule 2: pr-fix_0709 - no file pr-fix_0709.md is in the LLM wiki: give the name of a note that is there`.

## 3. The Skill Does Not Write Tags

- **Rule**: The prompt has no `tags:` line.
- **Cause**: The skill does not write tags.
  The user must know that the tags of the prompt are not in the daily note.
- **Exceptions**: None.
- **Result**: WARN, and the run continues.
- **Correct**: A prompt without a `tags:` line.
- **Incorrect**: A prompt with the line `tags: ado, pr`.
- **The message**: `[WARN] rule 3: the prompt has a tags: line - the skill does not support tags, and it does not write them: the run continues`.
