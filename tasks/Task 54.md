# Task 54 - 建立 Chore 3：定期以 check-skill 檢查每個 skill

**Status**：
- 尚未開始——等 [[Task 165.2]] 把 Skills Dashboard 搬進 workspace 之後再做。

**Goal**：
- 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 `chores/Chore 3.md` 與摘要表的一列，定期以 check-skill 檢查 common 的每個 skill。
- 跑 Chore 3 的第一次：Skills Dashboard 上有它查過的每個 skill 的一列。

**Raised**：
- 2026-10-18，建立 chore 制度（[[Task 53]]）時列出的第三件例行工作：Skills Dashboard 只有 asd-ste 一列，其他 skill 的檢查結果不是還沒有，就是會隨 template 與 skill 的修改而變成 stale。

**Depends on**：
- [[Task 165.2]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 原本的依賴；已完成，common 的 skill 都是新格式。 |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | Task 24 依賴它——2.10、2.11 以 STE 版取代 README-tmp 與 SKILL-tmp。 |
| [[Task 53]] - 建立 chore：會重複做的例行工作 | 建立 chore 制度；[[rerecord-ste-custom]] 與 [[keep-english]] 是前兩個 chore。 |
| [[Task 40]] - 更新 asd-ste 的對照頁 | 記下 asd-ste 那一列的兩個 ❌，等使用者決定 description 怎麼改。 |

## 1. 背景

- check-skill 對一個 skill 做 6 項檢查：Template alignment、Config conformance、Description accuracy、Terminology usage、Cross-platform compatibility 與 Dataflow。
  每檢查一次，[update_dashboard.py](../skill-groups/common/skills/check-skill/scripts/update_dashboard.py) 就把結果合併進 Skills Dashboard 中那個 skill 的一列。
- Skills Dashboard 現在是 `{wikiDir}/dashboard/skills.md`，SkillsGestalt 的 `wikiDir` 是 iCloud 的 Obsidian vault SkillsLlmWiki，不在 git 裡。
  [[Task 165.2]] 會把它搬進 workspace 的 `dashboard/`，並進 git；Chore 3 照搬好之後的位置寫。
  repo 裡的 `dashboard/skill-dashboard.html` 是另一份，記的是 skill 的 token 用量。
- 提出時的現況：表上只有 asd-ste 一列，Verdict 是 ❌ 2 · 0——description 超過 1024 字元，也沒提到 Step 6 會啟動審核伺服器。
  SkillsGestalt 的 common 有 31 個 skill、InvestForge 的 dedi 有 17 個，都還沒有列。
  2026-11-25 時，common 有 20 個 skill；5 個 tag skill 已移到 `skill-groups/archived`。
- 檢查結果會變成 stale：template（SKILL-tmp、README-tmp）、skill-writing.md 或 check-skill 的準則一改，每個 skill 都要重查。
  skill 被別的 session 改了，Needs check 不會自動打勾，只有 check-skill 自己的 Step 6 改它時才會標。
- 原本等 [[Task 24]]：[[Task 32]] 的 2.10、2.11 以 STE 版取代兩份 template，Task 24 再把其餘 skill 改成新格式；在那之前全面檢查，多半只會報不符 template。
  Task 24 已完成。
- 現在等 [[Task 165.2]]：它把 Skills Dashboard 搬進 workspace 並進 git；先建 Chore 3，它的位置與執行紀錄的寫法就要再改一次。

### 白話說明

本 task 要建立 Chore 3，一個 chore（每次條件成立就要再做一次的例行工作），定期用 check-skill 檢查每個 skill（給 AI agent 照著做的一份操作說明）。
check-skill 本身也是一個 skill，它對一個 skill 做 6 項檢查，再把結果寫進 Skills Dashboard（列出每個 skill 檢查結果的總表）。
目前總表上只有一個 skill 有結果，而且 skill 或它依據的 template（給新文件照著寫的樣板）一改，舊的結果就過時了。
目前尚未開始，在等另一個 task 把總表搬進本 repository（用 git 管理版本的資料夾），免得 Chore 3 寫好又要改。
使用者已決定只查共用的 skill，也同意在使用者閒置、用量額度足夠時自動跑一小批，結果等使用者審過才 commit（把修改正式存成一個版本）。
下一步等總表搬好，再決定多久查一次、一批查幾個等問題，建立 Chore 3，並跑第一次。
一句話：等總表搬好之後，建立定期檢查每個 skill 的例行工作，讓總表上的結果保持最新。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

—

### 要問使用者的問題

- ⬜ 何時要做：例如 template、skill-writing.md 或 check-skill 的準則改了，或某個 skill 在儀表板的 Checked 日期之後被改過。
- ⬜ 一次查幾個、先查哪些：common 的 20 個 skill 一次全跑太久，要定分批的大小與先後，例如還沒有列的、Checked 最舊的、Needs check 打勾的。
- ⬜ 只檢查、不修改：check-skill 的 Step 6 會改 skill；chore 要不要只列出結果，修改另開 task。
- ⬜ 找 stale skill 的 script：比對每個 skill 資料夾在 git 裡最後一次修改的日期與儀表板的 Checked，列出該查的。
- ⬜ 執行紀錄：[[Task 165.2]] 完成後儀表板在 git 裡，Chore 3 的執行紀錄還要寫什麼，例如這次查了哪些 skill、各自的 Verdict，或只寫儀表板的 commit。
- ⬜ 閒置時自動跑：用排程工作定時醒來，使用者閒置、額度也夠時，才跑 Chore 3 的一小批；排程多久醒一次、一批查幾個。

### 使用者的回答

- 範圍：common 的 skill；不含其他 skill group（[[Task 62.5]]）。
- Skills Dashboard：common 的檢查結果寫進 SkillsLlmWiki 的 `dashboard/skills.md`；`wikiDir` 由根目錄的 [config.yaml](../config.yaml) 給（[[Task 62.6]]）。
- 時機：原本是等 [[Task 24]] 做完再做；Task 24 已完成，現在等 [[Task 165.2]]。
- commit：本 task 的修改前綴 `task 54`；Chore 3 每次執行的前綴是 `chore 3`。
- 閒置時自動跑：
  - 閒置：所有 session 都沒在跑，且最後活動超過 30 分鐘。
  - 額度：5 小時用量 < 50%，且每週用量 < 70%；不符合就直接結束。
  - 結果：只更新儀表板與執行紀錄，不 commit，等使用者回來審過再 commit。

## 4. 要做的

- ⬜ Step 1 - 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 決定「要問使用者的問題」五項，建立 `chores/Chore 3.md` 與摘要表的一列。
- ⬜ Step 2 - 需要的話，寫找 stale skill 的 script。
- ⬜ Step 3 - 跑 Chore 3 的第一次。

## 5. 驗證

- `check_chores.py` 與 `check_tasks.py` 都 PASS。
- Chore 3 第一次執行之後，儀表板上有它查過的每個 skill 的一列。

## 6. 知識

### 適合寫成新 topic

#### 閒置時自動跑用得到的工具

- 範圍：Claude 桌面 app 的 Code 分頁。
- 工具：
  - 額度：`get_usage` 給 5 小時與每週的用量百分比與重置時間，也給 session 的 context 用量。
  - 定時啟動：排程工作（scheduled task）以 cron 或一次性的時間開一個新 session。
  - app 要開著；關著時，要等下次打開才跑。
  - 閒置：沒有直接的訊號。
  - `list_sessions` 給每個 session 的狀態與 `lastActivityAt`，由它們判斷是否閒置。
- 來源：
  - 2026-11-25 在 Claude 桌面 app 的 Code 分頁查到的工具。

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 提出
  - 背景記下 Skills Dashboard 的位置與現況；範圍定為兩個 skill group，其餘五項做的時候再決定。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下，等 [[Task 24]] 把其餘 skill 改成新格式之後再做。
- 範圍是兩個 skill group；Skills Dashboard 的位置與現況記在「背景」。

### 2026-10-19

#### 當天摘要

- 範圍改成只有 common
  - 範圍改成只有 common 的 skill，「要問使用者的問題」的 skill 數跟著改成 30 個（[[Task 62.5]]）。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下，等 [[Task 24]] 把其餘 skill 改成新格式之後再做。
- 範圍只有 `common` 的 skill，共 30 個。

### 2026-10-20

#### 當天摘要

- Skills Dashboard 的位置
  - 「使用者的回答」加上 Skills Dashboard 的位置：SkillsLlmWiki，由根目錄的 config.yaml 給（[[Task 62.6]]）。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下，等 [[Task 24]] 把其餘 skill 改成新格式之後再做。
- Skills Dashboard 的位置是 SkillsLlmWiki。

### 2026-11-25

#### 當天摘要

- 依賴改成 Task 165.2
  - [[Task 24]] 已完成，Depends on 改成 [[Task 165.2]]，Task 24 移到 Related。
  - 背景補上 Skills Dashboard 現在與 165.2 之後的位置，以及 common 有 20 個 skill。
  - 問題的 skill 數改成 20 個，執行紀錄那一題照 165.2 之後的儀表板改寫。
- 閒置時自動跑
  - 問題加一題：閒置、額度也夠時，由排程工作自動跑 Chore 3 的一小批。
  - 使用者的回答記下閒置的判斷、額度的門檻與不自動 commit；排程頻率與批次大小留給 Step 1。
  - 知識記下 `get_usage`、排程工作與 `lastActivityAt`。

#### 當天成果

- 狀態：尚未開始——等 [[Task 165.2]] 把 Skills Dashboard 搬進 workspace 之後再做。
- Depends on 改成 [[Task 165.2]]；問題加了閒置時自動跑的一題，使用者已回答閒置、額度與不自動 commit。

### 2026-11-27

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 改格式

- 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。
