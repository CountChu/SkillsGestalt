# Task 199 - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題

**Status**：
- 尚未開始——表 1 列了 12 個問題，還沒有收集資料。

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
| 1 | `depends_on.py`；gen-rsdc-app `SKILL.md` L290–293；gen-rsdc-skill `SKILL.md` L501、L638 | 寫的檔不在 workspace 時，`record --config config.yaml` 找不到 `external/` 的 `[[ASD-STE100_ISSUE9.pdf]]`，要加 `--root` |
| 2 | `depends_on.py --cited`；gen-rsdc-skill `SKILL.md` L587、L608 | 範例把引用寫在 inline code，照抄的 agent 也寫成 inline code，`--cited` 把它當範例，報 cites no section |
| 3 | `check_rsdc.py` 規則 3 | 對 skill 自己的記帳程式（`save_step.py`、`--new-run`、`--set`）給 WARN，雖然 Step 4 已決定它們留在 skill |
| 4 | `check_rsdc.py` 規則 12；gen-rsdc-app `SKILL.md` L357–358 | 規則 12 不跳過 template twin 的 shared line，一般意義的用字也 WARN；SKILL.md 要消掉所有 WARN，沒說可以附理由保留 |
| 5 | `check_rsdc.py` 規則 25、29、41 | 規則 41 把程式的常數「Rule copies」當 C4 元素，規則 25 把「Recycle bin」當 stage；規則 29 的訊息寫 Role Name，和 [[Task 175]] #9 的說法不一致 |
| 6 | `clean_checkpoints.py` L138–139；`test_clean_checkpoints.py` | #15 之後這個分支不會成立，訊息不會出現；測試沒有 #13 的不含副檔名比對 |
| 7 | check-skill 的 `scan_skill.py` | `unused_terms` 只看 glossary，抓不到 CONFIGURATION 定義了卻沒用的 term；把 `test_gate.py` 列為 SKILL.md 沒提到的 script |
| 8 | check-skill `SKILL.md` L96 | 說不寫 step file，但 step saver 依 Checkpoint Dir 寫 `step_N.yaml` |
| 9 | gen-rsdc-skill 的 `scan_source.py` | 只接受 `.../skills/<name>/SKILL.md` 的路徑，副本不放在 `skills/` 底下就不能跑 |
| 10 | check-skill 的 `update_dashboard.py` | 把 `dashboard/skills.md` 的說明段落寫成一行多句，hook 的 md-style 擋下 commit，要再跑 `reformat_md.py --mode clean` |
| 11 | c4 的 `open_viewer.py` L163–173 | 自己啟動的 server 因 port 被占而結束，但別的 server 在那個 port 回應，script 仍印出 started 與一個不存在的 PID |
| 12 | `save_step.py` L269–270、L294–295 | 搭配 `--no-step-file` 時，`--stopped` 的原因只寫進 step file，沒有 step file 的 skill（例如 chinese）就丟掉原因 |

### 白話說明

[[Task 175]] 最後試跑了兩個寫設計文件的 skill（給 AI agent 照著做的一份操作說明），也用 check-skill（檢查 skill 的 skill）檢查了三個 skill。
過程中發現幾支大家共用的程式（script）與檢查程式有誤報、少了參數，或說明和實際做的不一樣。
這個 task 逐項決定要不要改、怎麼改。
一句話：修好試跑時共用程式出的 12 個小毛病。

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

- 表 1 每一項都有決定，要改的都已改，各 script 的 test 通過。
- `check_tasks.py` 通過。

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

- 狀態：尚未開始——表 1 列了 9 個問題，還沒有收集資料。

### 2026-12-02

#### 加 3 個問題

- [[Task 175]] Step 11 的再試跑找到 #11 與 #12，使用者決定加進本 task；#10 是 Step 8 補跑 `update_dashboard.py` 時碰到的，使用者也決定加進來。
