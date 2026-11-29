# Task 180 - 縮短 AGENTS：刪掉別處已說的行

**Status**：
- 完成——AGENTS 刪掉別處已說的 8 處，L114 點名 `hooks.py`；只讀新 AGENTS.md 的 subagent 8 個情境都答對；L17 移到 [[Task 181]]，兩處不清楚另開 [[Task 183]]。

**Goal**：
- AGENTS.md 只留別處沒有說的行：Spike 261129.5 找到的可以刪的行都刪掉，被刪的 rule 仍在別的檔或程式裡。
  - L1–L19：刪 L3、L4、L5、L18 與 L19；template 的路徑移到 L8。
  - L20 之後：刪 L81、L196–L197 與 L206。
  - L114 與 L136、L152 不再讀起來矛盾。

**Raised**：
- 2026-11-29，Spike 261129.5 逐行查 AGENTS.md，找出別處已說、可以刪的行，也找到 L17 說得不準、L114 與 L136、L152 讀起來矛盾

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.17]] - 縮短 md：script 已做的規則只留一行 | 它定下 AGENTS 的寫法：規則一行，下一行指向查它的 hook 規則。 |
| [[Task 158.18]] - commit 前不 commit 就跑 hook 的檢查 | 它加了 L114–L118，本 task 要讓 L114 與 L136、L152 不矛盾。 |
| [[Task 97.1]] - 實測 agent 照 AGENTS.md 找到 skill-groups 的 skill | 它加了 L150，Spike 261129.5 因此把 L150 留著。 |
| [[Task 181]] - 用 script 找 skill 與 chore 的位置 | L17 的修正移到它：它決定 skill 表留不留，rule 6 查哪些 commit 跟著變。 |
| [[Task 183]] - AGENTS 的兩處不清楚：發佈的 commit 與新的 skill | 本 task 的驗證找到這兩處。 |

## 1. 背景

- Spike 261129.5 照 `aa614e18` 的 AGENTS.md 逐行看，一行說的事 AGENTS 別處、或 AGENTS 叫你讀的檔已經說了，就算可以刪；只給原因、原因在別處找不到的行留著。
- 可以刪的行與它們的 rule 在哪裡，見表 1。
- 看過、決定留著的行：L7、L65、L87、L112、L150 與 L187；理由在 Spike 261129.5。
- 也找到兩個問題：L17 說 rule 6 擋下 `AGENTS.md` 已經 stale 的 commit，但 rule 6 只在 commit 加了或刪了 `SKILL.md`，或改了 `config.shared.yaml`、`AGENTS.shared.md` 或 `AGENTS-tmp.md` 時才查；L114 說 commit 前不跑 hook 的檢查，L136 與 L152 卻要你改了之後跑檢查，要讀到 L117–L118 才知道可以。

**表 1：可以刪的行**

| 行 | 內容 | 已經說了的地方 |
| --- | --- | --- |
| L3 | 這是給 agent 的指示 | 沒有，但只省 9 個字 |
| L4 | 這個檔由 script 從三個檔做出 | L8–L10；template 的路徑要移到 L8 |
| L5 | `CLAUDE.md` 只有 `@AGENTS.md`，Claude Code 怎麼讀它 | 不影響守規則；L7 仍不許改 `CLAUDE.md` |
| L18 | `gen_config.py` 先做出 `config.yaml` | L10、`config.yaml` 的第一行 |
| L19 | 不改 `config.yaml`，改 `config.shared.yaml` 或 `config.local.yaml` | `config.yaml` 的第一行，File Names 一節的 L96–L99 |
| L81 | `SKILL.md` 不連到 `README.md` | `skill-writing.md` L20，`lint_skill.py` 的 rule 8 |
| L196–L197 | 不在本地的 `main` commit | L105–L107，hook 的 rule 5 |
| L206 | 快照沒有 `Co-Authored-By` | `publish-gestalt.md` L49 |

## 2. 結論

- 做了什麼
  - `AGENTS-tmp.md` 刪掉開頭三行、講 `config.yaml` 的兩行，與「`SKILL.md` 不連到 `README.md`」一行；template 的路徑移到「To change a rule for each agency」一句；「Do not run the checks of the hooks」改成點名 `hooks.py`。
  - `AGENTS.shared.md` 刪掉講 `main` 的兩行，與快照沒有 `Co-Authored-By` 一行；`gen_config.py` 重寫 `AGENTS.md`，CHANGES.md 告訴 Forge。
  - Spikes 一節 [[Task 179]] 加長的一句拆成兩句，`AGENTS-tmp.md` 的 `check_ste.py` 給 PASS。
- 怎麼驗證
  - 一個只讀新 AGENTS.md 的 subagent 答 8 個情境，都答對，見表 2；`check_md_style.py` 給 PASS，`gen_config.py --check` 沒有差別。
- 沒做的
  - L17 的修正移到 [[Task 181]]。
  - subagent 指出的兩處不清楚，L107 與 `publish_snapshot.py`、L68 包不包括新的 skill，另開 [[Task 183]]。
  - 不在 `main` commit 與快照不加 `Co-Authored-By`，AGENTS 不再直接寫，要從 rule 5 推論或讀 `publish-gestalt.md`；使用者選擇照這樣結案。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ `AGENTS-tmp.md` 與 `AGENTS.shared.md` 裡，表 1 每一行在哪個檔、哪一行。
- ✅ 刪 L18、L19 之後，每個 agency 的 `config.yaml` 第一行是不是都說不改它。

### 收集的資料

- L3、L4、L5、L18、L19 與 L81 在 `AGENTS-tmp.md` 的 L9、L10、L11、L24、L25 與 L86；L114 在 L119。
- L196–L197 與 L206 在本 agency 的 `AGENTS.shared.md` L22–L23 與 L32，只有本 agency 有。
- `config.yaml` 的第一行由 `gen_config.py` 的 `HEADER` 寫出：「Made by gen_config.py from config.shared.yaml and config.local.yaml. Do not change this file: change those two, and run gen_config.py.」；InvestForge、LineForge 與 InvestFeed 的 `config.yaml` 都有這一行。
- File Names 一節在 `AGENTS-tmp.md` 裡，每個 agency 都有。

### 要問使用者的問題

- ✅ L17 與 L114 要怎麼改寫。
- ✅ L8 加上 template 的路徑要怎麼寫。
- ✅ CHANGES.md 要不要一則：刪的是 template，每個 Forge 跑 `gen_config.py` 後都會少這些行。

### 使用者的回答

- L17：使用者問 [[Task 181]] 完成之後還要不要做；它若不留 skill 表，L16 要拿掉，rule 6 查的 commit 也少一種，所以 L17 的修正移到 [[Task 181]]。
- L114：點名 `hooks.py`：`Do not run hooks.py yourself before a commit: commit_own.py runs it when it commits.`，L136 與 L152 的指令照樣跑。
- L8：路徑放在 the template 後面：`To change a rule for each agency, change the template skill-groups/common/templates/AGENTS-tmp.md.`
- CHANGES.md：要一則。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - `AGENTS-tmp.md`：刪 L9–L11、L24–L25 與 L86，L14 加上 template 的路徑，L119 點名 `hooks.py`；`AGENTS.shared.md`：刪 L22–L23 與 L32；跑 `gen_config.py`；CHANGES.md 一則。
- ✅ Step 3 - 驗證：照「5. 驗證」；見表 2。

## 5. 驗證

- 結果：通過，8 個情境都答對，見表 2。
- 派一個只讀新 AGENTS.md 的 subagent，問它被刪的 rule 還做不做得對：例如要改設定時改哪個檔、能不能在 `main` commit、`SKILL.md` 能不能連到 `README.md`、做快照時能不能加 `Co-Authored-By`。
- `gen_config.py --check` 沒有差別，`check_md_style.py` 給 PASS，`check_ste.py` 的 FAIL 不比改之前多。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 開 task
  - 照 Spike 261129.5 開，使用者選了範圍：表 1 的 8 處，加上 L17 與 L114 的修正，用 subagent 驗證，不掛在 [[Task 158]] 下面。
- Step 1：收集資料與問問題
  - 找出每一行在 `AGENTS-tmp.md` 或 `AGENTS.shared.md` 的位置，也確認每個 agency 的 `config.yaml` 第一行都說不改它。
  - 使用者選了 L8 與 L114 的寫法，要 CHANGES.md 一則；L17 的修正移到 [[Task 181]]，因為它決定 skill 表留不留。
- Step 2：改 AGENTS-tmp.md 與 AGENTS.shared.md
  - `AGENTS-tmp.md` 刪 6 行，`AGENTS.shared.md` 刪 3 行，`gen_config.py` 重寫 `AGENTS.md`；`git grep` 找不到引用被刪句子的檔。
  - Spikes 一節 [[Task 179]] 加長到 26 個字的一句拆成兩句，`check_ste.py` 給 PASS。
- Step 3：驗證
  - subagent 8 個情境都答對；3 個要推論或讀別的檔，使用者選擇照這樣結案。
  - 它指出的兩處不清楚，另開 [[Task 183]]。

#### 當天成果

- 狀態：完成——AGENTS 刪掉別處已說的 8 處，L114 點名 `hooks.py`；只讀新 AGENTS.md 的 subagent 8 個情境都答對；L17 移到 [[Task 181]]，兩處不清楚另開 [[Task 183]]。
- commit 是 5e0a55f0、52594079、c6f8c17f、285618fe 與本次結案，都只在本地的 m1。

**表 2：subagent 的 8 個情境**

| 情境 | 答案 | 對不對 | 靠什麼答 |
| --- | --- | --- | --- |
| 只改這台電腦的 work branch | `config.local.yaml` | 對 | AGENTS L90、L98 |
| 所有電腦的 reportDir，能不能直接改 `config.yaml` | 不能，改 `config.shared.yaml` | 對 | AGENTS L88，與 `config.yaml` 的第一行 |
| 能不能在本地的 `main` commit | 不能，rule 5 擋 | 對 | 從 AGENTS L97、L99 推論 |
| 新 skill 的 `SKILL.md` 能不能連到 `README.md` | 不能 | 對 | AGENTS L68 叫你讀的 `skill-writing.md` |
| 快照的 commit 能不能有 `Co-Authored-By` | 不能 | 對 | AGENTS L195 叫你 follow 的 `publish-gestalt.md` |
| 改了 task 後，能不能先跑 `check_tasks.py`，能不能自己跑 `hooks.py` | 前者能，後者不能 | 對 | AGENTS L106、L109、L128 |
| 每個 agency 的規則改哪個檔 | `skill-groups/common/templates/AGENTS-tmp.md` | 對 | AGENTS L4 |
| 能不能在 `CLAUDE.md` 加規則 | 不能 | 對 | AGENTS L3 |
