# Task 199 - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題

**Status**：
- 完成——表 1 的 12 個問題都已照使用者的決定處理：11 項改了程式或說明，#9 只在說明加一句；各 script 的 test 通過。

**Goal**：
- 表 1 的每一個問題都決定改不改，要改的就改。
  - 改 script 時照它的 rule doc 與 test，改 skill 時照它 README 的 When the Skill Is Changed。

**Raised**：
- 2026-12-01，[[Task 175]] Step 8 的兩次試跑與三次 check-skill 找到，使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 175]] - 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | 表 1 的問題來自它 Step 8 的 gen-rsdc-skill run 261201.1、gen-rsdc-app run 261201.2 與 check-skill run 261201.1 到 261201.3。 |

## 1. 背景

- 這些問題在共用的 script 與檢查程式，不在單一 skill 的文字裡，所以和 [[Task 200]]、[[Task 201]]、[[Task 202]] 分開。
- run record 與 Working Dir 在 `database/` 與 `checkpoints/`，git 不收，只在這台電腦。

**表 1：共用 script 與檢查程式的問題**

| # | 位置 | 問題 |
| --- | --- | --- |
| 1 | `depends_on.py`；gen-rsdc-app `SKILL.md` L297；gen-rsdc-skill `SKILL.md` L505、L642 | 寫的檔不在 workspace 時，`record --config config.yaml` 找不到 `external/` 的 `[[ASD-STE100_ISSUE9.pdf]]`，要加 `--root` |
| 2 | `depends_on.py --cited`；gen-rsdc-skill `SKILL.md` L612 | 範例把引用寫在 inline code，照抄的 agent 也寫成 inline code，`--cited` 把它當範例，報 cites no section |
| 3 | `check_rsdc.py` 規則 3 | 對 skill 自己的記帳程式（`save_step.py`、`--new-run`、`--set`）給 WARN，雖然 Step 4 已決定它們留在 skill |
| 4 | `check_rsdc.py` 規則 12；gen-rsdc-app `SKILL.md` L365–366 | 規則 12 不跳過 template twin 的 shared line，一般意義的用字也 WARN；SKILL.md 要消掉所有 WARN，沒說可以附理由保留 |
| 5 | `check_rsdc.py` 規則 25、29、41 | 規則 41 把程式的常數「Rule copies」當 C4 元素，規則 25 把「Recycle bin」當 stage；規則 29 的訊息寫 Role Name，和 [[Task 175]] #9 的說法不一致 |
| 6 | `clean_checkpoints.py` L137–139；`test_clean_checkpoints.py` | #15 之後這個分支不會成立，訊息不會出現；測試沒有 #13 的不含副檔名比對 |
| 7 | check-skill 的 `scan_skill.py` | `unused_terms` 只看 glossary，抓不到 CONFIGURATION 定義了卻沒用的 term；把 `test_gate.py` 列為 SKILL.md 沒提到的 script |
| 8 | check-skill `SKILL.md` L96 | 說不寫 step file，但 step saver 依 Checkpoint Dir 寫 `step_N.yaml` |
| 9 | compile-skill 的 `scan_source.py`，gen-rsdc-skill 也用它 | 只接受 `.../skills/<name>/SKILL.md` 的路徑，副本不放在 `skills/` 底下就不能跑 |
| 10 | check-skill 的 `update_dashboard.py` | 把 `dashboard/skills.md` 的說明段落寫成一行多句，hook 的 md-style 擋下 commit，要再跑 `reformat_md.py --mode clean` |
| 11 | c4 的 `open_viewer.py` L163–173 | 自己啟動的 server 因 port 被占而結束，但別的 server 在那個 port 回應，script 仍印出 started 與一個不存在的 PID |
| 12 | `save_step.py` L269–270、L294–295 | 搭配 `--no-step-file` 時，`--stopped` 的原因只寫進 step file，沒有 step file 的 skill（例如 chinese）就丟掉原因 |

### 白話說明

[[Task 175]] 最後試跑了兩個寫設計文件的 skill（給 AI agent 照著做的一份操作說明），也用 check-skill（檢查 skill 的 skill）檢查了三個 skill。
過程中發現幾支大家共用的程式（script）與檢查程式有誤報、少了參數，或說明和實際做的不一樣。
這個 task 逐項決定要不要改、怎麼改，現在 12 項都處理好了。
一句話：修好試跑時共用程式出的 12 個小毛病。

## 2. 結論

- 12 項都照使用者的決定處理，分 4 個 step，各 commit 一次：
  - Step 1：`check_rsdc.py` 的規則 3、12、41 少給誤報，規則 29 的訊息改成 Component Name（#3、#4、#5）。
  - Step 2：`depends_on.py` 在 vault 之外以 `config.yaml` 的目錄找 `[[Name]]`，gen-rsdc-skill 說引用不放進 inline code（#1、#2）。
  - Step 3：check-skill 也找 CONFIGURATION 沒用到的 term、不列 `test_*`，dashboard 一行寫一句，`SKILL.md` 不再說沒有 step file（#7、#8、#10）。
  - Step 4：`clean_checkpoints.py` 拿掉死碼並加 case，`scan_source.py` 說明副本的位置，`open_viewer.py` 不印不存在的 PID，`save_step.py` 在 run record 記停下的原因（#6、#9、#11、#12）。
- 沒有 test 的 `depends_on.py`、`scan_skill.py` 與 `update_dashboard.py`，以舊版與新版在副本上比對驗證；`open_viewer.py` 新加了 `test_open_viewer.py`。
- 照使用者的決定，沒有再試跑 gen-rsdc-skill 與 gen-rsdc-app。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 表 1 每一項在現在的檔裡是否仍成立，以及可以怎麼改。

### 收集的資料

- 12 項都仍成立；表 1 的行號已改成 2026-12-02 的位置，#9 的 `scan_source.py` 是 compile-skill 的。
- #1：試跑的副本在 scratchpad，`vault_root()` 找不到 `.obsidian` 與 `.git`，就只找 skillGroups，而 `external/` 不是 skill group。
- #2：`depends_on.py` 把 inline code 裡的 `§` 當範例，`depends_on.md` 也這樣寫。
- #3：規則 3 讀 `SKILL.md` 每一段 inline code 的程式名與 flag，沒有例外。
- #4：gen-rsdc-app 要求以 chinese 關掉本次造成的每個 WARN，沒有保留的寫法。
- #5：規則 41 對沒有 C4 元素的 external input 給 WARN，template 的 `{COPIES}` 本來不畫；規則 25 的 WARN 已寫「unless the word is used in another sense」；規則 29 的訊息寫 Role Name，template 寫 `{COMPONENT_1}`。
- #6：`path_of()` 一定給路徑，所以 `tasks_dir is None` 不會成立；16 個 case 沒有只寫不含副檔名名稱的 task。
- #7：`script_step_references()` 不跳過 `test_*`，`overview_candidates()` 跳過；`unused_terms` 只算 TERMINOLOGY 的 term，CONFIGURATION 的只列在 `terms_defined_in_configuration`。
- #8：`checkpoints/check-skill/261201.3/` 有 `step_0.yaml` 到 `step_4.yaml`。
- #10：`LEGEND` 與 `NOTE` 是一行多句的常數。
- #11：`answers(url)` 成立就印 started，不看自己啟動的 process 還在不在。
- #12：`save()` 只把 `--stopped` 的原因寫進 step file。

### 要問使用者的問題

- ✅ 表 1 每一項改不改、怎麼改。
- ✅ 要怎麼分 step 與 commit。

### 使用者的回答

- #1：找不到 vault 而給了 `--config` 時，以 `config.yaml` 所在的目錄找 `[[Name]]`；範例不改。
- #2：gen-rsdc-skill 加一句，引用寫成一般文字，不放進 inline code；script 不改。
- #3：規則 3 不看跑 `{skillGroups.common}/scripts/` 的共用 script 的 inline code。
- #4：規則 12 不數 twin 裡和 template twin 一字不差的句子；gen-rsdc-app 不改。
- #5：規則 41 不要求 `{COPIES}` 有 C4 元素，規則 29 的訊息改成 Component Name；規則 25 不改。
- #6：拿掉不會成立的分支，加一個不含副檔名名稱的 case。
- #7：`unused_terms` 也算 CONFIGURATION 的 term，`script_step_references()` 跳過 `test_*`。
- #8：改 check-skill L96，step file 也列在 Working Dir 的檔裡。
- #9：不改程式，只在說明加一句：副本也放在 `skills/<name>/` 下。
- #10：`update_dashboard.py` 直接一行寫一句。
- #11：網址有回應之後也確認自己啟動的 server 還在，不在就以 `1` 結束。
- #12：run record 一律記 `--stopped` 的原因。
- 分 4 個 step，每個 step commit 一次，每個 step 在 `CHANGES.md` 加一則；改了的 script 跑它的 test，改了的 skill 跑 `run_skill_checks.py`，不再試跑 skill。

## 4. 要做的

- ✅ Step 1 - `check_rsdc.py`（#3、#4、#5）：改規則 3、12、29、41，rule doc 與中文版，`test_check_rsdc.py` 加 case；README 照 When the Skill Is Changed。
- ✅ Step 2 - `depends_on.py` 與 gen-rsdc-skill（#1、#2）：改 `depends_on.py`、rule doc 與中文版與 test；gen-rsdc-skill `SKILL.md` 與中文版加一句。
- ✅ Step 3 - check-skill（#7、#8、#10）：改 `scan_skill.py`、`update_dashboard.py` 與 test，`SKILL.md` L96 與中文版。
- ✅ Step 4 - 其他（#6、#9、#11、#12）：`clean_checkpoints.py`、`scan_source.py` 的說明、`open_viewer.py`、`save_step.py`、rule doc 與 test。

## 5. 驗證

- 表 1 每一項都有決定，要改的都已改，各 script 的 test 通過。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 12 項都是單一 script 或 skill 的修正，做法已寫在各自的 rule doc、docstring 與 `CHANGES.md`。

## 7. 日誌

### 2026-12-01

#### 當天摘要

- 開 task
  - [[Task 175]] Step 8 的試跑與 check-skill 找到表 1 的問題，使用者決定另開本 task。

#### 當天成果

- 狀態：尚未開始——表 1 列了 9 個問題，還沒有收集資料。

### 2026-12-02

#### 當天摘要

- 加 3 個問題
  - [[Task 175]] Step 11 的再試跑找到 #11 與 #12，`update_dashboard.py` 的 #10 也加進來。
- 收集資料與問問題
  - 表 1 的 12 項都仍成立，行號改到現在的位置；使用者分四輪答完，#5 到 #7 先看了說明的網頁。
- Step 1 與 Step 2
  - `check_rsdc.py` 的規則 3、12、41 少給誤報，規則 29 的訊息改成 Component Name；80 of 80 passed。
  - `depends_on.py` 在 vault 之外以 `config.yaml` 的目錄找 `[[Name]]`；gen-rsdc-skill 說引用不放進 inline code。
- Step 3
  - check-skill 也找 CONFIGURATION 沒用到的 term、不列 `test_*`，dashboard 一行寫一句，`SKILL.md` L96 改正。
- Step 4 與結案
  - `clean_checkpoints.py`、`scan_source.py`、`open_viewer.py` 與 `save_step.py` 照決定改，加了 `test_open_viewer.py`；寫了結論與知識。

#### 當天成果

- 狀態：完成——表 1 的 12 個問題都已照使用者的決定處理：11 項改了程式或說明，#9 只在說明加一句；各 script 的 test 通過。
- 4 次 commit：Step 1 `7da965b0`、Step 2 `36c740f6`、Step 3 `129bc0f6`，與 Step 4。
- chinese run 261202.10 到 261202.15 改了 6 份中文版，parity 與 verify 都是 0 failure；`CHANGES.md` 加 4 則。
