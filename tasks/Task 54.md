# Task 54 - 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill

**Status**：
- 完成——建立了 [[recheck-skills]] 與 `stale_skills.py`，第一次查了 build-bundle、asd-ste 與 reformat-md；排程另開 [[Task 254]]。

**Goal**：
- 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 建立 `chores/recheck-skills.md` 與摘要表的一列，定期以 check-skill 檢查 common 的每個 skill。
- 跑 recheck-skills 的第一次：Skills Dashboard 上有它查過的每個 skill 的一列。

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
- Skills Dashboard 原本是 `{wikiDir}/dashboard/skills.md`，在 iCloud 的 Obsidian vault SkillsLlmWiki，不在 git 裡。
  [[Task 165.2]] 已把它搬進 workspace 的 [dashboard/skills.md](../dashboard/skills.md)，並進 git；`wikiDir` 也改名為 `llmWikiDir`。
  repo 裡的 `dashboard/skill-dashboard.html` 是另一份，記的是 skill 的 token 用量。
- 提出時的現況：表上只有 asd-ste 一列，Verdict 是 ❌ 2 · 0——description 超過 1024 字元，也沒提到 Step 6 會啟動審核伺服器。
  SkillsGestalt 的 common 有 31 個 skill、InvestForge 的 dedi 有 17 個，都還沒有列。
  2026-11-25 時，common 有 20 個 skill；5 個 tag skill 已移到 `skill-groups/archived`。
  2026-12-13 時，common 有 22 個 skill，儀表板有 20 列（表 1）。
- 檢查結果會變成 stale：template（SKILL-tmp、README-tmp）、skill-writing.md 或 check-skill 的準則一改，每個 skill 都要重查。
  skill 被別的 session 改了，Needs check 不會自動打勾，只有 check-skill 自己的 Step 6 改它時才會標。
- 原本等 [[Task 24]]：[[Task 32]] 的 2.10、2.11 以 STE 版取代兩份 template，Task 24 再把其餘 skill 改成新格式；在那之前全面檢查，多半只會報不符 template。
  Task 24 已完成。
- 後來等 [[Task 165.2]]：它把 Skills Dashboard 搬進 workspace 並進 git，先建 chore 的話，位置與執行紀錄的寫法就要再改一次。
  Task 165.2 已完成。

### 白話說明

本 task 要建立 recheck-skills，一個 chore（每次條件成立就要再做一次的例行工作），定期用 check-skill 檢查每個 skill（給 AI agent 照著做的一份操作說明）。
check-skill 本身也是一個 skill，它對一個 skill 做 6 項檢查，再把結果寫進 Skills Dashboard（列出每個 skill 檢查結果的總表）。
目前總表上 22 個 skill 有 20 個有結果，但 skill 或它依據的 template（給新文件照著寫的樣板）一改，舊的結果就過時了。
目前尚未開始；原本等的另一個 task 已把總表搬進本 repository（用 git 管理版本的資料夾），可以開始做了。
使用者已決定只查共用的 skill，也同意在使用者閒置、用量額度足夠時自動跑一小批，結果等使用者審過才 commit（把修改正式存成一個版本）。
下一步決定多久查一次、一批查幾個等問題，建立 recheck-skills，並跑第一次。
一句話：建立定期檢查每個 skill 的例行工作，讓總表上的結果保持最新。

## 2. 結論

- [[recheck-skills]] 是 private 的 chore：`stale_skills.py list` 列出 stale skill，一批 3 個以 check-skill 查到 Step 5，不改 skill。
  - 優先序：儀表板沒有列、Needs check 打勾、沒有指紋、skill 改過、共用檔改過；同一級 Checked 最舊的先查。
- [stale_skills.py](../skill-groups/common/scripts/stale_skills.py) 比內容指紋，不比 git 日期，因為每次發佈之後 git 的日期都是快照那天；指紋存在 [skill-fingerprints.json](../dashboard/skill-fingerprints.json)。
- 第一次：build-bundle ❌ 4 · 7、asd-ste ❌ 7 · 11、reformat-md ❌ 3 · 10；imp-dodo-ctl 要封存，不查；還剩 20 個 stale skill。
- 閒置時自動跑的排程另開 [[Task 254]]。
- 結案後的修改：每次執行後，這一批有 finding 時建立一個 task，每個 finding 一列；閒置時自動跑也建，但不 commit。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- 2026-12-13 的 Skills Dashboard（[dashboard/skills.md](../dashboard/skills.md)）見表 1，依 Checked 由舊到新排。
  - common 有 22 個 skill，儀表板有 20 列；沒有列的是 build-bundle 與 imp-dodo-ctl。
  - Needs check 打勾的有 6 列：表示 skill 在 Checked 之後被改過。
  - Checked 最舊的是 asd-ste，其次是 compile-skill 與 reformat-md。

**表 1：2026-12-13 Skills Dashboard 的 common**

| Skill | Checked | Verdict | Needs check |
| --- | --- | --- | --- |
| asd-ste | 2026-11-15 | ✅ 0 · 0 | ✓ |
| compile-skill | 2026-11-18 | ❌ 4 · 3 | — |
| reformat-md | 2026-11-18 | ❌ 2 · 5 | ✓ |
| check-md-deps | 2026-11-19 | ❌ 1 · 2 | ✓ |
| check-rsdc | 2026-11-19 | ❌ 1 · 5 | ✓ |
| ask-note | 2026-11-27 | ❌ 1 · 1 | — |
| check-wiki-doc | 2026-11-27 | ✅ 0 · 0 | — |
| chinese | 2026-11-27 | ❌ 1 · 2 | — |
| write-note | 2026-11-27 | ❌ 1 · 0 | — |
| write-note-new-files | 2026-11-27 | ❌ 1 · 1 | — |
| write-topic | 2026-11-27 | ❌ 2 · 1 | — |
| reduce-md | 2026-11-30 | ❌ 1 · 6 | — |
| clean-checkpoints | 2026-12-02 | ⚠️ 0 · 1 | — |
| gen-rsdc-app | 2026-12-02 | ✅ 0 · 0 | — |
| gen-rsdc-skill | 2026-12-02 | ✅ 0 · 0 | — |
| c4 | 2026-12-04 | ❌ 7 · 11 | — |
| check-skill | 2026-12-04 | ⚠️ 0 · 3 | — |
| explain-findings | 2026-12-04 | ❌ 1 · 3 | ✓ |
| gen-skill | 2026-12-04 | ❌ 2 · 5 | — |
| imp-app | 2026-12-04 | ⚠️ 0 · 1 | ✓ |
| build-bundle | — | — | — |
| imp-dodo-ctl | — | — | — |

### 要問使用者的問題

- ✅ 何時要做：例如 template、skill-writing.md 或 check-skill 的準則改了，或某個 skill 在儀表板的 Checked 日期之後被改過。
- ✅ 一次查幾個、先查哪些：common 的 22 個 skill 一次全跑太久，要定分批的大小與先後，例如還沒有列的、Checked 最舊的、Needs check 打勾的。
- ✅ 只檢查、不修改：check-skill 的 Step 6 會改 skill；chore 要不要只列出結果，修改另開 task。
- ✅ 找 stale skill 的 script：比對每個 skill 資料夾在 git 裡最後一次修改的日期與儀表板的 Checked，列出該查的。
- ✅ 執行紀錄：儀表板已在 git 裡（[[Task 165.2]]），recheck-skills 的執行紀錄還要寫什麼，例如這次查了哪些 skill、各自的 Verdict，或只寫儀表板的 commit。
- ✅ 閒置時自動跑：用排程工作定時醒來，使用者閒置、額度也夠時，才跑 recheck-skills 的一小批；排程多久醒一次、一批查幾個。

### 使用者的回答

- 範圍：common 的 skill；不含其他 skill group（[[Task 62.5]]）。
- Skills Dashboard：2026-10-20 定在 SkillsLlmWiki 的 `dashboard/skills.md`，由 `wikiDir` 給（[[Task 62.6]]）；[[Task 165.2]] 把它搬到 workspace 的 [dashboard/skills.md](../dashboard/skills.md)。
- 時機：原本是等 [[Task 24]] 做完再做，後來等 [[Task 165.2]]；兩個都已完成。
- commit：本 task 的修改前綴 `task 54`；chore 每次執行的前綴是 `chore recheck-skills`（2026-12-13 定名，原本是 `chore 3`）。
- 閒置時自動跑：
  - 閒置：所有 session 都沒在跑，且最後活動超過 30 分鐘。
  - 額度：5 小時用量 < 50%，且每週用量 < 70%；不符合就直接結束。
  - 結果：只更新儀表板與執行紀錄，不 commit，等使用者回來審過再 commit。
- 2026-12-13，開始做之前的回答：
  - 何時要做：有 stale skill 時，由 script 列出：儀表板沒有列、Needs check 打勾，或 skill 與共用檔在檢查之後改過。
  - 批次：一批 3 個，優先序是沒有列的、Needs check 打勾的、Checked 最舊的；同一級依名稱。
  - 只檢查、不修改：chore 跑到 check-skill 的 Step 5（更新儀表板）就停；要改的 finding 由使用者看報告後決定。
  - script：寫新的 `stale_skills.py`。
    - 每次發佈之後，work branch 從快照重新開始，git 的日期都變成快照那天，所以不比 git 日期：查完一個 skill 就記下它的資料夾與共用檔的內容指紋，存進 git 的 `dashboard/skill-fingerprints.json`；指紋不同就是 stale，還沒有指紋的排在 Needs check 之後。
  - 執行紀錄：這次查了哪些 skill、各自的 run 編號與 Verdict、還剩幾個 stale；儀表板、指紋與紀錄一起 commit。
  - 閒置時自動跑：chore 寫進閒置與額度的條件與不 commit 的規則；建立排程另開 task，等手動跑過幾次再做。
  - 第一次執行：照優先序跑一批 3 個。
  - commit：每個 step 一個；script 與 chore 是 SkillsGestalt 自己的，寫 No Forge change；結案併在最後一個 step。

## 4. 要做的

- ✅ Step 1 - 寫 [stale_skills.py](../skill-groups/common/scripts/stale_skills.py)：`list` 照優先序列出 stale skill 與這一批，`record` 記下內容指紋；[test_stale_skills.py](../skill-groups/common/scripts/test_stale_skills.py) 的 9 個 case 都 PASS。
- ✅ Step 2 - 照 [chore-rules.md](../skill-groups/common/rules/chore-rules.md) 與「使用者的回答」建立 [[recheck-skills]] 與摘要表的一列。
- ✅ Step 3 - 跑 recheck-skills 的第一次：照優先序一批 3 個，記下指紋與執行紀錄。
- ✅ Step 4 - 開一個 task：建立排程工作，在閒置、額度夠時自動跑 recheck-skills；結案：開了 [[Task 254]]。

## 5. 驗證

- `check_chores.py` 與 `check_tasks.py` 都 PASS。
- recheck-skills 第一次執行之後，儀表板上有它查過的每個 skill 的一列。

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

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：尚未開始——等 [[Task 165.2]] 把 Skills Dashboard 搬進 workspace 之後再做。

### 2026-12-13

#### 當天摘要

- 更新
  - [[Task 165.2]] 已完成，Skills Dashboard 搬到 [dashboard/skills.md](../dashboard/skills.md)：Status、背景、白話說明、問題與使用者的回答照現況改寫。
  - chore 定名為 recheck-skills：標題、Goal、要做的、驗證與 commit 前綴跟著改；摘要表與 13 個 task 的 Related 也改了標題。
  - 收集的資料加上表 1；11-27 誤貼的 [[Task 165.2]] Status 那一行刪掉，那一天整理成當天摘要與當天成果。
- 開始做
  - 問了 10 題，記在「使用者的回答」；「要做的」改成 4 個 step，先寫 script，chore 才能引用它。
  - git 日期不能判斷 stale，因為發佈之後每個 skill 的最後修改日期都是快照那天；使用者選了內容指紋。
- Step 1 與 Step 2
  - 寫好 `stale_skills.py` 與 `test_stale_skills.py`，9 個 case 都 PASS；建立 [[recheck-skills]] 與摘要表的一列。
- Step 3：第一次執行
  - 每個 skill 由一個 subagent 跑 check-skill 到 Step 5，一次一個，因為三次都寫儀表板。
  - 使用者說 imp-dodo-ctl 要封存，不查；它的 run 261213.92 停下，改補 reformat-md。
  - build-bundle（run 261213.91）❌ 4 · 7，asd-ste（run 261213.93）❌ 7 · 11，reformat-md（run 261213.94）❌ 3 · 10；指紋都記下，還剩 20 個 stale skill。
- Step 4
  - 開 [[Task 254]]：建立排程工作，在使用者閒置、額度夠時自動跑 recheck-skills。
- 結案後的修改：執行後建立 task
  - 使用者要 [[recheck-skills]] 每次執行後建立一個 task：這一批有 Verdict 不是 ✅ 0 · 0 的 skill 時才建，每個 finding 一列，「要問使用者的問題」是每個 finding 要不要修、怎麼修。
  - chore 的「怎麼做」加 step 7 建 task，commit 改成 step 8；閒置時自動跑也建 task，標明「未 commit」；兩個排程工作 `recheck-skills-idle` 與 `recheck-skills-now` 的指示跟著改。
  - 第一次執行補建 task：[[Task 223]] 的暫用掃描誤用了同一個 run 編號 261213.91，事後刪掉了資料夾，build-bundle 那次的報告不見了。
  - 開了 [[Task 236]]：asd-ste 與 reformat-md 的 finding 列成表；`dashboard/` 有 `recheck-skills-now` 未 commit 的結果，build-bundle 等那些結果 commit 之後再重跑。
- 結案後的修改：task 的總覽表
  - 使用者要 step 7 建的 task 在「1. 背景」最前面有一張總覽表：skill、run、Verdict 與 review page，照這一批查的順序。
  - review page 寫網址與檔案路徑；報告已不在的 skill 照列，寫「已不在」與原因；`recheck-skills-idle` 的指示不改，它照 chore 做。
  - [[Task 236]] 的總覽請建它的 session 加。

#### 當天成果

- 狀態：完成——建立了 [[recheck-skills]] 與 `stale_skills.py`，第一次查了 build-bundle、asd-ste 與 reformat-md；排程另開 [[Task 254]]。
- commit：`51e93b99`（更新）、`a8b5aa4c`（Step 1）、`ab079ac5`（Step 2）、`425d5bd3`（Step 3）。
- 結案後，recheck-skills 加了「執行後建立 task」的一步。
- 結案後，recheck-skills 建的 task 在背景最前面加一張總覽表。
