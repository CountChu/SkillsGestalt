# write-note Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：daily note、gate、LLM、notes directory、referenced note、rule doc、rule script、tag、vault、wiki。

這些規則說明 write-note skill 的 `gate.py` 在一次 run 寫出任何檔之前，怎麼檢查輸入。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

write-note skill 的 Step 0 執行這支 script，script 不寫任何檔：

```
python gate.py --notes pr-fix_0709 --tags
```

`--notes` 給出 prompt 的 `notes:` 行上的筆記名稱，`--tags` 表示 prompt 有 `tags:` 行。
每條規則給出編號、規則、原因、例外、結果與例子。
每條規則給出一行 `[PASS]`，或每個問題一則訊息。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2，run 停下。
WARN 不改 exit status。

## 1. config.yaml Gives the LLM Wiki

- **規則**：`config.yaml` 給出 `llmWikiDir`，而且那個路徑上有一個目錄。
- **原因**：本 skill 寫進 LLM wiki，許多 workspace 都寫進同一個 vault。
  沒有這個 vault，本 skill 就沒有放 daily note 的目錄。
- **例外**：無。
- **結果**：FAIL。
  `[PASS]` 行也給出 notes directory，也就是 daily note 的目錄。
  它是 `config.yaml` 的 `noteDir`，從 workspace 的根目錄算起。
  `config.yaml` 沒有 `noteDir` 時，它是 `{llmWikiDir}/write-note`。
- **對**：`llmWikiDir: D:/Notes/CountLlmWiki`，而且這個目錄存在。
- **錯**：`config.yaml` 沒有 `llmWikiDir`。
- **訊息**：`[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: set llmWikiDir in config.local.yaml to that vault, and run gen_config.py`。

## 2. The Referenced Note Is in the Notes Directory or the LLM Wiki

- **規則**：prompt 有 `notes:` 行時，notes directory 或 LLM wiki 裡有一個檔的名稱是那一行上的名稱。
  script 先在 notes directory 找 `<name>.md`，再在 wiki 的每個目錄找 `<name>.md`。
- **原因**：daily note 會有一個連到 referenced note 的連結。
  連到不存在的檔，或連到兩個檔之中錯的那一個，都是壞掉的連結。
- **例外**：沒有 `notes:` 行的 prompt。
- **結果**：FAIL。
  `[PASS]` 行給出這份筆記從 wiki 根目錄起算的路徑，給 `Note:` 行用。
  不在 wiki 裡的筆記，例如在 wiki 外的 notes directory 裡，這一行給出絕對路徑。
- **對**：`notes: pr-fix_0709`，而且 wiki 有 `write-note/pr-fix_0709.md`。
- **對**：`notes: pr-fix_0709`、`noteDir: report/write-note`，而且 workspace 有 `report/write-note/pr-fix_0709.md`。
- **錯**：`notes: pr-fix_0709`，而 wiki 沒有這個名稱的檔，或有兩個檔是這個名稱。
- **訊息**：`[FAIL] rule 2: pr-fix_0709 - no file pr-fix_0709.md is in the LLM wiki: give the name of a note that is there`。

## 3. The Skill Does Not Write Tags

- **規則**：prompt 沒有 `tags:` 行。
- **原因**：本 skill 不寫 tag。
  使用者必須知道 prompt 的 tag 不在 daily note 裡。
- **例外**：無。
- **結果**：WARN，run 繼續。
- **對**：沒有 `tags:` 行的 prompt。
- **錯**：有 `tags: ado, pr` 這一行的 prompt。
- **訊息**：`[WARN] rule 3: the prompt has a tags: line - the skill does not support tags, and it does not write them: the run continues`。
