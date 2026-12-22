# write-topic Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> This file is in ASD-STE100 Simplified Technical English (STE), Issue 9.
> Technical words: gate, LLM, rule doc, rule script, title, topic, topic file, topics directory, vault, wiki.

These rules tell how `gate.py` of the write-topic skill examines the inputs before a run writes a file.
`gate.py` is the rule script of these rules, and this file is its rule doc.
Read this file only when you change a rule or the script.
After you change a rule or the script, run `test_gate.py`: it examines the script against the examples of this file.

Step 0 of the write-topic skill runs the script, and the script writes no file:

```
python gate.py --title "Agent Feature in Teams"
```

`--title` gives the title of the prompt, and `--topics-dir` gives the topics directory when the prompt gives one.
Each rule gives a number, the rule, its cause, its exceptions, its result and examples.
Each rule gives one line `[PASS]`, or one message for each problem.
The last line gives the verdict.
A FAIL makes the exit status 2, and the run stops.

## 1. config.yaml Gives the LLM Wiki

- **Rule**: `config.yaml` gives `llmWikiDir`, and a directory is at that path.
- **Cause**: The skill writes into the LLM wiki, and many workspaces write into the same vault.
  Without the vault, the skill has no directory for the topic file.
- **Exceptions**: None.
- **Result**: FAIL.
- **Correct**: `llmWikiDir: D:/Notes/CountLlmWiki`, and the directory is there.
- **Incorrect**: `config.yaml` has no `llmWikiDir`.
- **The message**: `[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: set llmWikiDir in config.local.yaml to that vault, and run gen_config.py`.

## 2. The Title Has No Forbidden Title Character

- **Rule**: The title has none of the characters `#`, `^`, `[`, `]` and `|`.
- **Cause**: The title is also the name of the topic file.
  In Obsidian, a link to a file name with one of these characters does not operate.
- **Exceptions**: None.
- **Result**: FAIL.
  The `[PASS]` line gives the path of the topic file.
  The `[FAIL]` line gives the title without these characters, for the question to the user.
- **Correct**: `--title "Agent Feature in Teams"`.
- **Incorrect**: `--title "Release #3 [draft]"`.
- **The message**: `[FAIL] rule 2: Release #3 [draft] - the title has the forbidden title character(s) # [ ]: ask the user for a different title, for example "Release 3 draft"`.
