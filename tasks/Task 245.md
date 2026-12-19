# Task 245 - 6 份 RSDC 與標準文件跟上 data-types.md 並重記指紋

**Status**：
- 尚未開始——開好 task；還沒看這 6 份文件的內容。

**Goal**：
- 6 份還記著舊 `[[data-types]]` 指紋的文件跟上 `data-types.md`，並重記指紋。
  - 先看每份文件要不要跟上「前一次執行的紀錄」例外，再重記，最後跑 `check_rsdc.py`。

**Raised**：
- 2026-12-14，[[Task 253]] 結案時，6 份文件還記著舊的 `[[data-types]]` 指紋；使用者選另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 253]] - 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外 | 它改了兩份 template，並列出這 6 份文件，只列出不改。 |

## 1. 背景

`data-types.md` 在 2026-12-10 加上「前一次執行的紀錄」例外。
[[Task 253]] 讓 gen-rsdc-app 與 gen-rsdc-skill 的兩份 template 跟上，並重記它們的指紋。
這 6 份文件還記著舊的 `[[data-types]]` 指紋：
- AppDock、TaskBoard1621、Home 與 ReviewPage 的 RSDC；這 4 份也記著舊的 template 指紋。
- `RSDC-Standard.md` 與 `DFD.md`。

### 白話說明

這 6 份文件寫的時候，`data-types.md` 還沒有那個例外，所以記下的指紋是舊的。
一句話：逐份看要不要改內容，再重記指紋，讓檢查不再說它們過時。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 6 份文件的路徑，與各自記著的 `[[data-types]]` 指紋和 template 指紋。
- ⬜ 每份文件有沒有「前一次執行寫下的紀錄」要照例外寫進讀寫表。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 哪些文件要改內容，哪些只重記指紋；每份文件的中文版怎麼跟著改。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 照「收集的資料」與「使用者的回答」改內容，以 `depends_on.py record` 重記指紋，跑 `check_rsdc.py`。

## 5. 驗證

- 4 份 RSDC 的 `check_rsdc.py` 都 PASS，6 份文件的 `[[data-types]]` 指紋都是新的。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-14

#### 當天摘要

- 開 task
  - [[Task 253]] 結案時，使用者選另開本 task，範圍是看內容、重記指紋與檢查。

#### 當天成果

- 狀態：尚未開始——開好 task；還沒看這 7 份文件的內容。

### 2026-12-15

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 拿掉 SkillCompiler-RSDC

- [[Task 247]] 把 compile-skill 封存，SkillCompiler-RSDC 跟著搬到 `skill-groups/archived`，所以不在本 task 的範圍；7 份變成 6 份，5 份 RSDC 變成 4 份。
