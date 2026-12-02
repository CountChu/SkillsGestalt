# Task 202 - 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding

**Status**：
- 尚未開始——表 1 列了 8 個 finding，還沒有收集資料。

**Goal**：
- 表 1 的每一個 finding 都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，最後再跑一次 `/check-skill clean-checkpoints`。

**Raised**：
- 2026-12-01，[[Task 175]] Step 8 的 check-skill run 261201.3 找到，使用者決定每個 skill 另開一個 task。

**Depends on**：
- [[Task 175]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 175]] - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | 它 Step 8 的 check-skill run 261201.3 找到表 1；跟它的修正有關的 finding 由它的 Step 9 修，不在表 1。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 共用 script 的問題在那裡。 |

## 1. 背景

- 表 1 是 check-skill run 261201.3 的 finding 中，跟 [[Task 175]] 的修正無關、原本就有的部分。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。
- [[Task 175]] 先改同一份 SKILL.md，所以等它結案再做，行號到時要重新確認。

**表 1：既有的 finding**

| # | 位置 | 種類 | Finding |
| --- | --- | --- | --- |
| 1 | `SKILL.md` L49 | issue | `run step N` 少了 template 的兩句：`run step 0` 開新 run，其他 `run step N` 接最後一個 run |
| 2 | `SKILL.md` L134、L181 | issue | 指令用反斜線路徑，在 bash 與 zsh 下失敗 |
| 3 | `README.md` L4–8 | recommendation | header quote 有 5 個 CHANGED |
| 4 | `SKILL.md` L190–193 | recommendation | Step 3 沒說 `recycle` 以 2 結束時怎麼辦 |
| 5 | `SKILL.md` L105 | recommendation | 說只用標準函式庫，和 L38、L189 的 send2trash 矛盾，又和 L37 重複 |
| 6 | `SKILL.md` L128、L144、L172 | recommendation | 寫 `step_N.yaml`，沒用已定義的 Step file |
| 7 | `SKILL.md` L34–35 | recommendation | CONFIGURATION 的 Workspace configuration 與 Checkpoints 內文沒用到 |
| 8 | `test_clean_checkpoints.py` L58、L146、L167 | recommendation | `mkdtemp` 的暫存目錄只在正常結束時才刪，應用 try/finally |

### 白話說明

[[Task 175]] 用 check-skill（檢查 skill 的 skill）檢查了 clean-checkpoints，找到一些跟那個 task 無關、原本就有的問題。
這個 task 逐項決定要不要改、怎麼改，改完再檢查一次。
一句話：修好 clean-checkpoints 原本就有的 8 個 finding。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 表 1 每一項改不改、怎麼改。
- ⬜ 要怎麼分 step 與 commit。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後再寫清楚。

## 5. 驗證

- 表 1 每一項都有決定，要改的都已改。
- `/check-skill clean-checkpoints` 沒有表 1 改過的 finding；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-01

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 175]] Step 8 的試跑與 check-skill 找到表 1 的問題，使用者決定另開本 task。

