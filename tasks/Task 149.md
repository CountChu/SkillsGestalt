# Task 149 - 拿掉 write-note 與 write-note-new-files 的 tag 功能

**Status**：
- 完成——兩個 skill 不再處理 tag，check-skill run 261119.20 兩個都是六個 ✅

**Goal**：
- write-note 與 write-note-new-files 不再處理 tag：
  - 不再寫 Tags: 行，也不再讀 `database/tags.yaml`。
  - SKILL.md、README.md 與它們的 glossary 不再有 **Tag database** 與 tag 的規則。
  - 已經寫好的每日筆記與 `database/tags.yaml` 照使用者的決定處理。

**Raised**：
- 2026-11-19，[[Task 24]] 的 Step 19 問到這兩個 skill 的 4.1（step 寫 `database\tags.yaml`，不寫 **Tag database**）時，使用者決定不要再用 tag；[[Task 148]] 已封存其他 5 個 tag skill。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 它表 2 的 write-note 4.1 與 write-note-new-files 4.1 交給本 task。 |
| [[Task 148]] - 把 5 個 tag skill 搬到 skill-groups/archived | 它封存了讀寫 Tags 的另外 5 個 skill。 |

## 1. 背景

- write-note 建立每日筆記時寫 Tags: 行，並以 `database/tags.yaml` 確認每個 tag；write-note-new-files 在 New Notes 一節也這樣做。
- [[Task 148]] 之後，讀這些 Tags: 行的 add-tags-note 與 write-note-tags 已封存。

## 2. 結論

- write-note 與 write-note-new-files 不再讀 `database/tags.yaml`，也不再寫 `Tags:` 行與 Tags 欄位。
- prompt 有 `tags:` 行時，Step 0 告訴使用者不支援 tag，其餘照常寫。
- 每日筆記已有的 Tags 留著，兩個 skill 不讀也不改。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 兩個 skill 的 SKILL.md 與 README.md 中每一處和 tag 有關的 step、規則與 term。
- ✅ 還有哪些 skill 或檔案讀 `database/tags.yaml` 或每日筆記的 Tags: 行。

### 收集的資料

- 兩個 skill 和 tag 有關的地方：
  - SKILL.md：glossary 與 CONFIGURATION 的 **Tag database**、MUST FOLLOW 的 tag 規則、Prompt Examples 的 `tags:` 行、Step 0 的 Tags 輸入、寫 `Tags:` 行與 Tags 欄位的 step。
  - README.md：Dataflow 的 Tag database 與它的箭頭、使用者確認 tag 的說明、Step Purposes、Files Each Step Uses、When the Skill Is Changed 與測試。
- 其他檔案：
  - `common` 沒有其他 skill 讀 `database/tags.yaml` 或 Tags: 行；ask-note 讀每日筆記，但不讀 tag。
  - run-data-rules.md 與中文版以 `database\tags.yaml` 當 `database\` 的例子。
  - 這台電腦沒有 `database/tags.yaml`，它也從沒進過 git；vault 裡還沒有 write-note 的每日筆記。

### 要問使用者的問題

- ✅ 已經寫好的每日筆記裡的 Tags: 行要留著嗎？
- ✅ `database/tags.yaml` 要留著、封存還是刪掉？
- ✅ prompt 的 `tags:` 行要怎麼處理：忽略、報錯，還是說明已不支援？
- ✅ Prompt Examples 的 `tags:` 行要怎麼改？
- ✅ 要在 CHANGES.md 加一筆嗎？
- ✅ README 的測試要怎麼改？
- ✅ 要跑 check-skill 嗎？

### 使用者的回答

- 舊筆記的 `Tags:` 行與 Tags 欄位留著，兩個 skill 不讀也不改。
- `database/tags.yaml` 不在 repo 裡，run-data-rules.md 與中文版的例子換成 `database\skill-runs\`。
- prompt 有 `tags:` 行時，告訴使用者不支援 tag，其餘照常寫。
- 拿掉範例的 `tags:` 行；write-note-new-files 只有 tag 的 Prompt 2 整個拿掉。
- CHANGES.md 加一筆。
- README 的測試改成給 `tags:` 行，確認它只得到說明、不寫進筆記。
- 跑 check-skill，新的 entry 先拿給使用者看。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者規劃裡的問題
- ✅ Step 2 - 改兩個 skill 的 SKILL.md 與 README.md，以及 run-data-rules.md 與中文版
  - 拿掉 tag 的規則、term、範例與 step，加上「不支援 tag」的規則；README 重畫 Dataflow、重排藍色箭頭的編號，並改測試。
  - 中文版以 chinese skill 改，跑 parity 與 `--verify`；記錄了 run-data-rules.md 的 README 重記；md-style；CHANGES.md 加一筆。
- ✅ Step 3 - 以 check-skill 檢查兩個 skill，更新摘要表

## 5. 驗證

- `git grep` 在兩個 skill 的目錄找不到 `tags.yaml` 與 **Tag database**。
  - 結果：找不到；留下的 tag 字樣只有「不支援 tag」的規則、舊筆記的說明與測試。
- `/check-skill write-note` 與 `/check-skill write-note-new-files` 沒有新的 issue。
  - 結果：run 261119.20 兩個 skill 的六個 check 都是 ✅，沒有 entry；Skills Dashboard 的兩列由 ❌ 改成 ✅。
- 兩份 README 的手動測試：在暫存 vault 照 SKILL.md 各跑兩次。
  - 結果：write-note 第二次加上 section 2、Created 不變，兩次都說明不支援 tag，筆記沒有 `Tags:` 行與 Tags 欄位。
  - 結果：write-note-new-files 第一個檔是 wikilink，兩個同名的 `summary` 是 Markdown link，每日筆記本身被排除；第二次給 `tags:` 行，只得到說明，沒有加任何一行。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 提出
  - [[Task 24]] 的 Step 19 中，使用者決定拿掉兩個 skill 的 tag 功能；它表 2 的兩個 4.1 交給本 task。
- 收集資料與問問題
  - 找出兩個 skill 每一處和 tag 有關的地方，確認沒有其他 skill 讀 tag，也沒有 `database/tags.yaml`。
  - 分兩輪問使用者 7 個問題，使用者都選建議的選項。
- 改兩個 skill
  - 拿掉 tag 的規則、term、範例與 step，加上「不支援 tag」的規則；README 重畫 Dataflow 並改測試。
  - run-data-rules.md 與中文版換掉 `database\tags.yaml` 的例子，記錄它的 README 都重記。
- 檢查
  - check-skill run 261119.20 兩個 skill 的六個 check 都是 ✅。
  - 在暫存 vault 照 SKILL.md 跑兩份 README 的手動測試，兩個都通過。

#### 當天成果

- 狀態：完成——兩個 skill 不再處理 tag，check-skill run 261119.20 兩個都是六個 ✅
- 改動：write-note 與 write-note-new-files 的 SKILL.md 與 README.md、run-data-rules.md 與中文版（chinese run 261119.95，parity 0 failure，`--verify` 通過）、32 份記錄 run-data-rules.md 的 README 重記，全部 UNCHANGED；CHANGES.md 加一筆。
- commit：d59bda9 與本 task 檔的 commit，都只在本地。
- 兩份 README 的手動測試都通過；測試用暫存 vault，沒有寫 run record。
- 留下的問題：
  - scan_skill.py 沒有把 mermaid 標籤的 `&quot;` 解成 `"`，所以 write-note-new-files 的 `steps_not_drawn` 誤報 Step 2。
    已開成 [[Task 152]]。
