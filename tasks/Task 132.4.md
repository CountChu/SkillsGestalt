# Task 132.4 - gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app}

**Status**：
- 完成——拿掉 DFD 說法，三個 skill 的 reverse 先呼叫 `/c4 {app}`、對名稱、再嵌圖；imp-app 的 update 兩項移到 [[Task 136]]，完整的比對交給 [[Task 132.5]]。

**Goal**：
- 拿掉兩個 template 與三個 skill 留下的 DFD 說法，twin 跟著改。
- gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 `reverse` 先呼叫 `/c4 {app}`，再和使用者對 System Context 的名稱，再把匯出的圖嵌進 RSDC。
- imp-app 的 `update` 重跑 c4、重新嵌圖並比對（移到 [[Task 136]]）。
- 三個 skill 的 SKILL.md、README 與 twin 一起改，CHANGES.md 加 entry；在 InvFinSight 與 compile-skill 的複本上，check-rsdc 以 `--c4` 比對都是 PASS。

**Raised**：
- 2026-11-16，[[Task 132]] 決定採用「目前的方案」。

**Depends on**：
- [[Task 132.1]]
- [[Task 132.3]]
- [[Task 132.6]]
- [[Task 132.7]]

**Related**：

- —

## 1. 背景

- [gen-rsdc-app](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 與 [gen-rsdc-skill](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 從程式碼寫 RSDC；gen-rsdc-app 已經在同一個 run 裡呼叫 chinese skill。
- [imp-app](../skill-groups/common/skills/imp-app/SKILL.md) 的命令是 `vibe`、`reverse`、`update`，只能往前；`reverse` 從程式碼寫 RSDC，`update` 先改文件再改程式。

其他關係：

- 用到 [[Task 132.2]] 的比對；它還沒做完時，最後一步先跳過並說明。

## 2. 結論

- 第一段完成，見「收集的資料」的「拿掉 DFD 說法」一節：兩個 template 與三個 skill 的 8 處 DFD 說法改掉，twin 跟著改。
- 第 3 章的節號：三個 skill 沒有寫第 3 章的節號，兩個 template 已是新編號，沒有要改的。
- gen-rsdc-app 的 reverse 完成，見「收集的資料」的「gen-rsdc-app 呼叫 c4」一節：Step 1 執行 c4、Step 2 和使用者對名稱、Step 3 嵌入 view 並以 `--c4` 檢查；在 InvFinSight 的複本上驗證，C4 的檢查都是 PASS。
- imp-app 的 reverse 交給 gen-rsdc-app；它「不留下伺服器」的承諾改成「不留下 app 的伺服器」，`reverse` 結尾顯示 Structurizr local 的 URL 與 PID，見「收集的資料」的「imp-app 留下 Structurizr local」一節。
- gen-rsdc-skill 的 reverse 完成，見「收集的資料」的「gen-rsdc-skill 呼叫 c4」一節：Step 5 執行 c4、Step 6 對名稱並把 software system 改名成 system name、Step 7 嵌入 view，skill 的 RSDC template 的 3.3 寫出檔案；在 compile-skill 的複本上驗證，C4 的檢查都是 PASS。
- 使用者的決定見「收集的資料」的各個「決定」一節。
- imp-app 的 update 兩項移到 [[Task 136]] 的「要做的」，寫成不綁順序的項目；reverse 的完整比對（差異是 0）要等舊格式的 RSDC 改成新格式，交給 [[Task 132.5]]，見「收集的資料」的「拆出 update」一節。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 動手前問了兩輪 8 個問題，使用者都照建議選：
  - 先做機械性的兩項（DFD 說法、節號）一個 commit，再做 reverse 一個 commit。
  - imp-app 的 update 先不動，等 [[Task 136]] 決定先改 RSDC 還是先改 code。
  - 對名稱是獨立的一個 step，在呼叫 `/c4` 之後；三個 skill 依名稱執行 c4 skill。
  - 在 InvFinSight 的複本上跑一次改過的 gen-rsdc-app 驗證 reverse，InvestForge 不動。
  - 先讀三個 skill，imp-app 的 reverse 若交給 gen-rsdc-app 就只改一處。
  - twin 由 chinese skill 改，照各 README 跑檢查，不跑 `/check-skill`；每次改前與 commit 前看 HEAD。

#### 拿掉 DFD 說法

- [[Task 70]] 改過共用句後，任務記的行號已經移動，照文字找到 8 處：兩個 template 的群組說明各 1 處、gen-rsdc-skill 4 處（兩條 RSDC standard、群組名稱、「second copy of the RSDC's diagram」）、gen-rsdc-app 與 imp-app 的 RSDC standard 各 1 處。
- 群組說明改成讀寫表的「同一列」，「RSDC's diagram」改成「RSDC's Dataflow」，RSDC standard 拿掉「with its diagram notation in DFD.md」；skill 自己的 Dataflow 引用 DFD.md，不改。
- 這 5 個英文檔本來就不是 STE 檔，改動只改變字出現的次數，沒有新的 FAIL；chinese run 261118.1 到 261118.5 改 5 個 twin，parity 都是 0 failure，WARN 和 HEAD 一樣，verify 都通過。
  App 重開時 scratchpad 被清掉，記錄 run 的 helper 不見，這 5 份 run record 是事後補寫的，時間不是當時的。
- 兩個 template 的 `--standard` 仍是 PASS；check-rsdc 的 README 與 README-tw 重記兩個 template；10 個檔的 md-style 都不變；CHANGES.md 加一則。

#### 決定 reverse 的做法

- 動手前問了 4 個問題：
  - c4 的 Step 6 照常打開 Structurizr local，gen-rsdc-app 的「不留下任何正在跑的東西」改掉（使用者沒有選建議的「不開圖」）。
  - RSDC Checker 一律加上 `--c4 "{app dir}/docs/c4/workspace.dsl"`。
  - Dataflow、Steps at a Glance 與說明 script 的那句在 SKILL.md 裡一起重畫；改成 README 留給 [[Task 24]]。
  - 對名稱時，先把 view `SystemContext` 的人與外部 system，連同已有 RSDC 的名稱列給使用者確認；要改的名稱改在 `workspace.dsl`，再重新 export。

#### gen-rsdc-app 呼叫 c4

- gen-rsdc-app 的 SKILL.md：
  - 新的 Step 1「Have c4 Draw the C4 Model」以 `/c4 {app dir}` 執行 c4 skill，c4 問 app 在哪裡跑的問題交給 caller。
  - 新的 Step 2「Match the Context Names」列表請使用者確認名稱，改名時只改 `workspace.dsl` 的名稱，再 validate、export。
  - 原來的 Step 1、2 改成 Step 3、4；Step 3 照定下的名稱寫 Terminology 與 Artifact Types，原樣嵌入 view，Core Component Responsibilities 與 Execution Flow 寫出 model 的檔與 view，checker 加 `--c4`；handoff file 多了 C4 model、名稱與 Structurizr local 的 PID。
  - DEDICATED TERMINOLOGY 加 c4 skill、C4 Dir、C4 model、view files 與 context names；component 改成 C4 model 的 component；CONFIGURATION 加 c4 skill 與 structurizr；MUST FOLLOW 的承諾改成只留下 Structurizr local，並加上「每個 view 照它的 view file 原樣嵌入」。
  - Step 0 的 `[[DFD]]` 與 DFD.md 改成 `[[data-types]]` 與 data-types.md，這是第一段漏掉的；description 原本就有 1040 字，超過 check-skill 準則 1.1 的 1024 字，改寫成 1000 字。
  - Dataflow 重畫：多了 C4 model、view files、兩個回答與 `step_3.yaml`、`step_4.yaml`；legend 寫明 C4 model 有兩個寫入者，Step 2 只改名稱。
- twin 由 chinese run 261118.6 改（INCREMENTAL，heading by heading），parity 是 0 failure，WARN 和 HEAD 一樣只有「the app」，verify 通過；兩個檔的 md-style 不變。
- 驗證：在 scratchpad 的 InvFinSight 複本（不含 data/）跑 gen-rsdc-app run 261118.1：
  - c4 run 261118.1：原始碼在 c4 run 261117.7 之後沒有改，所以 model 用那次的 model file；舊的 `workspace.dsl` 沒有 source，deployment 不保留，使用者答「one computer」；validate OK，14 個 finding 都是 modeling rules 說的 expected，17 個 view 都 export 了，Structurizr local 在 port 8080。
  - Step 2：8 個名稱中有 4 個和舊 RSDC 不同，使用者選用 RSDC 的名稱（Reader、Filing page、TWSE daily closes、Hub）；改名後 validate OK，重新 export 17 個 view，SystemContext 顯示新名稱。
  - Step 3：舊格式的 RSDC 複本只加上這次改的部分（System Context、Containers、Components、Core Component Responsibilities 的檔與 view、Execution Flow 表），並重新編號；checker 加 `--c4` 時，System Context 的嵌圖與名稱、Containers、Components、component 的檔（兩個方向）、component 的 view 與 dynamic view 都是 PASS；FAIL 都來自舊格式的 Dataflow 與標準連結（[[Task 132.5]]），以及測試 bullet 沒寫 stage。
  - Step 4 沒有跑：要整份翻譯 1300 行的測試 RSDC，而這次的改動沒有改 Step 4 怎麼執行 chinese skill；run record 停在 step_3。
  - InvestForge 裡今天沒有任何檔被改動或新增。
- imp-app 沒有改：它的 reverse 以 gen-rsdc-app 寫 RSDC，並把 gen-rsdc-app 的問題轉給使用者；但它的 MUST FOLLOW 寫「`vibe`, `reverse` and `update` do not leave a server running」，reverse 的結尾寫「it left nothing running」，現在 gen-rsdc-app 會留下 Structurizr local，兩處要等使用者決定怎麼改。

#### imp-app 留下 Structurizr local

- 使用者選擇改 imp-app 的說法（不是在 `reverse` 結尾停掉它，也不是讓 c4 不開圖），動手前問了兩輪 6 個問題：
  - MUST FOLLOW 改成「do not leave a server of the app running」，Workflow 開頭的總結句改成「leave no app server running」（使用者沒有選建議的「只為 reverse 加例外」）。
  - `reverse` 結尾從 handoff file 顯示 Structurizr local 的 URL、PID 與 `kill <pid>`，也存進 `step_2.yaml` 與 MD report。
  - gen-rsdc-app 與 component 的定義改成新流程；`reverse` 寫明 gen-rsdc-app 的三個問題都轉給使用者。
  - twin 由 chinese 改，跑 parity 與 md-style，一個 commit。
- 第 282 行的 server origin 也寫著「having left nothing running」，照同樣的選擇改成「having left no app server running」。
- twin 由 chinese run 261118.10 改（INCREMENTAL），parity 是 0 failure，5 個 WARN 和 HEAD 一樣，verify 通過；兩個檔的 md-style 不變；description 沒有提到伺服器，不改。

#### gen-rsdc-skill 呼叫 c4

- 動手前問了兩輪 7 個問題，使用者都照建議選：
  - c4 與對名稱的兩個 step 放在 Delimit the System 之後、Write the RSDC 之前，成為 Step 5 與 Step 6，原來的 Step 5–10 改成 7–12。
  - 對名稱時拿 delimitation 的名稱與已有 RSDC 的 2.1、2.2 來比。
  - skill 的 RSDC template 的 3.3，程式的 bullet「—」前沒有檔案，`--c4` 會 FAIL「names no file」：改 template，程式與共用模組的 bullet 都寫出檔案。
  - c4 畫了 delimitation 留給 skill 的程式時，Step 6 把它們從 model 移除，並說明 c4 下次會再畫出來。
  - MUST FOLLOW 加上 C4 Dir 與 Structurizr local；Step 10 讓 target skill 的 CONFIGURATION 與 Directory Structure 列出 `references/c4/`。
  - 順帶修掉 Step 0 的 DFD.md 與 Step 2 的 `[[DFD]]`；在 scratchpad 複製 compile-skill 驗證；一個 commit。
- 驗證時又問了 1 個問題：c4 以 skill 的目錄（`compile-skill`）為 software system 命名，嵌進 RSDC 的三張圖都寫出 skill 的名字，checker FAIL「the RSDC never names the skill」；使用者選讓 Step 6 把 software system 改名成 Step 4 的 system name，不問使用者。
- 改動：
  - template 的 3.3 改成「**{COMPONENT_1}**, the file `{FILE_1}` — …」，共用模組也加上 `{SHARED_MODULE_FILE}`，並加一行說明檔案是 C4 model 的 `source`；twin 由 chinese run 261118.16 改；`--standard` PASS；check-rsdc 的 README 與 README-tw 重記 template。
  - gen-rsdc-skill：Step 5–10 以 script 改號成 7–12（Step 標題、step file、Dataflow 的節點與 Prompt 2）；新的 Step 5 與 Step 6；Step 7 嵌入 view、寫出 3.3 的檔與 view 與 3.4 的 dynamic view；Step 9 加 `--c4`；Step 10 列出 C4 model；Step 12 多兩節；term、CONFIGURATION、MUST FOLLOW、Dataflow（從舊圖保留每條箭頭的顏色，再加新的節點與箭頭）、Steps at a Glance 與說明 script 的那句跟著改。
  - description 原本 1044 字，超過 1024，改寫成 997 字，拿掉了 trigger 例句「build the design document of」。
  - twin 由 chinese run 261118.19 改（INCREMENTAL），parity 是 0 failure、0 個 WARN（和 HEAD 一樣），verify 通過；兩對檔的 md-style 都不變。
- 驗證：在 scratchpad 複製 compile-skill：
  - c4 run 261118.2：照 modeling rules 從 scan_source.py 與 check_compiled.py 寫出 model（1 個人、3 個外部 system、1 個 container 與 2 個 component、2 個 dynamic view），使用者選 no Deployment view；validate OK，2 個 finding 都是 expected，5 個 view 都 export 了。
  - Step 6：User 改成 Caller、Workspace config 改成 Workspace configuration（使用者選 RSDC 的名稱），software system 改名成 SkillCompiler；沒有要移除的 component，所以移除這一段沒有測到。
  - Step 7：舊格式的 SkillCompiler-RSDC 複本只加上這次改的部分並重新編號；checker 加 `--skill-name compile-skill --c4` 時，System Context 的嵌圖與名稱、Containers、Components、component 的檔（兩個方向）、view 與 dynamic view，以及「the RSDC never names the skill」都是 PASS；FAIL 都來自舊格式的 Dataflow 與標準連結（[[Task 132.5]]）。
  - 其餘 step 沒有改做法，沒有跑；兩個 Structurizr local 都已停止。

#### 拆出 update

- 使用者問 132.4 要不要等 [[Task 136]]：只有 update 的兩項要等，因為 136 在決定 update 先改文件還是先改 code；使用者決定拆開。
- 動手前問了兩輪 6 個問題：
  - update 的兩項直接併進 [[Task 136]] 的「要做的」（使用者沒有選建議的「新的 Task 132.11」），寫成不綁順序的項目，136 的 Depends on 加 [[Task 132.4]]。
  - 132.4 的驗證改成這次在 InvFinSight 與 compile-skill 複本上的驗證；改完格式後 check-rsdc 比對差異是 0，交給 [[Task 132.5]]。
  - 132.4 標成完成；一個 commit 改 132.4、136、132、132.5 與摘要表。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 三個 skill 加一個和使用者一起對名稱的 step（imp-app 經由 gen-rsdc-app）：呼叫 `/c4 {app}` 之後、寫 2.1 到 2.3 之前，把 C4 model 的 System Context 裡每個人與外部 system 的名稱，對到 Terminology 與 Artifact Types 的名稱。
  名稱不同時，由使用者選一個，再改 C4 model，或改 Terminology、Artifact Types，讓兩邊一致，如 RSDC-Standard 的 System Context 所說（[[Task 132.6]]）。
  改的是 C4 model 時，c4（[[Task 132.3]]）下一次更新 model 要保留這個名稱。
- ✅ Step 2 - gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 `reverse`：先呼叫 `/c4 {app}`，再寫 RSDC，把 export 的 System Context、Containers 與每個有 component 的 container 的 Component 圖嵌進 RSDC，3.3 的每個 component 寫出它的 view，最後跑 check-rsdc 比對。
- ✅ Step 3 - imp-app 的 `update`：先改 RSDC，再改程式，再重跑 `/c4 {app}` 並重新嵌圖，最後跑 check-rsdc 比對，差異應該是 0（移到 [[Task 136]]）。
- ✅ Step 4 - imp-app 的 `update` 加一個可選的 step：大的架構調整先在這次 run 的 Working Dir 畫 dsl 草稿，不覆蓋 `docs/c4/workspace.dsl`，也不進比對（移到 [[Task 136]]）。
- ✅ Step 5 - 三個 skill 裡第 3 章的節，照 [[Task 132.1]] 的新編號改；第 2 章的節號由 [[Task 132.6]] 改。
- ✅ Step 6 - 拿掉 [[Task 132.1]] 留下的 DFD 說法，twin 跟著改；箭頭後面是建議的新說法，做的時候可以再調整：
  - [RSDC-App-tmp.md](../skill-groups/common/skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 第 81 行與 [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 第 84 行：「Name a group only when the Dataflow draws several inputs as one node」→「Name a group only when the read/write table shows several inputs as one row」。
  - [gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 第 497 行：「Inputs the Dataflow draws as one node get a group name」→「Inputs the read/write table shows as one row get a group name」。
  - gen-rsdc-skill 的 SKILL.md 第 636 行：「it would be a second copy of the RSDC's diagram」→「it would be a second copy of the RSDC's Dataflow」。
  - [gen-rsdc-app 的 SKILL.md](../skill-groups/common/skills/gen-rsdc-app/SKILL.md) 第 84 行、gen-rsdc-skill 的 SKILL.md 第 63 與 88 行、[imp-app 的 SKILL.md](../skill-groups/common/skills/imp-app/SKILL.md) 第 143 行：拿掉「, with its diagram notation in DFD.md」，因為 RSDC 標準不再用 DFD.md（[[Task 132.7]]）。
  - skill 自己的 Dataflow 圖引用 DFD.md 是對的，不改；template 的 `[[DFD]]` 依賴與 Type 欄已由 [[Task 132.7]] 拿掉。
- ✅ Step 7 - 三個 skill 的 SKILL.md、README 與 twin 一起改；CHANGES.md 加 entry。

## 5. 驗證

- 在 InvFinSight 與 compile-skill 的複本上照改過的 reverse 嵌圖，check-rsdc 以 `--c4` 比對 C4 model 的每一項都是 PASS。
  結果：通過，見「收集的資料」的「gen-rsdc-app 呼叫 c4」與「gen-rsdc-skill 呼叫 c4」兩節；改成新格式後比對差異是 0，由 [[Task 132.5]] 驗證。
- `update` 的驗證移到 [[Task 136]]。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-16

#### 當天摘要

- 提出
  - 建立 sub task，內容來自 [[Task 132]] 的「目前的方案」。
- 跟上 Task 132.1
  - 第 3 章加 Components 並重新編號：reverse 也嵌 Component 圖，三個 skill 照新編號改。
  - [[Task 132.1]] 完成：template 的圖都照 `structurizr export -w c4/workspace.dsl -f mermaid` 嵌入，`c4/` 在 RSDC 旁邊；舊格式的 RSDC 交給 [[Task 132.5]]。
- 跟上 Task 132.6
  - [[Task 132]] 決定 System Context 自成 2.3：改成也等 [[Task 132.6]]，照新的第 2 章嵌圖；第 2 章的節號由 132.6 改。
  - [[Task 132.6]] 完成：template 的 System Context 是 2.3，Dataflow 是 2.4；使用者決定圖的名稱和 Terminology、Artifact Types 一致，對名稱的 step 放在這裡。
- 照 tw-keep-english.md 改詞
  - 照 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，「模板」改成 template、「步驟」改成 step（[[Task 132]]）。
- 加上拿掉 DFD 說法
  - 加上一項：拿掉 [[Task 132.1]] 留下的 7 處 DFD 說法，在兩個 template 與三個 skill，連同 twin；其中兩處是 [[Task 132.6]] 找到的，另外 5 處是之後再找到的。
- 跟上 Task 132.7
  - [[Task 132.7]]：RSDC 標準不再用 DFD.md，「with its diagram notation in DFD.md」的建議改成直接拿掉；template 少了 `[[DFD]]` 一行，第 82、85 行變成第 81、84 行；這個 task 也等 132.7。

#### 當天成果

- 狀態：尚未開始——reverse 先呼叫 `/c4 {app}` 再嵌圖；update 改成先改 RSDC、再改程式、再重跑 `/c4 {app}`、最後用 check-rsdc 比對。

### 2026-11-17

#### 當天摘要

- 跟上 Task 132.3
  - [[Task 132.3]]：c4 改成 `/c4 <app 的目錄>`，輸出 app 的 `docs/c4/workspace.dsl`（skill 是 `references/c4/`）與 `views/structurizr-<key>.mmd`；和使用者對好的名稱，c4 更新時依 id 保留，第一項要做的「c4 下一次更新 model 要保留這個名稱」由它做到。

#### 當天成果

- 狀態：尚未開始——reverse 先呼叫 `/c4 {app}` 再嵌圖；update 改成先改 RSDC、再改程式、再重跑 `/c4 {app}`、最後用 check-rsdc 比對。

### 2026-11-18

#### 當天摘要

- 拿掉 DFD 說法
  - 開始：拿掉 8 處 DFD 說法，twin 跟著改，CHANGES.md 加一則；update 的兩項等 [[Task 136]]；狀態改成進行中。
- gen-rsdc-app 的 reverse
  - gen-rsdc-app 的 reverse 完成：先執行 c4、和使用者對名稱、嵌入 view 並以 `--c4` 檢查；在 InvFinSight 的複本上驗證；CHANGES.md 加一則；imp-app 的「不留下伺服器」等使用者決定。
- imp-app 不留下伺服器
  - imp-app 的承諾改成「不留下 app 的伺服器」，`reverse` 結尾顯示 Structurizr local；CHANGES.md 加一則。
- gen-rsdc-skill 的 reverse
  - gen-rsdc-skill 的 reverse 完成：Step 5 執行 c4、Step 6 對名稱並把 software system 改名成 system name，skill 的 RSDC template 的 3.3 寫出檔案；在 compile-skill 的複本上驗證；CHANGES.md 加一則。
- 結案
  - 完成：update 的兩項移到 [[Task 136]]，完整的比對交給 [[Task 132.5]]；狀態改成完成。

#### 當天成果

- 狀態：完成——拿掉 DFD 說法，三個 skill 的 reverse 先呼叫 `/c4 {app}`、對名稱、再嵌圖；imp-app 的 update 兩項移到 [[Task 136]]，完整的比對交給 [[Task 132.5]]。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；3 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——拿掉 DFD 說法，三個 skill 的 reverse 先呼叫 `/c4 {app}`、對名稱、再嵌圖；imp-app 的 update 兩項移到 [[Task 136]]，完整的比對交給 [[Task 132.5]]。
