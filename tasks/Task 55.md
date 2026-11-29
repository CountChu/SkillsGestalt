# Task 55 - 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件

**Status**：
- 尚未開始——試掃時已找到兩筆 stale 的紀錄，留作第一次巡檢的對象；做法還沒決定。

**Goal**：
- 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立依賴巡檢的 chore 與摘要表的一列，定期找出本 workspace 檔頭紀錄 stale 的 md。
- 跑第一次巡檢，處理試掃找到的兩筆：之後 `scan_md_deps.py` 對本 workspace 沒有 CHANGED，UNRESOLVED 都有交代。

**Raised**：
- 2026-10-18，檢視哪些 task 適合做成 chore 時提出：只有 asd-ste 取代原檔時與 [[rerecord-ste-custom]] 會重記依賴，其他人改了被依賴的檔，依賴它的文件就悄悄變成 stale。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 8]] - 文件依賴的檢查方式——依賴方記下被依賴方的 hash | 決定文件以指紋記錄依賴。 |
| [[Task 53]] - 建立 chore：會重複做的例行工作 | 建立 chore 制度。 |
| [[Task 18]] - 讓已寫好的 RSDC 跟上對齊後的 template | RSDC 跟上 template；巡檢會找出還沒跟上的部分。 |
| [[Task 165.2]] - 加 reportDir，MD report 與 Skills Dashboard 放進 workspace | 它讓 `report/` 進 workspace 的 git；巡檢的範圍要決定算不算 report。 |

## 1. 背景

- 文件在 header quote 記下它依賴的每份檔案的日期與指紋（[[Task 8]]）；被依賴的檔一改，`depends_on.py check` 就報 CHANGED，要有人讀過改動、確認依賴方仍然成立，再重記。
- 目前只有兩處會主動這樣做：asd-ste 的 Step 7 取代原檔時找出依賴方並重記，[[rerecord-ste-custom]] 重記 ste-custom.md；其他的修改之後，依賴方沒有人檢查。
  [[rerecord-ste-custom]] 只管 ste-custom.md 的紀錄，可以自動重記。
- check-md-deps 的 [scan_md_deps.py](../skill-groups/common/skills/check-md-deps/scripts/scan_md_deps.py) 可以一次掃一整個資料夾：每份文件 header quote 的每一筆紀錄，以及中文版是否跟上英文。
- [[Task 18]]、Task 30 那類「RSDC 沒跟上 template」，也會以 CHANGED 出現在巡檢裡；對齊本身要判斷，照舊開 task。
  Task 30 已移出本 workspace。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 試掃 SkillsGestalt 的 `.github` 與 `mods`。

### 收集的資料

- 試掃 SkillsGestalt 的 `.github` 與 `mods`：102 份文件中 45 份有依賴，紀錄 109 筆 UNCHANGED、2 筆 CHANGED、36 筆 UNRESOLVED，中文版 38 份都跟上了。
  - CHANGED 的兩筆：check-md-deps 的 SKILL.md 與 SKILL-tw.md 記的 check-wiki-doc 的 SKILL.md，一直沒有人發現。
  - UNRESOLVED 的 36 筆是 README-tmp 草稿檔頭的 `{COMMON_PATH}` 連結，template 本來就解析不了。

### 要問使用者的問題

- ⬜ 何時要做：例如每週一次，或當天 commit 很多的時候。
- ⬜ 怎麼處理 CHANGED：讀過改動仍然成立就重記；不成立的，修正或另開 task。
- ⬜ 怎麼分 UNRESOLVED：template 的 placeholder 是正常的，其他的要查原因。
- ⬜ 要不要寫一支包裝 script：掃本 workspace 一次，只列出 CHANGED 與 UNRESOLVED，並和上次比。
- ⬜ 和 [[rerecord-ste-custom]] 的分工：ste-custom.md 的紀錄由 Chore 1 自動重記，巡檢要不要略過它。

### 使用者的回答

- 範圍：本 workspace 的全部 md；wiki 的筆記有自己的 check-wiki-doc，不列進來；不含其他 workspace（[[Task 62.5]]）。
- 試掃找到的兩筆，留作第一次巡檢的對象：讀過 check-wiki-doc 的改動、確認 check-md-deps 仍然成立，再重記。
- commit：本 task 的修改前綴 `task 55`。

## 4. 要做的

- ⬜ Step 1 - 決定「要問使用者的問題」五項，照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 chore 與摘要表的一列。
- ⬜ Step 2 - 需要的話，寫包裝 script。
- ⬜ Step 3 - 跑第一次：處理試掃找到的兩筆。

## 5. 驗證

- `check_chores.py` 與 `check_tasks.py` 都 PASS。
- 第一次巡檢之後，`scan_md_deps.py` 對本 workspace 沒有 CHANGED，UNRESOLVED 都有交代。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - 記下試掃的結果與兩筆 stale 的紀錄。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下；試掃時已找到兩筆過期的紀錄，留作第一次巡檢的對象。
- 試掃的結果記在「收集的資料」；兩筆 stale 的紀錄留作第一次巡檢的對象。

### 2026-10-19

#### 範圍改成本 workspace

- 範圍改成本 workspace 的全部 md，「要問使用者的問題」的包裝 script 與驗證跟著改（[[Task 62.5]]）。
