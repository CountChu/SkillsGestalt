# Task 144 - 用 check-md-deps 重記 common 裡 stale 的相依記錄

**Status**：
- 取消——併入 [[Task 55]]：它建立依賴巡檢的 chore，第一次巡檢處理本 task 要重記的記錄。

**Goal**：
- skill-groups/common 裡每一筆相依記錄都是 UNCHANGED：
  - 被依賴的文件改過之後，依賴方讀過改動、確認仍然成立，再重記。
  - 依賴方不再成立的，由使用者決定怎麼改，改完再重記。

**Raised**：
- 2026-11-19，重記 clean-checkpoints README 的 chore-rules.md 時，對整個 common 掃了一次，又找到 6 筆 stale 的記錄；使用者決定另開 task，用 check-md-deps 處理。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 55]] - 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件 | 本 task 併入它；55 建立定期巡檢的 chore，第一次巡檢處理本 task 要重記的記錄 |

## 1. 背景

2026-11-19 用 [scan_md_deps.py](../skill-groups/common/skills/check-md-deps/scripts/scan_md_deps.py) 掃 `skill-groups/common`：119 份文件，相依記錄 305 筆 UNCHANGED、7 筆 CHANGED、16 筆 UNRESOLVED，沒有格式問題。

- 7 筆 CHANGED 之中，clean-checkpoints README 記的 chore-rules.md 當天已讀過改動並重記（commit 400dd62）。
- 其餘 6 筆 CHANGED 見表 1。
- 16 筆 UNRESOLVED 都是 README-tmp 與它的中文版檔頭的 `{COMMON_PATH}` 連結，template 本來就解析不了，不必處理。

**表 1：還沒重記的 6 筆**

| 依賴方 | 被依賴的文件 | 記錄的日期 |
| --- | --- | --- |
| [asd-ste/README.md](../skill-groups/common/skills/asd-ste/README.md) 與中文版 | [chinese/SKILL.md](../skill-groups/common/skills/chinese/SKILL.md) | 2026-11-12 |
| [check-md-deps/SKILL.md](../skill-groups/common/skills/check-md-deps/SKILL.md) 與中文版 | [check-wiki-doc/SKILL.md](../skill-groups/common/skills/check-wiki-doc/SKILL.md) | 2026-11-12 |
| [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 與中文版 | [README-tmp.md](../skill-groups/common/templates/README-tmp.md) | 2026-11-15 |

## 2. 結論

- 做了什麼
  - 沒有做：使用者在 2026-11-30 把本 task 併入 [[Task 55]]。
- 怎麼驗證
  - —
- 沒做的
  - 表 1 的 6 筆到 2026-11-30：checking-criteria.md 與中文版已重記，UNCHANGED；check-md-deps 的檔頭已不再記 check-wiki-doc；asd-ste 的 README 與中文版 2026-11-28 重記過，又因 chinese 的 SKILL.md 改了而 CHANGED。
  - 2026-11-30 的掃描與第一次巡檢，在 [[Task 55]]。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 對 `skill-groups/common` 跑 `/check-md-deps`，取得每一筆 stale 的記錄從記錄那天起的 commit 與 diff。
- ⬜ 讀每一份依賴方用到被依賴文件的哪些內容。

### 收集的資料

—

### 要問使用者的問題

- ⬜ check-md-deps 的報告裡，哪些建議要套用。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 照「規劃」收集資料、問完問題之後再寫清楚。

## 5. 驗證

- 對 `skill-groups/common` 再跑一次 `scan_md_deps.py`：CHANGED 是 0 筆，UNRESOLVED 只剩 template 的 `{COMMON_PATH}` 連結。
- 有中文版的依賴方，中文版的相依記錄也是 UNCHANGED。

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

- 建立 task
  - 掃描結果與 6 筆 stale 的記錄寫進「1. 背景」的表 1。

#### 當天成果

- 狀態：尚未開始——已記下 2026-11-19 掃到的 6 筆 stale 的記錄，還沒跑 `/check-md-deps`。

### 2026-11-30

#### 當天摘要

- 併入 Task 55
  - 使用者決定把本 task 併入 [[Task 55]]：兩個 task 處理同一件事，[[Task 55]] 的第一次巡檢就是本 task 要做的。
  - 表 1 的 6 筆的現況寫進「2. 結論」；重掃的結果記在 [[Task 55]]。

#### 當天成果

- 狀態：取消——併入 [[Task 55]]：它建立依賴巡檢的 chore，第一次巡檢處理本 task 要重記的記錄。
