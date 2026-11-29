# Task 162 - imp-app 拿掉 MD report，歷史合併進 History.md

**Status**：
- 完成——imp-app 不寫 MD report，每個 app 的歷史寫進 `docs/History.md`；SKILL pair、README pair、session resolver 與 gen-rsdc-app 都已改，CHANGES.md 告訴 Forge；實跑與 `/check-skill` 交給 [[Task 162.1]]。

**Goal**：
- imp-app 不再寫 MD report：
  - SKILL pair 拿掉 MD report 的名詞、每一步的「Save the MD report file」、結尾以 `obsidian_link.py` 顯示的連結，以及只為它讀的 `reportDir`；`llmWikiDir` 留著，referenced notes 要它。
  - Step 3 的 dsl 草稿與 Step 4 的 defect，原本靠 MD report 傳給使用者與下一個指令，改成靠 History.md。
- 每個 app 只有一份歷史 `{appDir}\docs\History.md`：
  - 原本寫進 `Prompts.md` 的 vibe、update、doc，與 test、deploy 的結果，都依時間寫進這一份，每個指令一筆，每一筆寫它自己的指令原文。
  - 一筆列出這個指令的每一條 requirement，各自寫改了的檔、測試與證明，如 [[Task 173]] 第 2 項所決定。
  - glossary 的 **prompt log** 改指 History.md；讀需求的 step只讀 vibe、update、doc 那幾筆。
- gen-rsdc-app 跟著改：reverse 交給它的 prompt log 改成 History.md 的需求那幾筆。
- [CHANGES.md](../skill-groups/common/CHANGES.md) 記一則：Forge 做 [follow-gestalt](../chores/follow-gestalt.md) 時，把每個 app 的 `docs/Prompts.md` 手動改名成 `docs/History.md`，舊內容放在「Before History.md」標題下，不轉換；imp-app 自己不搬。

**Raised**：
- 2026-11-21，[[Task 159]] 第 1 項問 MD report 的 header 要不要換 Prompt；使用者問 imp-app 能不能不寫 MD report，分析之後決定拿掉它，並把 Prompts.md 與 test、deploy 的結果一次合併進 History.md。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 159]] - 釐清 imp-app run 261120.1 記下的 7 個不清楚之處 | 它的第 1 項（MD report header 的 Prompt）因為本 task 拿掉 MD report 而不做。 |
| [[Task 163]] - 把 gen-imp-app 移到 archived | gen-imp-app 也寫 MD report 與 prompt log；它移到 archived，所以本 task 不改它。 |
| [[Task 161]] - 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE | 它的 [[Task 161.4]] 也改 gen-rsdc-app，兩邊改同一個檔時要協調。 |
| [[Task 173]] - 釐清 imp-app run 261126.2 記下的 16 個不清楚之處 | 它交來 MD report 與 Prompts.md 的 4 點；它的第 2 項決定 History.md 一筆的形狀；它的第 1、4、21、22 點也改 imp-app 的 SKILL pair，改同一個檔時錯開。 |
| [[Task 158.16]] - imp-app 的 lifecycle record 與 {K} 編號由 script 寫 | 兩個 task 改同一份 imp-app 的 `SKILL.md`；本 task 拿掉 MD report 與 `Prompts.md` 之後，它要縮的規則少一條。 |
| [[Task 165.2]] - 加 reportDir，MD report 與 Skills Dashboard 放進 workspace | 它把 imp-app 的 MD report 由 vault 搬到 `report/`，本 task 再拿掉它。 |
| [[Task 169]] - 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | run record 的 `prompts` 改成清單，解決了 [[Task 173]] 交來的第 1 點的 run record 那一半。 |

## 1. 背景

- 現在 imp-app 一個 app 有三份記錄：
  - MD report：`{reportDir}\imp-app\imp-app-{app}-{yymmdd}.{N}.md`，在 workspace 的 `report/`，進 git；第一個指令建立，之後每個指令 append 一節。
    [[Task 165.2]] 在 2026-11-27 把它由 vault 搬到 `reportDir`。
  - prompt log：`{appDir}\docs\Prompts.md`，只記 vibe、update、doc 的需求、改了的檔與證明。
  - lifecycle record：`{appDir}\.imp-app.json`，記 phase、每個指令的時間與 code hashes，給 gate 讀。
- 不清楚之處與缺口：
  - MD report 的 header 只留第一個指令的 Prompt，run record 的 `prompt` 只留最後一個，中間的指令原文不在 header。
  - test、start、deploy 的結果只在 MD report 與 Working Dir 的 `step_N.yaml`；Working Dir 在 `checkpoints/`，git 忽略它，只在這台電腦上。
  - `report/imp-app/` 有 4 份 MD report，都是驗證 run 寫的：UnitConv 261120.1、UnitConv159 261126.1、UnitConv167 261126.2 與 UnitConv173 261127.1。
  - [[Task 173]] 交來的 4 點，來自 imp-app run 261126.2：
    - 同一個 run 的後續 command 都寫自己的 `prompt`，run record 與 MD report 的標頭各只有一個 Prompt，後一個蓋掉前一個。
    - [report-md-rules.md](../skill-groups/common/rules/report-md-rules.md) 沒有規定 MD report 的標題。
    - Reverse 一節的 Documents 連結：MD report 在 vault，文件在 workspace，沒說連結目標怎麼寫。
    - Prompts.md 沒有格式：entry 的標題、編號與欄位都是 run 自己定的。
  - 這 4 點在 2026-11-29 的狀況：
    - 第 1 點的 run record 已由 [[Task 169]] 解決：run record 的 `prompts` 是一份清單，每個 command 加一筆；只剩 MD report 的標頭，它會隨 MD report 拿掉。
    - 第 3 點的連結：MD report 已在 workspace 的 `report/`，與文件在同一棵目錄樹，它也會隨 MD report 拿掉。
    - 第 2 點與第 4 點還在。
- 檔案與數字：
  - [imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 有 21 處提到 MD report，21 處提到 prompt log 或 `Prompts.md`；SKILL-tw.md 跟著改。
  - [gen-rsdc-app 的 SKILL.md](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 有 1 處提到 `Prompts.md`，是 L161 的例子路徑；reverse 在 imp-app 的 L579 把 prompt log 交給它。
  - L245 與 L258–259：test、start 與 deploy 不改 app dir，test 與 start 不寫 lifecycle record；Step 4 也說不改 app dir 的任何東西（L760）。
  - `docs/` 不是 **code files**（L114），deploy 不把 `docs/` 複製到 target。
  - [[Task 158.16]] 也改 imp-app 的 `SKILL.md`：L261 的「一個 app 一份 MD report」與 L299 的「prompt log 留在 app dir」都在它要縮的範圍。
  - InvestForge 的 InvCov、InvFinSight、InvIndexAnalyzer、InvDataflow 都有 `docs/Prompts.md`；本 task 不改 InvestForge。
- 不在範圍：
  - imp-home 的 MD report（它有 14 處），另外決定。
  - gen-imp-app，由 [[Task 163]] 移到 archived。

## 2. 結論

- 做到的：
  - imp-app 的 SKILL pair 不寫 MD report：拿掉它的名詞、`reportDir`、`report-md-rules.md` 與 7 個 step 的「Save the MD report file」。
  - **prompt log** 改成 `{appDir}\docs\History.md`，除了 start 之外每個 command 一筆；MUST FOLLOW 寫出一筆的標題、內容與最後一行，各 step 照標題的 command 讀，第一筆之前的舊文字當文字讀，skill 不 commit 它。
  - 原本 MD report 各節的內容變成那一筆的內容；test 與 deploy 也寫一筆；「不改 app dir」改成「不改 code file 與 app document」；結尾顯示 History.md。
  - `resolve_session.py` 拿掉 `--report-dir` 與 `mdReport`；README pair 的表、DFD、樹與相依樹跟著改；gen-rsdc-app 的例子路徑改成 History.md。
  - CHANGES.md 寫一筆：Forge 把每個 app 的 `docs/Prompts.md` 改名成 `docs/History.md`，舊內容放在 `## Before History.md` 底下。
- 驗證：
  - imp-app 的 SKILL pair 與 README pair 沒有 MD report，也沒有 `Prompts.md`；`resolve_session.py --dry-run` 不再印 `mdReport`。
  - `run_skill_checks.py imp-app gen-rsdc-app` 與 `lint_skill.py imp-app` 沒有 failure，`lint_skill.py` 的 2 個 WARN 改之前就有。
  - 三對檔的 `check_parity.py` 都是 0 failure；CHANGES.md 的 `check_md_style.py` 給 PASS；`check_tasks.py` 通過。
- 沒做到的：
  - 「5. 驗證」的實跑與 `/check-skill imp-app` 沒有跑，使用者選擇另開 [[Task 162.1]]。
  - InvestForge 與 InvestFeed 的 5 份舊 `Prompts.md` 沒有改名，照 CHANGES.md 交給各 Forge。
  - 背景的「不清楚之處與缺口」第 2 點（report-md-rules.md 沒有規定 MD report 的標題）不再適用 imp-app，留給還寫 MD report 的 skill。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-app 每一處 MD report 與 prompt log 的用途：誰寫、誰讀、讀哪一部分。
- ✅ report-md-rules.md 與 run-data-rules.md 對「沒有 MD report 的 skill」怎麼說，check-skill 的 MUST FOLLOW contract 要怎麼寫。
- ✅ gen-rsdc-app 怎麼用交給它的 prompt log。
- ✅ InvestForge 的 4 份 `Prompts.md` 的格式，改名之後能不能直接當 History.md 讀。
- ✅ imp-app 的 README pair 的 Dataflow、Files Each Step Uses 與 When the Skill Is Changed 要改的地方。

### 收集的資料

**表 1：imp-app 的 `SKILL.md` 裡 MD report 與 prompt log 的用途**

| 記錄 | 誰寫 | 誰讀 | 地方 |
| --- | --- | --- | --- |
| MD report | 每個 step 結尾「Save the MD report file」，7 處；Step 0 可以不建 | 使用者，從結尾以 `obsidian_link.py` 印出的連結；update 的 dsl 草稿只靠它給使用者看 | L177、L261、L263、L273、L301–305、L410、L503、L559、L627、L660、L696、L766、L803、L853、L969 |
| prompt log | vibe、update、doc 在結尾 append 一筆 | vibe 讀全部；reverse 整份交給 gen-rsdc-app；update 讀這個 cycle 的 update；doc 讀這個 cycle 的 update 與它的 `landing` | L111–112、L181、L299、L500、L515、L535、L546、L575–586、L636、L646、L683–684、L871、L957 |

- 沒有 MD report 的 skill 已有兩個：clean-checkpoints 與 reformat-md；clean-checkpoints 結尾只顯示 run record。
  - `report-md-rules.md` 只規定寫 MD report 的 skill；`SKILL-tmp.md` 有 MD report 的段落，但 check-skill 的 criteria 寫的是「會寫 MD report 的 skill」，沒有 MD report 不是 issue。
- gen-rsdc-app 把它收到的叫 requirements record，是 prompt 第 5 行給的檔或 `none`，只讀不寫；改成 History.md 只要改 imp-app 交給它的路徑，gen-rsdc-app 只有 L161 的例子路徑要改。
- 舊的 `Prompts.md` 有 5 份，不是 4 份：InvestForge 的 InvDataflow，與 InvestFeed 的 InvCov、InvDatabase、InvFinSight、InvIndexAnalyzer。
  - 格式都不同：多數是 `## Round N — yyyy-mm-dd, <command>`，InvFinSight 與 InvDataflow 的標題沒有 command，還有 `## Moved` 與 `## Open items carried over` 這種不是一筆的節。
  - 改名之後不能照新格式讀，只能當文字讀。
- imp-app 的 README pair：
  - Files Each Step Uses 的 7 列都有 MD report 或 `Prompts.md`（L41–47）。
  - Dataflow 有 `PLOG` 與 `MD1` 到 `MD7` 八個節點（L91、L116–122），說明在 L225、L229、L238。
  - 每個 step 的樹有 `writes the MD report` 與 `Prompts.md`（L293–388），When the Skill Is Changed 有 `report-md-rules.md`（L423）。

### 要問使用者的問題

- ✅ start 要不要寫進 History.md：它沒有判斷，也沒有改什麼，只有 origin、port 與 PID。
- ✅ History.md 由誰 commit：app dir 在 git 裡時，每次 test 都會多一個沒 commit 的改動。
- ✅ 「test 與 start 不改 app dir」怎麼放寬：例如改成「不改 code file，也不改 app document」，History.md 不算 app document。
- ✅ 每一筆的格式：例如以 `## N <command>` 開頭，寫時間、指令原文、結果、指向 `step_N.yaml` 的路徑；一筆有多條 requirement 時各自列出（[[Task 173]] 第 2 項）；run 261126.2 自己定的 `## {n} {command} - run {Run Number}, {yyyy-mm-dd}` 與 `- **Field**:` 可以參考。
- ✅ 讀需求的 step（vibe、reverse、update、doc）怎麼只讀 vibe、update、doc 那幾筆；doc 怎麼只讀上一次 doc 之後的部分。
- ✅ 5 份舊的 `Prompts.md` 格式都不同，改名成 History.md 之後怎麼辦。
- ✅ update 的 dsl 草稿與結尾的連結，原本靠 MD report，拿掉之後怎麼辦。
- ✅ 怎麼分 Step。

### 使用者的回答

- Step 1 分兩輪問了 8 題：
  - test 與 deploy 寫進 History.md，start 不寫：test 的 defect 要傳給下一個 command，deploy 記下部署到哪裡；start 只有 port 與 PID。
  - 「test、start 與 deploy 不改 app dir」改成「不改 code file 與 app document」：History.md 與 lifecycle record 一樣是記錄，不算 app document。
  - imp-app 不 commit History.md，結尾提醒使用者它改了。
  - 一筆以 `## N <command> - run <Run Number>, <yyyy-mm-dd>` 開頭，下面是指令原文、結果，與每條 requirement 的改了的檔、測試與證明，最後一行指向 `step_N.yaml`。
  - 讀的 step 照標題的 command 選：vibe 讀全部的 vibe、update 與 doc；update 與 doc 讀這個 cycle，也就是上一次 doc 之後的 update；reverse 把整份 History.md 交給 gen-rsdc-app。
  - 5 份舊的 `Prompts.md`：Forge 改名之後，把舊內容放在一個「Before History.md」標題下，不轉換；imp-app 只照新格式寫新的一筆，讀的時候舊的部分當文字讀。
  - update 的那一筆寫出 dsl 草稿的路徑；結尾顯示 server origin、app dir、History.md 與 run record 四個，取代 MD report。
  - 分成 Step 2 到 Step 4，每個 Step 各自 commit。

## 4. 要做的

- ✅ Step 1 - 收集資料、問使用者之後再寫。
  見表 1 與「使用者的回答」。
- ✅ Step 2 - imp-app 的 SKILL pair：拿掉 MD report 的名詞、每一步的「Save the MD report file」、`reportDir` 與 `obsidian_link.py` 的連結；prompt log 改成 History.md，每個 command 的寫與讀照「使用者的回答」；test 與 deploy 也寫一筆，start 不寫；「不改 app dir」改成「不改 code file 與 app document」；結尾顯示 History.md 並提醒使用者 commit。
  檢查：`run_skill_checks.py imp-app` 沒有 failure，`check_parity.py` 與 `diff_md.py --verify` 都是 0 failure，SKILL pair 沒有 MD report 也沒有 `Prompts.md`。
  見日誌。
- ✅ Step 3 - imp-app 的 README pair 的 Files Each Step Uses、Dataflow、每個 step 的樹與 When the Skill Is Changed；gen-rsdc-app 的 L161 例子路徑與它的 twin。
  檢查：同 Step 2，`check_change_tree.py` 沒有沒說明的 WARN。
  見日誌。
- ✅ Step 4 - CHANGES.md 寫一則：Forge 把每個 app 的 `docs/Prompts.md` 改名成 `docs/History.md`，舊內容放在「Before History.md」標題下；照「5. 驗證」驗證並結案。
  見結論。

## 5. 驗證

- imp-app 的 SKILL pair 沒有 MD report，也沒有 `Prompts.md`；check-skill 對 imp-app 沒有新的 issue。
- 在 scratchpad 的一個 app 依序跑 vibe、reverse、update、test、doc，History.md 依時間有每一個指令的一筆，doc 之後 `check_rsdc.py --c4` 沒有 `[FAIL]`。
- 改過的 SKILL pair 與 README pair 走 chinese 的流程，parity 0 failure，`--verify` 與 md-style 通過。
- CHANGES.md 有一則，寫出 Forge 要把 `docs/Prompts.md` 改名成 `docs/History.md`。
- `check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 開 task
  - 從 [[Task 159]] 第 1 項開出；分析了三種做法，使用者選一次合併。
  - 問了 8 個問題：標題、範圍只有 imp-app 與 gen-rsdc-app、舊的 Prompts.md 由 Forge 手動改名、與 [[Task 163]] 互列 Related 不相依、放表 2.4、⬜、先列 5 個要問的問題。

#### 當天成果

- 狀態：尚未開始——範圍與搬家的方式已定，還沒收集資料，也還沒問使用者。
- commit：`437c04b5` 開 task。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 173]] 分派的四點
  - imp-app run 261126.2 記下的 MD report 標頭、標題與 Documents 連結三點，與 Prompts.md 沒有格式一點，寫進背景。
- 依 [[Task 173]] 第 2 項更新
  - vibe 與 update 一個 command 一筆、欄位是 `requirements` 清單；Goal 加「一筆列出每一條 requirement」；Related 加 [[Task 173]]；狀態改成 🔄。
- 與 [[Task 174]] 錯開
  - [[Task 174]] 第 2、8 項先改 imp-app 的 SKILL pair，本 task 從改好的版本開始。

#### 當天成果

- 狀態：進行中——History.md 一個 command 一筆、一筆列出每一條 requirement，已由 [[Task 173]] 決定；收到 [[Task 173]] 交來的 4 點；還沒收集資料，也還沒問使用者。
- commit：`60747fbc`（[[Task 173]]）與 `68fb553e`（[[Task 174]]）帶著本 task 的更新。

### 2026-11-29

#### 當天摘要

- 照現況更新
  - [[Task 173]] 與 [[Task 174]] 已完成；[[Task 165.2]] 把 MD report 搬到 `reportDir`，Goal 跟著改；Related 加 [[Task 158.16]]、[[Task 165.2]] 與 [[Task 169]]。
- Step 1：收集資料與問問題
  - MD report 與 prompt log 的用途寫成表 1；舊的 `Prompts.md` 有 5 份；分兩輪問了 8 題。
- Step 2：imp-app 的 SKILL pair
  - MD report 拿掉，prompt log 改成 History.md，MUST FOLLOW 加一筆的規則；`resolve_session.py` 拿掉 `mdReport`。
  - twin 照 44 個 hunk 逐行翻譯，保留另一個 session 還沒 commit 的兩行。
- Step 3：imp-app 的 README pair 與 gen-rsdc-app
  - DFD 拿掉 MD report 的 7 個節點與 14 條線，表、樹與相依樹跟著改；gen-rsdc-app 的例子路徑改成 History.md。
- Step 4：CHANGES.md 與驗證
  - CHANGES.md 寫一筆；README pair 的 Step 0 樹拿掉 Step 3 漏掉的 `reportDir`。
  - 分一輪問了 2 題：只跑程式的檢查，實跑另開 [[Task 162.1]]；舊的 `Prompts.md` 交給各 Forge。

#### 當天成果

- 狀態：完成——imp-app 不寫 MD report，每個 app 的歷史寫進 `docs/History.md`；SKILL pair、README pair、session resolver 與 gen-rsdc-app 都已改，CHANGES.md 告訴 Forge；實跑與 `/check-skill` 交給 [[Task 162.1]]。
- commit：`7cfb8934`、`9ac4fd81`、`edcbfae8`、`94b9b25a` 與這次的結案；開出 [[Task 162.1]]。
- twin 用 chinese skill 的 run 261129.11、261129.13、261129.14 與 261129.15。
