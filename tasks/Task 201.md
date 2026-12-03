# Task 201 - 修正 gen-rsdc-skill 在 check-skill run 261201.2 的既有 finding

**Status**：
- 完成——表 1 的 10 個 finding 都照 check-skill 的建議改好；check-skill run 261202.2 的 6 個 check 都是 ✅，沒有 finding。

**Goal**：
- 表 1 的每一個 finding 都決定改不改，要改的就改。
  - 改 skill 時照它 README 的 When the Skill Is Changed，最後再跑一次 `/check-skill gen-rsdc-skill`。

**Raised**：
- 2026-12-01，[[Task 175]] Step 8 的 check-skill run 261201.2 找到，使用者決定每個 skill 另開一個 task。

**Depends on**：
- [[Task 175]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 175]] - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | 它 Step 8 的 check-skill run 261201.2 找到表 1；跟它的修正有關的 finding 由它的 Step 9 修，不在表 1。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 共用 script 的問題在那裡。 |

## 1. 背景

- 表 1 是 check-skill run 261201.2 的 finding 中，跟 [[Task 175]] 的修正無關、原本就有的部分。
- run record 與 review page 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。
- [[Task 175]] 先改同一份 SKILL.md，所以等它結案再做，行號到時要重新確認。

**表 1：既有的 finding**

| # | 位置 | 種類 | Finding |
| --- | --- | --- | --- |
| 1 | `SKILL.md` L438、L443、L445–447 | issue | Step 6 自己寫出 c4 skill 的做法，已和 `c4-modeling-rules.md` 不一致；run 261127.13 報過 |
| 2 | `SKILL.md` L192、L404–405、L676 | issue | c4 只在 macOS 與 Linux 跑，本 skill 沒寫平台，還給 Windows 的指令 |
| 3 | `README.md` L98–188 | issue | Dataflow 少畫 Gate 讀 fingerprint（Step 0、12）、Step 9 讀 STE rules、Step 6 讀 `step_1.yaml` |
| 4 | `README.md` linkStyle | recommendation | `DT --> S2`、`RSDC --> S6`、`C4 --> S9` 應是藍色 |
| 5 | `SKILL.md` L660–661 | recommendation | Step 12 沒說 `gate.py` 以 1 結束時怎麼辦 |
| 6 | `README.md` L4、5、7、11、14 | recommendation | header quote 有 5 個 CHANGED |
| 7 | `SKILL.md` L90、L93 | recommendation | CONFIGURATION 的 structurizr 與 target scripts and data 是定義，後者在 L57 已定義過 |
| 8 | `SKILL.md` L92 | recommendation | CONFIGURATION 的 shared report rules 全檔沒用到 |
| 9 | `SKILL.md` L9 | recommendation | description 寫 cites only the Specification，內文是 chapters 1 and 2 |
| 10 | `SKILL.md` L663 | recommendation | 寫 `step_{N}.yaml`，沒用已定義的 Step file |

### 白話說明

[[Task 175]] 用 check-skill（檢查 skill 的 skill）檢查了 gen-rsdc-skill，找到一些跟那個 task 無關、原本就有的問題。
這個 task 逐項決定要不要改、怎麼改，改完再檢查一次。
一句話：修好 gen-rsdc-skill 原本就有的 10 個 finding。

## 2. 結論

- 做了什麼
  - SKILL pair：Step 6 改成指向 c4 的規則；本 skill 只在 macOS 與 Linux 執行，Step 0 在 Windows 停下；Step 12 交代 Gate 以 1 結束；CONFIGURATION 刪掉兩行，structurizr 移進 DEDICATED TERMINOLOGY；description 改成 Requirements and Specification；Step 12 用 step file。
  - README pair：Dataflow 加 6 條箭頭、3 條改藍色，圖例與 Files Each Step Uses 跟著改；讀了 4 筆 CHANGED 的改動，都不必改本 skill，重記後 15 筆都 UNCHANGED。
  - CHANGES.md 一則，告訴 Forge 不要在 Windows 上跑本 skill。
- 怎麼驗證
  - `run_skill_checks.py gen-rsdc-skill` 沒有 FAIL，只剩 lint 原有的 8 個 rule 9 WARN，都只說流程。
  - check-skill run 261202.2 跑 check 1 到 6，都是 ✅，0 個 issue、0 個 recommendation；Skills Dashboard 的 gen-rsdc-skill 從 ❌ 4 · 10 變成 ✅ 0 · 0。
- 沒做的
  - check-skill 的兩個 checker defect 照舊：`test_gate.py` 被列成沒被提到的 script，`assets/` 的 template 與 `gate.md` 的 kind 不對；它們是 check-skill 的問題，不在本 task。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

- 表 1 的 10 項在 2026-12-02 的檔裡都還成立，行號見表 2；check-skill run 261201.2 的 `entries.json` 給了每一項的問題與改法。
- #6 從 5 筆 CHANGED 變成 4 筆：`depends_on.py` 已重記，還有 md-style.md、skill-writing.md、run-data-rules.md 與 c4/SKILL.md。
- c4/SKILL.md L65：c4 只在 macOS 與 Linux 跑，它的 Gate 在 Windows 停下。
- Step 0 的 `.venv` 那一行是 SKILL-tmp.md 的共用句子，給兩個平台的路徑。

**表 2：表 1 每一項在 2026-12-02 的位置，與 check-skill 的編號**

| # | check-skill | 現在的位置 |
| --- | --- | --- |
| 1 | 4.1 | `SKILL.md` L441、L446、L448–L450 |
| 2 | 5.1 | `SKILL.md` L192、L681 |
| 3 | 6.1 | `README.md` 的 mermaid、L198、Files Each Step Uses 的 Step 9 |
| 4 | 6.2 | `README.md` L189 的 linkStyle |
| 5 | 1.2 | `SKILL.md` L665–L666 |
| 6 | 1.3 | `README.md` L4、L5、L7、L11 |
| 7 | 1.4 | `SKILL.md` L90、L93 |
| 8 | 4.3 | `SKILL.md` L92 |
| 9 | 3.1 | `SKILL.md` L9 |
| 10 | 4.2 | `SKILL.md` L668 |

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- #1：只指向 c4 的規則：保留什麼指向 `c4-modeling-rules.md` 的「Updating a Workspace File」，export 照 c4 skill 的 export step，不抄指令，只留原因「每個 view 都嵌入 software system 的名稱」。
- #2：MUST FOLLOW 加一條，本 skill 只在 macOS 與 Linux 跑，Step 0 在 Windows 停下；拿掉 Step 12 的 `Stop-Process`；description 不改，`.venv` 那一行照留。
- #3、#4：照 check-skill 的建議全改：加 6 條箭頭、3 條改藍色、重編 linkStyle，圖例加一句，Files Each Step Uses 的 Step 9 加 reads the STE rules。
- #5、#7、#8、#9、#10：都照 check-skill 的建議改。
- #6：讀每個檔記錄之後的改動，需要時改 SKILL 與 README，再重記。
- 驗證：`run_skill_checks.py` 加完整的 `/check-skill gen-rsdc-skill`。
- 每個 Step 一個 commit；CHANGES.md 一則。

## 4. 要做的

- ✅ Step 1 - 收集資料、問完問題。
- ✅ Step 2 - SKILL pair：#1、#2、#5、#7、#8、#9、#10；SKILL-tw.md 用 chinese skill 改；CHANGES.md 一則。
- ✅ Step 3 - README pair：#3、#4、#6；README-tw.md 用 chinese skill 改。
- ✅ Step 4 - 驗證：`run_skill_checks.py gen-rsdc-skill` 與 `/check-skill gen-rsdc-skill`。

## 5. 驗證

- 表 1 每一項都有決定，要改的都已改。
- `/check-skill gen-rsdc-skill` 沒有表 1 改過的 finding；`check_tasks.py` 通過。
- 結果：通過；check-skill run 261202.2 的 6 個 check 都是 ✅，表 1 的 10 項與上次其他 4 項都不再出現。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - [[Task 175]] Step 8 的試跑與 check-skill 找到表 1 的問題，使用者決定另開本 task。

#### 當天成果

- 狀態：尚未開始——表 1 列了 10 個 finding，還沒有收集資料。

### 2026-12-02

#### 當天摘要

- Step 1：收集資料與問問題
  - 10 項都還成立，位置見表 2；#6 剩 4 筆 CHANGED。
  - 問了兩輪 8 題，使用者都選了 check-skill 的建議，見「使用者的回答」。
- Step 2：SKILL pair
  - #1、#2、#5、#7、#8、#9、#10 改好；`SKILL-tw.md` 用 chinese run 261202.16，parity 與 verify 0 個 failure。
  - CHANGES.md 一則。
- Step 3：README pair
  - #3、#4 改好 Dataflow；#6 的 4 個檔讀過，都不必改本 skill，見表 3，重記後都 UNCHANGED。
  - `README-tw.md` 用 chinese run 261202.17，parity 與 verify 0 個 failure。
- Step 4：驗證
  - `run_skill_checks.py` 沒有 FAIL；check-skill run 261202.2 的 6 個 check 都是 ✅，Skills Dashboard 跟著更新。

#### 當天成果

- 狀態：完成——表 1 的 10 個 finding 都照 check-skill 的建議改好；check-skill run 261202.2 的 6 個 check 都是 ✅，沒有 finding。
- commit 是 fc956323、d4cc664d、2deec560 與本次結案，都只在本地的 m1。

**表 3：#6 的 4 個檔記錄之後的改動**

| 檔 | 改了什麼 | 本 skill 要不要改 |
| --- | --- | --- |
| `md-style.md` | `check_md_style.py` 加 `--skip` | 不必 |
| `skill-writing.md` | 句子改寫並指向 lint 的規則 8、9；加「Python script 寫檔用 LF」 | 不必：`gate.py` 不寫檔 |
| `run-data-rules.md` | 加三句，指向 lint 的規則 5、6、7 | 不必 |
| `c4/SKILL.md` | TERMINOLOGY 與 CONFIGURATION 變短，step saver 一行，範例路徑改成 AppDock | 不必：Step 5 的輸出、export 與平台都沒變 |
