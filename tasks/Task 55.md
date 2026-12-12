# Task 55 - 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件

**Status**：
- 尚未開始——[[Task 144]] 併入本 task；2026-11-30 掃本 workspace，152 筆 CHANGED 都在 common，留作第一次巡檢的對象；做法還沒決定。

**Goal**：
- 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立依賴巡檢的 chore 與摘要表的一列，定期找出本 workspace 檔頭紀錄 stale 的 md。
- 跑第一次巡檢，處理 2026-11-30 掃到的 152 筆 CHANGED，原是 [[Task 144]] 的工作：之後 `scan_md_deps.py` 對本 workspace 沒有 CHANGED，UNRESOLVED 與 MISSING 都有交代。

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
| [[Task 144]] - 用 check-md-deps 重記 common 裡 stale 的相依記錄 | 併入本 task：它要重記的記錄，成了第一次巡檢的對象。 |

## 1. 背景

- 文件在 header quote 記下它依賴的每份檔案的日期與指紋（[[Task 8]]）；被依賴的檔一改，`depends_on.py check` 就報 CHANGED，要有人讀過改動、確認依賴方仍然成立，再重記。
- 目前只有兩處會主動這樣做：asd-ste 的 Step 7 取代原檔時找出依賴方並重記，[[rerecord-ste-custom]] 重記 ste-custom.md；其他的修改之後，依賴方沒有人檢查。
  [[rerecord-ste-custom]] 只管 ste-custom.md 的紀錄，可以自動重記。
- check-md-deps 的 [scan_md_deps.py](../skill-groups/common/skills/check-md-deps/scripts/scan_md_deps.py) 可以一次掃一整個資料夾：每份文件 header quote 的每一筆紀錄，以及中文版是否跟上英文。
- [[Task 18]]、Task 30 那類「RSDC 沒跟上 template」，也會以 CHANGED 出現在巡檢裡；對齊本身要判斷，照舊開 task。
  Task 30 已移出本 workspace。
- 2026-11-30 掃本 workspace，排除記錄性的目錄：220 份文件，376 筆 UNCHANGED、152 筆 CHANGED、40 筆 MISSING、16 筆 UNRESOLVED，中文版 73 份都跟上了。
  - 152 筆 CHANGED 都在 `skill-groups/common`，大多是 [[Task 158]] 的子 task 這幾天改了 `skill-writing.md`、`run-data-rules.md` 與 `SKILL-tmp.md`，見表 1。
  - 40 筆 MISSING 都在 `skill-groups/archived`：封存的 skill 記的 `../../rules/` 等檔，在 archived 裡找不到。
  - 16 筆 UNRESOLVED 是 README-tmp 與它的中文版檔頭的 `{COMMON_PATH}` 連結，template 本來就解析不了。

**表 1：2026-11-30 掃到的 CHANGED，依被依賴的文件分**

| 被依賴的文件 | 筆數 |
| --- | --- |
| `rules/skill-writing.md` | 33 |
| 各 skill 的 `SKILL.md`，多半是 chinese 的 | 32 |
| `rules/run-data-rules.md` | 31 |
| `templates/SKILL-tmp.md` | 31 |
| `scripts/check_rsdc.py` | 10 |
| `gen-rsdc-app/assets/RSDC-App-tmp.md` | 6 |
| `gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md` | 4 |
| `rules/task-rules.md` | 2 |
| `compile-skill/references/SkillCompiler-RSDC.md` | 2 |
| `rules/chore-rules.md` | 1 |

### 白話說明

這裡的許多文件在開頭記下它依賴的其他檔，以及那份檔的指紋（由內容算出的一串碼，內容一改就不同）。
被依賴的檔一改，檢查就報 CHANGED（已改變），要有人讀過改動、確認依賴它的文件仍然正確再重記；沒有人做，文件就悄悄過時，也就是 stale。
本 task 要建立一個 chore（每次條件成立就要再做一次的例行工作），定期找出並處理這些過時的紀錄。
目前尚未開始，但已把做同一件事的另一個 task 併進來，也掃過一次：有 152 筆 CHANGED，都在共用的規則、template（給新文件照著寫的樣板）與 skill（給 AI agent 照著做的一份操作說明）裡。
多久做一次、各類結果怎麼處理等問題，還沒有問使用者。
下一步回答這些問題、建立 chore，再跑第一次巡檢，逐筆處理這 152 筆。
一句話：建立定期巡檢，找出並修正過時的依賴紀錄，第一次先清掉已掃到的 152 筆。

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
- 2026-11-30 的掃描見「1. 背景」；試掃的兩筆，check-md-deps 的檔頭已不再記 check-wiki-doc。

### 要問使用者的問題

- ⬜ 何時要做：例如每週一次，或當天 commit 很多的時候。
- ⬜ 怎麼處理 CHANGED：讀過改動仍然成立就重記；不成立的，修正或另開 task。
- ⬜ 怎麼分 UNRESOLVED：template 的 placeholder 是正常的，其他的要查原因。
- ⬜ 要不要寫一支包裝 script：掃本 workspace 一次，只列出 CHANGED 與 UNRESOLVED，並和上次比。
- ⬜ 和 [[rerecord-ste-custom]] 的分工：ste-custom.md 的紀錄由 Chore 1 自動重記，巡檢要不要略過它。
- ⬜ `skill-groups/archived` 的 40 筆 MISSING 要不要列進巡檢。

### 使用者的回答

- 範圍：本 workspace 的全部 md；wiki 的筆記有自己的 check-wiki-doc，不列進來；不含其他 workspace（[[Task 62.5]]）。
- 試掃找到的兩筆，留作第一次巡檢的對象：讀過 check-wiki-doc 的改動、確認 check-md-deps 仍然成立，再重記。
- 2026-11-30：[[Task 144]] 併入本 task；第一次巡檢的範圍是整個 workspace，排除記錄性的目錄 `tasks/`、`spikes/`、`database/`、`checkpoints/`、`report/`、`handoff/`、`experiment/` 與 `temp/`，處理 2026-11-30 的掃描。
- commit：本 task 的修改前綴 `task 55`。

## 4. 要做的

- ⬜ Step 1 - 決定「要問使用者的問題」五項，照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 chore 與摘要表的一列。
- ⬜ Step 2 - 需要的話，寫包裝 script。
- ⬜ Step 3 - 跑第一次：處理 2026-11-30 掃到的 152 筆 CHANGED，見表 1。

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

#### 當天摘要

- 範圍改成本 workspace
  - 範圍改成本 workspace 的全部 md，「要問使用者的問題」的包裝 script 與驗證跟著改（[[Task 62.5]]）。

#### 當天成果

- 狀態：尚未開始——範圍改成本 workspace 的全部 md。

### 2026-11-30

#### 當天摘要

- 併入 Task 144
  - 使用者決定把 [[Task 144]] 併入本 task：兩個 task 處理同一件事，本 task 的第一次巡檢就是 [[Task 144]] 要做的。
  - 對本 workspace 重掃一次，排除記錄性的目錄，結果寫進「1. 背景」的表 1；`skill-groups/archived` 的 MISSING 加進要問的問題。

#### 當天成果

- 狀態：尚未開始——[[Task 144]] 併入本 task；2026-11-30 掃本 workspace，152 筆 CHANGED 都在 common，留作第一次巡檢的對象；做法還沒決定。
- commit：287419e7。

### 2026-12-12

#### Task 184 轉來的 header CHANGED

- [[Task 184]] 的第 9 項：gen-skill、check-skill 與 imp-app 的 README.md，以及 check-skill 的 checking-criteria.md，header 有 CHANGED 的依賴；使用者決定轉給本 task 的巡檢。
