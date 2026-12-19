# Task 234 - write-topic 接受 source: Task N，Source 寫成「Task N @ Forge 名稱」

**Status**：
- 完成——write-topic 接受 `source: Task N`，自己用 obsidian_link.py 組成 `[Task N @ <Forge name>](...)` 的連結；每個 section 的第一行是 `Source:`，有作者時下一行是 `Author:`，不再寫 `Forge:` 行與檔頭的 Source

**Goal**：
- write-topic 的 Source 可以寫成 `Task N`：它是 workspace 裡的一個 task。
  - Source 的連結文字是 `Task N @ <Forge name>`，連到那個 task 檔。
  - 已有的 topic 加一個新 section 時，檔頭的 Source 不變，新 section 的第二行寫 `Source: <連結>`。
  - 之後改成：每個 section 都在 `Forge:` 下面寫 `Source:` 與 `Author:`，新的 topic 檔頭不再寫它們。
  - 再改成：不寫 `Forge:` 行，`Source:` 行寫出 Forge。

**Raised**：
- 2026-12-17，一個 Forge 試跑 write-topic，把 task 的知識寫進共用的 wiki；使用者要 Source 寫成 `Task 49.11 @ <Forge 名稱>`

**Depends on**：
- —

**Related**：
- —

## 1. 背景

- 那個 Forge 比較了把 task 的知識寫進共用 wiki 的做法，用 write-topic 試跑一個 topic。
- write-topic 的 Source 原本只是 Markdown 連結，沒有規定連到 task 時怎麼寫。
- 很多 workspace 寫同一批 topic，`Task 49.11` 只在一個 workspace 裡是唯一的，所以連結文字要寫出 Forge 名稱。

### 白話說明

- 知識筆記會記下它從哪個 task 來。
- 好幾個專案都會寫同一個知識庫，只寫 task 的號碼分不出是哪個專案的。
- 一句話：來源寫成「task 號碼 @ 專案名稱」，並且可以點開那個 task。

## 2. 結論

- SKILL.md 加 **Task source** 這個詞：prompt 的 Source 是 `Task N` 或 `Task N.M` 時，就是 `{tasksDir}\Task N.md` 的 task。
- Step 0 找 task 檔；沒有就問使用者。
  有的話，跑 `obsidian_link.py <task 檔> --md --text "Task N @ <Forge name>"`，把印出的連結當 Source。
- Step 1：新的 topic 把連結寫在檔頭的 Source；已有的 topic 加 section 時，檔頭不變，新 section 的第二行寫 `Source: <連結>`；第一行仍是 `Forge: <Forge name>`。
- 之後改成：每個 section 的第二行寫 `Source: <連結>`，有作者時下一行寫 `Author: <名字>`；新的 topic 檔頭不再寫 Source 與 Author，舊的 topic 檔頭有的不改不刪。
  - 一個 topic 的各節可能來自不同來源，所以來源跟著節走。
- 再改成：節不寫 `Forge:` 行，第一行就是 `Source:`。
  - Task source 的連結文字已有 Forge；其他 Source 寫成 `Source: <連結> @ <Forge name>`；沒有 Source 寫 `Source: <Forge name>`。
  - 併進現有節時，在併進的文字上面加 `Source:` 行；舊的 `Forge:` 行不改不刪。
- Prompt Examples 加 Prompt 3；README 的 Dataflow 加 task 檔這個輸入，Files Each Step Uses 加 `tasksDir`、task 檔與 obsidian_link.py。
- 沒有加 CHANGES.md 的 entry：Forge 不必做任何事，舊的 topic 也不會 FAIL。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ write-topic 怎麼處理 Source，obsidian_link.py 能不能給連結文字。

### 收集的資料

- write-topic 的 Source 只在 Step 0 讀進來，Step 1 寫在檔頭；obsidian_link.py 有 `--text`，可以給連結文字。
- write-topic 沒有中文版。

### 要問使用者的問題

- ✅ prompt 怎麼給 task、`Forge:` 那一行、已有的 topic 加 section 時的 Source、要不要寫 CHANGES.md、要不要試跑、怎麼 commit。

### 使用者的回答

- 2026-12-17：
  - prompt 寫 `source: Task 49.11`，write-topic 自己組連結。
  - `Forge: <Forge name>` 那一行照舊保留。
  - 已有的 topic 加 section 時，檔頭的 Source 不變，新 section 的第二行寫 `Source: <連結>`。
  - 不寫 CHANGES.md，commit 寫 `No Forge change`。
  - 不試跑，只跑 lint 與 run_skill_checks。
  - 本 task 一個 commit。
- 2026-12-17，使用者要 Source 移到每節的下方，改 write-topic：
  - 所有 Source 都寫在每節的第二行 `Source: <連結>`，檔頭不再寫 Source。
  - Author 也移到節的下方，寫在 Source 下一行 `Author: <名字>`。
  - wiki 裡舊的 topic 照舊；下次加節時檔頭的 Source 保留。
  - 重開本 task，加 Step 4；不寫 CHANGES.md，commit 寫 `No Forge change`。
- 2026-12-17，使用者說 section 底下不用 `Forge:` 行了：
  - 所有節都不寫 `Forge:`；Source 不是 Task source 時，連結後面加 ` @ <Forge name>`。
  - 沒有 Source 的節寫 `Source: <Forge name>`，沒有連結。
  - 併進現有節時，在併進的文字上面加 `Source:` 行。
  - wiki 裡只改這次寫的 4 個 topic，其他照舊。
  - 重開本 task，加 Step 5；不寫 CHANGES.md。

## 4. 要做的

- ✅ Step 1 - SKILL.md 加 **Task source** 與 obsidian_link.py，Step 0 讀 `tasksDir` 並組連結，Step 1 寫 Source，加 Prompt 3。
- ✅ Step 2 - README.md 的 Dataflow 與 Files Each Step Uses 跟著改。
- ✅ Step 3 - 跑 lint_skill.py 與 run_skill_checks.py。
- ✅ Step 4 - Step 1 的檔頭拿掉 Source 與 Author，Body conventions 改成每節的 `Forge:` 下面寫 `Source:` 與 `Author:`；再跑 lint_skill.py 與 run_skill_checks.py。
- ✅ Step 5 - 不寫 `Forge:` 行：每節第一行是 `Source:`，寫出 Forge；Step 0 的 Forge name 說明跟著改；再跑 lint_skill.py 與 run_skill_checks.py。

## 5. 驗證

- lint_skill.py PASS：✅
- run_skill_checks.py 沒有 FAIL：✅，2 個 WARN 是改之前就有的相依紀錄，以及 gate.py 不必改（只檢查標題）。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-17

#### 當天摘要

- write-topic 的 Task source
  - 照使用者的回答，SKILL.md 與 README.md 加 `source: Task N` 與 `Task N @ <Forge name>` 的連結。
  - lint_skill.py PASS，run_skill_checks.py 沒有 FAIL。
- Source 移到每節的下方
  - 依使用者要求重開本 task：檔頭不再寫 Source 與 Author，每節的 `Forge:` 下面寫它們；舊 topic 的檔頭不改：Step 4 ✅。
- 不寫 `Forge:` 行
  - 依使用者要求：每節第一行是 `Source:`，Task source 的連結文字已有 Forge，其他 Source 加 ` @ <Forge name>`；Step 5 ✅。

#### 當天成果

- 狀態：完成——write-topic 接受 `source: Task N`，自己用 obsidian_link.py 組成 `[Task N @ <Forge name>](...)` 的連結；每個 section 的第一行是 `Source:`，有作者時下一行是 `Author:`，不再寫 `Forge:` 行與檔頭的 Source
- commit：開 task 與修改 write-topic 的同一個 commit；Step 4、Step 5 各一個 commit。
