# Task 153 - imp-app 的 MUST FOLLOW 與 step 不一致的兩處

**Status**：
- 完成——四處都照使用者的決定改好；check-skill run 261119.22 找到的 3 項照建議套用，run 261120.6 重新檢查六個 check 都通過；判準由 [[Task 156]] 補

**Goal**：
- imp-app 的 MUST FOLLOW 與它的 step 說的一致：
  - Step 1 與 Step 2 啟動 app 之後，說出要停掉它，或 MUST FOLLOW 說出例外。
  - MUST FOLLOW 說哪些 command 寫入 lifecycle record，和各 step 實際寫的一致。
- 兩個 unknown 都有答案，需要時寫進 SKILL.md。

**Raised**：
- 2026-11-19，[[Task 136.1]] 完成時，check-skill 一再記成 checker defect、沒有寫成 entry 的兩件事還沒處理；使用者決定另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 136.1]] - imp-app 加 doc 指令，update 改成只改程式 | 這兩件事是它 Step 9 的 check-skill 找到、記在它「不算知識」的 |
| [[Task 156]] - check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | 本 task 的 Step 7 開出；adopted app dir 那一處由它修 |

## 1. 背景

- [imp-app](../skill-groups/common/skills/imp-app/SKILL.md) 的 MUST FOLLOW 說 `vibe`、`reverse`、`update` 與 `doc` 不留下 app 的伺服器在跑，但 Step 1 的 Prove 與 Step 2 的頁面掃描都啟動 app，之後沒有一行說要停掉它；只有 Step 3 說停掉它的伺服器。
- MUST FOLLOW 說「Every command appends to the lifecycle record」，但 test 與 start 的 step（Step 4、5）都不寫它；vibe、reverse、update、deploy 與 doc 才寫。
- check-skill 沒有判準比對 MUST FOLLOW 與 step 的動作，所以從 run 261119.1 到 261119.21 都只記成 checker defect。
- 兩個 check-skill 也判斷不了的 unknown：
  - Prompts.md 的每一筆有沒有帶改動的落點（Step 3 的 `landing`），Step 7 從 Prompts.md 讀 update 輪次時靠它。
  - step_4.yaml 與 step_5.yaml 的 Node 與 Python 版本，是讀回 step_0.yaml，還是重新量。

## 2. 結論

- imp-app 的 [SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 與中文版：
  - Step 1 的 Prove 與 Step 2 的頁面掃描做完後，停掉剛啟動的伺服器。
  - MUST FOLLOW、Workflow 開頭與 glossary 的 history 都說 test 與 start 不寫 lifecycle record；MUST FOLLOW 多一句說明原因。
  - Step 3 寫進 Prompts.md 的 update 一筆，帶 requirement、`landing`、改了的檔案與 test。
  - Step 4 與 Step 5 從 `step_0.yaml` 讀回 Node 與 Python 版本。
- imp-app 的 [README.md](../skill-groups/common/skills/imp-app/README.md) 與中文版：「Files Each Step Uses」的 Step 1 與 Step 2 也寫停掉伺服器，和 Step 3 一樣。
- check-skill run 261119.22：兩處不一致與兩個 unknown 都不再出現；check 4 與 check 6 各有 finding（表 1）。
- 表 1 的 3 項都照建議套用：4.1(a)、6.1 與 6.2(a)。
- check-skill run 261120.6 重新檢查：六個 check 都通過，表 1 的 3 項都不再出現。
- 判準由 [[Task 156]] 補；check-skill 仍記著的 adopted app dir 那一處也由它修。

**表 1：run 261119.22 找到的 finding**

| Entry | 種類 | 判準 | 內容 | 建議 |
| --- | --- | --- | --- | --- |
| 4.1 | issue，decision entry | 4.4 | glossary 的 **lifecycle record** 條目重述 MUST FOLLOW 的追加規則，兩份都沒算到 `adopted` 一筆 | (a) glossary 只說 record 承載什麼 |
| 6.1 | recommendation，direct fix | 6.2 | Step 4、5 讀回版本後，`CK0 --> S4` 與 `CK0 --> S5` 該是藍色 | linkStyle 加 40、47，圖例只留 Step 2 |
| 6.2 | issue，decision entry | 6.5 | Step 7 要用 update 輪次的探測，但 Prompts.md 的一筆沒帶 | (a) Prompts.md 的一筆也帶探測與結果 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ Step 1、2 啟動 app 的每一處，以及 Step 3 停掉伺服器的寫法。
- ✅ 每個 step 寫不寫 lifecycle record，MUST FOLLOW 與 glossary 哪幾行說到它。
- ✅ Step 3、Step 4、Step 5 與 Step 7 對 `landing` 與 Node、Python 版本的寫法。

### 收集的資料

- 伺服器：
  - Step 1 的 Prove（SKILL.md:520）說「Start the app」，Step 2 的頁面掃描（SKILL.md:580）也說「Start the app」，兩處之後都沒說停掉它。
  - Step 3（SKILL.md:630）說「When the probes are done, stop that server」，可以照這個寫法補。
- lifecycle record：
  - 說每個 command 都寫的有三處：MUST FOLLOW（SKILL.md:246）、Workflow 開頭（SKILL.md:376，說 test、start 與 deploy 只寫 lifecycle record 的一筆）與 glossary 的 history（SKILL.md:49）。
  - 實際寫的是 Step 0（adopted 或第一次 update 的 code hashes）、Step 1、2、3、6 與 7；Step 4 與 Step 5 不寫。
  - MUST FOLLOW 另有一句（SKILL.md:229）說 test、start 與 deploy 不改 app dir，只有 deploy 寫它自己的一筆。
  - README 的 Dataflow 沒有 S4、S5 與 LIFE 之間的箭頭，和 step 一致。
- `landing`：Step 3 只在 `step_3.yaml` 的 entry 寫 `landing`（SKILL.md:643），寫進 Prompts.md 的一筆沒說要帶它（SKILL.md:635）；Step 7（SKILL.md:839）卻「starting from the landing the update rounds named」，而 update 輪次可以跨 run，只有 Prompts.md 留得住。
- 版本：Step 0 量 Node 與 Python 版本，存進 `step_0.yaml`（SKILL.md:388、489）；Step 4 與 Step 5 只從 `step_0.yaml` 讀回 app dir 與 port（SKILL.md:663、736），卻要在 `step_4.yaml` 與 `step_5.yaml` 記版本（SKILL.md:713、750）。

### 要問使用者的問題

- ✅ Step 1 與 Step 2 是補上「停掉它」，還是 MUST FOLLOW 改說法。
- ✅ lifecycle record：test 與 start 也寫一筆，還是 MUST FOLLOW 改成只說會改動的 command。
- ✅ 兩個 unknown 各要不要寫明。
- ✅ 要不要另開一個 task，替 check-skill 補上比對 MUST FOLLOW 與 step 的判準。
- ✅ 要不要記進 CHANGES.md。
- ✅ 驗證要跑到哪裡。
- ✅ commit 怎麼分。

### 使用者的回答

- Step 1 的 Prove 與 Step 2 的頁面掃描做完後，各補一句停掉剛啟動的伺服器，照 Step 3 的寫法。
- test 與 start 不寫 lifecycle record；MUST FOLLOW、Workflow 開頭與 glossary 的 history 改成除了 test 與 start，Dataflow 不變。
- Step 3 寫明 Prompts.md 的 update 一筆也帶 landing。
- Step 4 與 Step 5 從 `step_0.yaml` 讀回 Node 與 Python 版本。
- 另開一個 task，替 check-skill 補比對 MUST FOLLOW 與 step 的判準，放進表 2.1。
- CHANGES.md 不記：只是說法與 step 對齊，Forge 不必做什麼。
- 驗證跑 parity、`diff_md.py --verify`、md-style、`depends_on.py check`，再跑 `/check-skill imp-app` 6 個 check。
- commit：規劃一個；四處改動與 twin 一個；結案一個。

## 4. 要做的

- ✅ Step 1 - Step 1 的 Prove 與 Step 2 的頁面掃描之後，補上停掉伺服器的一句。
- ✅ Step 2 - MUST FOLLOW、Workflow 開頭與 glossary 的 history 改成 test 與 start 不寫 lifecycle record。
- ✅ Step 3 - Step 3 寫明 Prompts.md 的 update 一筆帶 landing。
- ✅ Step 4 - Step 4 與 Step 5 從 `step_0.yaml` 讀回 Node 與 Python 版本。
- ✅ Step 5 - SKILL-tw.md 照 chinese skill 改；跑 parity、`diff_md.py --verify`、md-style 與 `depends_on.py check`；commit。
- ✅ Step 6 - 跑 `/check-skill imp-app` 6 個 check，確認兩處不一致與兩個 unknown 不再出現。
- ✅ Step 7 - 另開 task，替 check-skill 補比對 MUST FOLLOW 與 step 的判準。

## 5. 驗證

- `/check-skill imp-app` 仍是六個 check 都通過。
  結果：run 261119.22 的 check 4 與 check 6 有表 1 的 finding；套用之後，run 261120.6 六個 check 都通過。
- MUST FOLLOW 說到伺服器與 lifecycle record 的每一句，都有 step 照它做。
  結果：通過；Step 1、2、3 都停掉自己啟動的伺服器，寫 lifecycle record 的是 Step 0、1、2、3、6 與 7，和三處說法一致。
- 兩對文件的 parity 沒有 `[FAIL]`，`diff_md.py --verify` 通過，md-style 沒有差異，`depends_on.py check` 都是 UNCHANGED。
  結果：通過；SKILL pair 的 5 個 WARN 與 HEAD 相同，README pair 沒有 WARN，12 項 UNCHANGED。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 建立 task
  - 從 [[Task 136.1]] 的「不算知識」移過來：兩處不一致與兩個 unknown，寫進「1. 背景」。
- 規劃
  - 收集「要收集的資料」的 3 項。
  - 兩輪提問定下四處的改法、另開判準的 task、CHANGES.md 不記、驗證與 commit 的分法。
  - Status 改成進行中。
- Step 1 到 Step 5
  - SKILL.md 照使用者的四個決定改；README 的「Files Each Step Uses」也補上 Step 1 與 Step 2 停掉伺服器，這是改 SKILL.md 時發現的。
  - 中文版照 chinese run 261119.98（SKILL.md）與 261119.99（README.md）改；檢查都通過。
- Step 6
  - check-skill run 261119.22，六個 check 全做；Step 3 交給一個 subagent，三個 finding 的行我再核對過。
  - 舊的兩項 checker defect 與兩個 unknown 都不再出現；新的 checker defect：Step 0 對 **adopted** app dir 不分 command 都寫 lifecycle record，與「test 與 start 不寫 app dir」衝突。
  - Skills Dashboard 的 imp-app 由 ✅ 0 · 0 變成 ❌ 2 · 1。
- 套用 run 261119.22 的 entry
  - 使用者選照建議套用 4.1(a)、6.1 與 6.2(a)。
  - twin 照 chinese run 261119.102（SKILL.md）與 261119.103（README.md）改；檢查都通過。
  - Skills Dashboard 的 imp-app 標上 needs check。

#### 當天成果

- 狀態：進行中——四處都照使用者的決定改好；check-skill run 261119.22 確認兩處不一致與兩個 unknown 都不再出現，它找到的 3 項也照建議套用；判準的 task 還沒開
- imp-app 的 MUST FOLLOW 與 step 一致：Step 1、2 停掉伺服器，test 與 start 不寫 lifecycle record，Prompts.md 的 update 一筆帶 `landing` 與探測，Step 4、5 從 `step_0.yaml` 讀回版本（`1192eec`）。
- run 261119.22 的表 1 三項照建議套用（`cd5f85d`）。
- commit 都只在本機的 repository。

### 2026-11-20

#### 當天摘要

- 重新檢查
  - check-skill run 261120.6，六個 check 全做；Step 3 交給一個 subagent，套用的三處我再核對過。
  - 六個 check 都通過，表 1 的 3 項都不再出現，`cd5f85d` 沒有帶來新的 finding。
  - Skills Dashboard 的 imp-app 由 ❌ 2 · 1 變成 ✅ 0 · 0，needs check 清掉。
- Step 7 與結案
  - 兩輪提問之後開 [[Task 156]]：比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作，adopted app dir 那一處由它修。
  - 狀態改為完成。

#### 當天成果

- 狀態：完成——四處都照使用者的決定改好；check-skill run 261119.22 找到的 3 項照建議套用，run 261120.6 重新檢查六個 check 都通過；判準由 [[Task 156]] 補
- run 261120.6 確認 imp-app 六個 check 都通過（`029004cb`）。
- [[Task 156]] 已開，放在摘要表的表 2.1。
