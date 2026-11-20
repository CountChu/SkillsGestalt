# Task 152 - scan_skill.py 比對 Dataflow 的 step 時解開 mermaid 標籤的 HTML entity

**Status**：
- 完成——scan_skill.py 先解開 mermaid 標籤的 entity，write-note-new-files 與 reformat-md 不再被誤報

**Goal**：
- scan_skill.py 比對 Dataflow 的 step 名稱前，先解開 mermaid 標籤裡的 HTML entity：
  - 標籤 `Step 2 - Write the &quot;New Notes&quot; Section` 與標題 `Step 2 - Write the "New Notes" Section` 算同一個 step。
  - write-note-new-files 與 reformat-md 的 `steps_not_drawn` 與 `processes_not_steps` 不再列出它們的 Step 2。

**Raised**：
- 2026-11-19，[[Task 149]] 以 check-skill run 261119.20 檢查 write-note-new-files 時，facts 誤報它的 Step 2 沒有畫在 Dataflow，而圖其實有畫。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 149]] - 拿掉 write-note 與 write-note-new-files 的 tag 功能 | 它的 check-skill run 261119.20 把這個缺陷記成 checker defect。 |

## 1. 背景

- mermaid 的標籤不能直接寫 `"`，所以 write-note-new-files 的 README.md 把 Step 2 寫成 `S2(["Step 2 - Write the &quot;New Notes&quot; Section"])`。
- scan_skill.py 的 dataflow facts 以標籤的原文比對 Workflow 的 `## Step N` 標題（`steps_not_drawn` 與 `processes_not_steps`，scan_skill.py 約第 735 行），沒有先把 `&quot;` 換回 `"`。
- 結果是 check 6 要自己判斷這是誤報；run 261119.20 把它記成 checker defect。

## 2. 結論

- scan_skill.py 讀 mermaid 標籤時，把 HTML 形式（如 `&quot;`、`&amp;`）與 mermaid 形式（如 `#quot;`、`#34;`）的 entity 解成字元。
- 只解完整、代表一個字元的 entity，其他文字照原樣，所以 `#notanentity;` 不變。
- write-note-new-files 與 reformat-md 的 Step 2 不再被報成沒有畫在 Dataflow。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ scan_skill.py 從哪裡讀 mermaid 節點的標籤，哪些 facts 用到這個標籤。
- ✅ 其他 skill 的 README 是否也有 `&quot;`、`&amp;` 或 `#quot;` 這類寫法。

### 收集的資料

- `dataflow()` 以 `MERMAID_NODE` 讀每個節點的標籤，記在 `nodes`；`edges`、`multi_writer_records`、`records_edited_in_turn` 等都用這個標籤當名稱，`steps_not_drawn` 與 `processes_not_steps` 拿它比對 step 標題。
- 有 entity 的 README 有兩份：write-note-new-files 的 `&quot;New Notes&quot;`，與 reformat-md 的 `Step 2 - Verify &amp; Report`；兩個都被誤報。
- 沒有 README 用 mermaid 形式的 `#quot;`。

### 要問使用者的問題

- ✅ 只解開比對用的名稱，還是 facts 裡記下的標籤也改成解開後的文字？
- ✅ 要不要同時支援 mermaid 自己的 `#quot;` 寫法？
- ✅ 要在 check-skill 的 SKILL.md 補一句嗎？
- ✅ 要在 CHANGES.md 加一筆嗎？
- ✅ 驗證要怎麼做？
- ✅ 要跑 `/check-skill check-skill` 嗎？
- ✅ reformat-md 要列進 Goal 嗎？

### 使用者的回答

- 讀標籤時就解開，facts 都記解開後的文字。
- 一起支援 mermaid 的 `#quot;` 與 `#34;`。
- 不改 SKILL.md，只改 script，在 script 加註解。
- 不加 CHANGES.md：Forge 不必做事，也沒有 PASS 變 FAIL。
- 以改前與改後的 script 掃描 common 的全部 skill，比對 facts。
- 只跑 check-skill README 列的 scan 檢查，不跑完整的 `/check-skill check-skill`。
- reformat-md 列進 Goal 與驗證。

## 4. 要做的

- ✅ Step 1 - 收集資料，問使用者規劃裡的問題
- ✅ Step 2 - 改 scan_skill.py
  - 加 `mermaid_text()`，在 `dataflow()` 記下標籤前解開 entity；以改前與改後的 script 各掃描一次 common 的全部 skill，比對 facts。
- ✅ Step 3 - 跑 check-skill README 列的檢查，更新摘要表

## 5. 驗證

- 以 check-skill 重新掃描 write-note-new-files 與 reformat-md：`steps_not_drawn` 與 `processes_not_steps` 都是空的。
  - 結果：兩個 skill 的這兩項都是空的，標籤記成 `Step 2 - Write the "New Notes" Section` 與 `Step 2 - Verify & Report`。
- 以 check-skill 掃描其他有 Dataflow 的 skill：這兩項 facts 與修改前相同。
  - 結果：common 的 20 個 skill，除了上面兩個的標籤，facts 只有 check-skill 的 scan_skill.py 行號不同，因為它多了 16 行。
- check-skill README 列的檢查。
  - 結果：asd-ste、gen-skill 與 check-skill 的 README 沒有缺標題、沒有缺 step，header quote 全是 UNCHANGED；check-skill 兩份 README 的 `depends_on.py check` 都是 UNCHANGED；`/check-skill check-skill` 照使用者的決定沒有跑。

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
  - [[Task 149]] 的 check-skill run 261119.20 中，facts 誤報 write-note-new-files 的 Step 2 沒有畫在 Dataflow；使用者決定開成新 task。
- 收集資料與問問題
  - 找到 `dataflow()` 拿標籤原文比對 step 標題，也找到 reformat-md 的 `&amp;` 有同樣的誤報。
  - 分兩輪問使用者 7 個問題，使用者都選建議的選項。
- 改 scan_skill.py
  - 加 `mermaid_text()`，第一版讓 `#notanentity;` 被解成 `¬anentity;`，改成只解完整、代表一個字元的 entity。
  - 改前與改後各掃描一次 common 的 20 個 skill，只有兩個標籤與誤報改變。

#### 當天成果

- 狀態：完成——scan_skill.py 先解開 mermaid 標籤的 entity，write-note-new-files 與 reformat-md 不再被誤報
- 改動：scan_skill.py 加 `mermaid_text()`；check-skill README 列的檢查都通過；沒有加 CHANGES.md。
- commit：4a445f8 與本 task 檔的 commit，都只在本地。
- 留下的問題：Skills Dashboard 的 reformat-md 列還是上一次 check-skill 的結果，要等下一次 check-skill 才會更新。
