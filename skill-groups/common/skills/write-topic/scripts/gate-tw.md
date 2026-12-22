# write-topic Gate Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：gate、LLM、rule doc、rule script、title、topic、topic file、topics directory、vault、wiki。

這些規則說明 write-topic skill 的 `gate.py` 在一次 run 寫出任何檔之前，怎麼檢查輸入。
`gate.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在你改一條規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_gate.py`：它以本檔的例子檢查 script。

write-topic skill 的 Step 0 執行這支 script，script 不寫任何檔：

```
python gate.py --title "Agent Feature in Teams"
```

`--title` 給出 prompt 的 title，prompt 給出 topics directory 時，`--topics-dir` 給出它。
每條規則給出編號、規則、原因、例外、結果與例子。
每條規則給出一行 `[PASS]`，或每個問題一則訊息。
最後一行給出 verdict。
FAIL 讓 exit status 成為 2，run 停下。

## 1. config.yaml Gives the LLM Wiki

- **規則**：`config.yaml` 給出 `llmWikiDir`，而且那個路徑上有一個目錄。
- **原因**：本 skill 寫進 LLM wiki，許多 workspace 都寫進同一個 vault。
  沒有這個 vault，本 skill 就沒有放 topic file 的目錄。
- **例外**：無。
- **結果**：FAIL。
- **對**：`llmWikiDir: D:/Notes/CountLlmWiki`，而且這個目錄存在。
- **錯**：`config.yaml` 沒有 `llmWikiDir`。
- **訊息**：`[FAIL] rule 1: config.yaml has no llmWikiDir - the skill writes into the shared LLM wiki: set llmWikiDir in config.local.yaml to that vault, and run gen_config.py`。

## 2. The Title Has No Forbidden Title Character

- **規則**：title 沒有 `#`、`^`、`[`、`]` 與 `|` 這些字元。
- **原因**：title 也是 topic file 的檔名。
  在 Obsidian 裡，連到檔名有這些字元之一的連結無法運作。
- **例外**：無。
- **結果**：FAIL。
  `[PASS]` 行給出 topic file 的路徑。
  `[FAIL]` 行給出拿掉這些字元的 title，給問使用者時用。
- **對**：`--title "Agent Feature in Teams"`。
- **錯**：`--title "Release #3 [draft]"`。
- **訊息**：`[FAIL] rule 2: Release #3 [draft] - the title has the forbidden title character(s) # [ ]: ask the user for a different title, for example "Release 3 draft"`。
