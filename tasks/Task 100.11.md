# Task 100.11 - Scratch files 改成 Temp Dir，working data 在中文版保留英文

**Status**：
- 完成——暫存檔都放進 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，skill 不移除它，script 由 step 傳入 Run Number；中文版把 working data 保留為英文，tw-keep-english 換成 261106 版。

**Goal**：
- SKILL-tmp 的 Scratch files 改成和 Checkpoint Dir 同結構的 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，移除 scratch file 這個詞，skill 不移除 Temp Dir。
  - run-data-rules.md、SKILL-tmp.md、README-tmp.md 與中文版、gen-skill、check-skill 照它改。
  - 有 Scratch files 行的 asd-ste、gen-imp-app、imp-app、imp-home 與它們的 script 照它改，script 由 step 傳入 Run Number。
- 每份中文版把 working data 保留為英文，加進 tw-keep-english.md 並換版本，做 keep-english chore。

**Raised**：
- 2026-11-06，使用者要把 SKILL-tmp 的 Scratch files 改成和 Checkpoint Dir 同結構的 Temp Dir `temp\{SKILL_NAME}\{yymmdd}.{N}\`，並在中文版把 working data 保留為英文。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 100]] - 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | 本 task 的上層。 |
| [[Task 100.2]] - 寫 run-data-rules.md，取代 scratch-rules 與 report-yaml-rules | run-data-rules.md 是在這個 task 寫的。 |

## 1. 背景

- [[Task 100.2]] 的 run-data-rules.md 把暫存檔放在 `temp\`，檔名以 skill 名開頭，例如 `temp\{skill-name}-{what-it-does}.py`，執行結束時以完整檔名移除。
- [SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md) 的 CONFIGURATION 有一行 **Scratch files** `temp\{SKILL_NAME}-{what-it-does}.{ext}`。
- 中文版把 working data 譯成「執行時的工作資料」。

## 2. 結論

- run-data-rules、template 與 keep 清單改好（`8122699`）：暫存檔放進 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，裡面的檔名不必以 skill 名開頭，skill 不移除它；tw-keep-english 換成 261106 版。
- 中文版原本的譯法改成 working data（`c97977b`），並做了 keep-english chore（`81a4457`）。
- 各 skill 與 script：
  - 9 個 skill 的 MUST FOLLOW 照 run-data-rules.md 改成 Temp Dir（`3192791`）。
  - asd-ste 的 `draft.py recheck` 把檢查的兩份檔寫在 Temp Dir 的 `recheck\`（`8277a40`）。
  - imp-app、imp-home、gen-imp-app 把 probe 與副本放進 Temp Dir，`test_hub.js` 加上 `--run`（`34dfaab`）。
  - gen-skill 只為寫暫存檔的 skill 留 Temp Dir 那一行（`58e6a4f`）；check-skill 的 `scan_skill.py` 改用 `--run-number` 寫進 Temp Dir，準則 5.7 檢查 Temp Dir 的規則（`1f64a6c`）。
  - 不屬於 skill 的 run 的 `publish_snapshot.py` 維持現狀，只把它的 index 改稱 temporary file（`df2b895`）。
- 依賴紀錄重記（`0401a5d`）；CHANGES.md 加一筆。
- 刻意保留的 scratch 有 run-data-rules 的 scratchpad 等 5 處；RSDC-Standard-tw.md 一處誤譯也改了。
- 留給使用者決定的兩點，檔中沒有記下由哪個 task 接手：
  - imp-app 同一次執行的多次 update 用同一份 `{app}-copy\`，要不要每次用不同的名稱。
  - `draft.py recheck` 在 source 沒有任何執行時，輸出的兩行互相矛盾；這是之前就有的不一致。
- 來源：Status、「收集的資料」的「已決定」、「要做的」、「知識」與日誌的「當天摘要」；commit 是以 `task 100.11:` 開頭的 11 個，從 `97aeca8` 到 `60762f8`（只在本地的 tag `archive/m1-261110-pull`；tag `archive/m1-261110-1` 另有一份相同的 commit）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 已決定

- 名稱用 **Temp Dir**，並移除 scratch file 這個詞。
- Temp Dir 的結構和 Checkpoint Dir 一樣：`temp\{skill}\{yymmdd}.{N}\`，裡面的檔名不必以 skill 名開頭。
- skill 不移除 Temp Dir，使用者手動清，和 Checkpoint Dir 一樣。
- 範圍是全部：SKILL-tmp、run-data-rules、gen-skill、check-skill，以及有 Scratch files 行的 asd-ste、gen-imp-app、imp-app、imp-home 與它們的 script。
- skill 的 step 呼叫 script 時傳入 Run Number；不屬於 skill 的 run 的 script（publish_snapshot.py）維持現狀。
- working data 在每份中文版都保留英文，並加進 tw-keep-english.md；清單換版本，要做 keep-english chore。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - ✅ 改 run-data-rules.md 與中文版：Temp Dir 取代暫存檔的規則。
- ✅ Step 2 - ✅ 改 SKILL-tmp.md、README-tmp.md 與中文版。
- ✅ Step 3 - ✅ tw-keep-english.md 加上 working data，換版本。
- ✅ Step 4 - ✅ 改 gen-skill 與 check-skill。
- ✅ Step 5 - ✅ 改 asd-ste、gen-imp-app、imp-app、imp-home 與它們的 script，以及其他提到 scratch 的 skill。
- ✅ Step 6 - <!-- keep-english: ok --> ✅ 中文版的「執行時的工作資料」改成 working data。
- ✅ Step 7 - ✅ 重記依賴紀錄、寫 CHANGES.md，做 keep-english chore。

## 5. 驗證

- `git grep -i scratch -- skill-groups/common` 只剩說明歷史或不屬於 run 的行。
- `git grep 工作資料 -- skill-groups/common` 沒有結果。
- 有中文版的檔 parity 0 failure；STE 檔 check_ste PASS；改過的 script 跑過測試。

## 6. 知識

- **script 介面的改變**：
  - check-skill 的 `scan_skill.py` 拿掉 `--out`，改成 `--run-number {yymmdd}.{N}`，寫到 `temp\check-skill\{yymmdd}.{N}\facts.yaml`；不用 `--run`，因為 Step 5 的 `update_dashboard.py --run` 已經用了另一種值。
  - imp-home 的 `test_hub.js` 加上 `--run {yymmdd}.{N}`，工作目錄是 Temp Dir 的 `test-hub\`，跑完保留；不帶 `--run` 時用 `temp\test-hub-*` 並在結束時移除，照「不在 skill 的執行中的 script」那條規則。
    Step 3 新增一行指令傳入 `--run`。
  - asd-ste 的 `draft.py recheck` 不是 step 執行的，是 chore `rerecord-ste-custom` 執行；它沒有加參數，而是把檢查的兩份檔寫在每份 draft 的 source 最新那次執行的 Temp Dir `recheck\`，再搬進那次執行的 Checkpoint Dir；沒有執行時不寫檔。
- **留給使用者決定**：
  - imp-app 同一次執行的多次 update 用同一份 `{app}-copy\`，每次重新從 app dir 做、取代舊的；要不要每次 update 用不同的副本名稱。
  - `draft.py recheck` 在 source 沒有任何執行時，輸出仍寫「[RECORDED] … step_3 saved」，下一行卻說「no step_3 is saved」；這是之前就有的不一致。
- **保留的 scratch**：run-data-rules 的 scratchpad（agent 的暫存目錄）、ReviewPage-RSDC 第 548 行的歷史列、ste-custom 的 Why 欄、ste-dictionary.json 的 SCRATCH、imp-home 的英文慣用語 regenerate-from-scratch。
- RSDC-Standard-tw.md 第 652 行原本誤譯成「沒有任何 執行時的工作資料」，改成「沒有任何 process 產生的資料」。

## 7. 日誌

### 2026-11-06

#### 當天摘要

- 提出
  - 提出。
- 改成 Temp Dir
  - 做完：run-data-rules、範本、keep 清單（`8122699`），中文版的 working data（`c97977b`），9 個 skill 的 MUST FOLLOW（`3192791`），publish_snapshot.py（`df2b895`），asd-ste（`8277a40`），imp-app、imp-home、gen-imp-app（`34dfaab`），gen-skill（`58e6a4f`），check-skill（`1f64a6c`），依賴紀錄（`0401a5d`）；keep-english chore（`81a4457`）；CHANGES.md 加一筆。

#### 當天成果

- 狀態：完成——暫存檔都放進 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，skill 不移除它，script 由 step 傳入 Run Number；中文版把 working data 保留為英文，tw-keep-english 換成 261106 版。
