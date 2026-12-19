# Task 132.5 - 舊格式的 RSDC 改成新格式

**Status**：
- 完成——Home、ReviewPage 與 SkillCompiler 三份 RSDC 都已轉成新格式，imp-home 的 gen 也把 C4 model 複製到 target；MermaidView 移到 [[Task 141]]，InvFinSight-RSDC 交給 InvestForge。

**Goal**：
- 舊格式的 RSDC 轉成新格式，連同 twin，一份一個 commit：Home-RSDC、ReviewPage-RSDC、SkillCompiler-RSDC 與 MermaidView-RSDC。
  - 對程式目錄跑 `/c4`，C4 model 放在 RSDC 旁的 `c4/`，和使用者對 System Context 的名稱。
  - 用 renumber_rsdc.py 改節號，補上 System Context、Containers 與 Components，Dataflow 改成讀寫表。
  - 重記 RSDC-Standard.md、data-types.md 與 template 的指紋。
- 每一份的 check-rsdc 加 `--c4` 通過，比對的差異是 0。
- 決定 imp-home 的 gen 是否把 C4 model 複製到 target。

**Raised**：
- 2026-11-16，[[Task 132.1]] 把 RSDC-Standard.md 換成 261116 版時，使用者決定舊的 RSDC 另開 sub task。

**Depends on**：
- [[Task 132.2]]
- [[Task 132.4]]
- [[Task 132.11]]

**Related**：

- —

## 1. 背景

- RSDC-Standard.md 261116 版的 2.3 不再畫 DFD，改用 C4 System Context 圖與讀寫表；第 3 章多了 Containers 與 Components，並重新編號。
  [[Task 132.6]] 再讓 System Context 自成 2.3，第 2 章從 Dataflow 起往後移一號，新版取代 261116。
- 這些 RSDC 還是舊格式，它們記錄的 RSDC-Standard.md 與 template 指紋現在是 CHANGED：
  - `MermaidView-RSDC.md`
  - [ReviewPage-RSDC.md](../skill-groups/common/skills/asd-ste/references/ReviewPage-RSDC.md)
  - [SkillCompiler-RSDC.md](../skill-groups/archived/skills/compile-skill/references/SkillCompiler-RSDC.md)
  - [Home-RSDC.md](../skill-groups/archived/skills/imp-home/references/Home-RSDC.md)
  - InvestForge 的 `InvFinSight/docs/InvFinSight-RSDC.md`，不在這個 workspace；已移出這個 task，交給 InvestForge。
- 各份 RSDC 的程式與 c4 的 C4 Dir：
  - SkillCompiler-RSDC 用 RSDC-Skill-System-tmp，程式是 compile-skill 的 `scripts/`；c4 對 compile-skill 跑，C4 Dir 是 `references/c4/`，在 RSDC 旁邊。
  - Home-RSDC 用 RSDC-App-tmp，程式在 `imp-home/server/`；imp-home 有 SKILL.md，c4 把它當 skill，畫的是 imp-home 執行的所有程式，C4 Dir 是 `references/c4/`。
  - ReviewPage-RSDC 用 RSDC-App-tmp，程式是 asd-ste 的 `scripts/review_server.js` 與 `make_review.py`；c4 對 asd-ste 跑，也會畫 check_ste.py 等其他程式。
  - MermaidView-RSDC 在 `mods/mermaid-view/`，這個 workspace 裡沒有它的程式；照記憶，source 只在一個 `.workflow` 裡。
- [[Task 132.4]] 學到的事，在「要做的」各步用到：
  - gen-rsdc-app 與 gen-rsdc-skill 從程式碼重新推導、整份取代 RSDC；gen-rsdc-app 的 MUST FOLLOW 說，已經加進程式碼看不出的決定的 RSDC，不該拿它重跑。
  - c4 會問 app 在哪裡跑（deployment），之後要和使用者對 SystemContext 裡人與外部 system 的名稱；改名只改 `workspace.dsl` 的名稱，再 validate、重新 export views。
  - c4 以 skill 的目錄名為 software system 命名，嵌入的圖會寫出 skill 的名字，違反「RSDC 絕不指名 skill」；要把 software system 改名成 system name（gen-rsdc-skill 的 Step 6）。
  - c4 畫的是 skill 執行的所有程式；不屬於 RSDC 所寫系統的 component 要從 model 移除，否則 `--c4` 會 FAIL「every component of workspace.dsl is a component of the Core Component Responsibilities」。
  - check-rsdc 一律加 `--c4` 指到 C4 model；c4 打開的 Structurizr local 會一直跑，做完要停掉。
  - 在 InvFinSight 與 compile-skill 的複本上只補 C4 那幾節並重新編號時，對照 C4 model 的檢查都是 PASS；剩下的 FAIL 都在舊格式的 Dataflow（還有圖、沒有讀寫表）與標準連結（`[[DFD]]` 要換成 `[[data-types]]`）。

其他關係：

- 等 [[Task 132.2]] 的 check-rsdc 與 [[Task 132.4]] 的 reverse。

## 2. 結論

- Home-RSDC 轉成新格式，`check_rsdc.py --c4` 是 PASS，見「收集的資料」的「Home-RSDC」一節。
- ReviewPage-RSDC 轉成新格式，`check_rsdc.py --c4` 是 PASS，見「收集的資料」的「ReviewPage-RSDC」一節。
- imp-home 的 gen 把 seed 的 C4 model 複製到 target 的 `docs/c4/`，見「收集的資料」的「imp-home 的 target model」一節。
- InvFinSight-RSDC 移出這個 task，交給 InvestForge 自己做，見「收集的資料」的「InvFinSight-RSDC 移出」一節。
- SkillCompiler-RSDC 轉成新格式，保留 5 個 stage，Compiler 與 Compiled Script 移到系統外，`check_rsdc.py --c4` 是 PASS，見「收集的資料」的「SkillCompiler-RSDC」一節。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 更新 task 之前，分兩輪問了使用者 6 個問題，使用者都照建議選：
  - 手動轉格式，保留內容：不重跑 gen-rsdc-app 或 gen-rsdc-skill，以免洗掉程式碼看不出的決定。
  - Home 與 ReviewPage 的 c4 對 skill 目錄跑，C4 Dir 是 `references/c4/`，再從 model 移除不屬於 app 的程式。
  - MermaidView 先列為待查，做到它時再決定。
  - 順序是 SkillCompiler、Home、ReviewPage、MermaidView，一份一個 commit，連同 twin、引用它的 skill 的節號與重記指紋。
  - twin 由 chinese skill 以 INCREMENTAL 改，只翻改了的節。
  - [[Task 132.4]] 學到的事記在「背景」，並對應到「要做的」各步。

#### SkillCompiler 移到最後

- 動手做 SkillCompiler-RSDC 時，對照 template 發現它的 3.1 有四個 component：Compiler（AI agent）、Source Scanner、Contract Checker 與 Compiled Script（每個 skill 的 `skill.py`）；c4 只畫得出 Source Scanner 與 Contract Checker 兩支程式，`skill.py` 是外部 system，而 template 說「No section holds a step of an agent」。
- 問了 3 個問題，使用者都照建議選：Compiler 移出第 3 章，當成系統外的 role；Compiled Script 當成外部 system，它的合約留在第 2 章；第 3 章 Execution Flow 的 DFD 圖拿掉，調用順序交給 dynamic view，step 留文字。
- 照這三個決定，2.3 Dataflow 的 5 個 stage 中，Compile 與 Verify 是 agent 做的，Check freshness、Introspect 與 Run a step 是 `skill.py` 做的，系統的兩支程式只做 Validate 與 Check contracts；check_rsdc.py 的「every stage of the Dataflow has a component that performs it」會對 3 個 stage FAIL，stage 要改，連帶 1.4 的目標表、第 2 章的規則與 Verification Obligations，等於重新設計。
- 使用者決定先做 Home，SkillCompiler 移到最後，做到它時再決定重新設計的範圍。
- 更正：template 的 4.4 Platform Traps 是 Optional，SkillCompiler-RSDC 沒有這一節，第 4 章的節號不變，compile-skill README 第 226 行的 §4.1 到 §4.4 不必改。

#### 盤點三份 app RSDC

- 動手做 Home 時發現：Home 的伺服器只有 `server.js`，c4 的規則不為只有一個 module 的 container 畫 component，Home-RSDC 的 3.3 卻有 Hub server，`--c4` 會 FAIL；使用者決定先盤點三份 app RSDC 的所有不一致，再一次決定規則怎麼修。
- 盤點由 subagent 在 scratchpad 做，沒有改任何檔；結論：Home 在現行規則下怎麼改都過不了 `--c4`，ReviewPage 大部分只改 RSDC 就能修，MermaidView 的 source 現在 c4 讀不到。
- 不一致分成 7 類：
  - A：只有一個 module 的 container 沒有 component，dynamic view 的 key 也沒有 component id 可用（Home 全部、ReviewPage 的 Review Server、MermaidView 的 Quick Action）。
  - B：style sheet 不算 component（Home 的 Stylesheet、MermaidView 的 Page Style）：只改 RSDC，移出 Core Component Responsibilities，它們不執行任何 stage。
  - C：路徑的基準不同，例如 model 寫 `scripts/make_review.py`、RSDC 寫 `make_review.py`：只改 RSDC，Home 由 E 解決。
  - D：component 沒有自己的檔（ReviewPage 的 Page Script 內嵌在 make_review.py，MermaidView 的 mod）：只改 RSDC，併入另一個 component 或移出系統。
  - E：c4 把 imp-home 與 asd-ste 當成 skill，畫出所有程式、路徑從 skill 目錄起算、頁面上的 flow 沒有 dynamic view。
  - F：System Context 的名稱要改 `workspace.dsl`，例如 User 改成 Reader、Reviewer。
  - G：Dataflow 的圖換成讀寫表、`[[DFD]]` 換成 `[[data-types]]`、補三節、共用句照 template。
- 其他發現：
  - Home 的 `server/server.js` 與 `scripts/test_hub.js` 約有 26 處註解以「design 2.10」等引用 Home-RSDC 的節號，改號後都變成 stale。
  - Home-RSDC 是 seed：它被複製到每個 target 的 `docs\`，target 的 `server.js` 與 `public\app.css` 照它寫出，所以 Home-RSDC 的路徑以 target 為準。
  - Home 的 Prepare the mounts 在啟動時跑，template 的 Dataflow 開頭句與「swapping the kernel」等固定句對 Home 不成立。
  - ReviewPage 帶 `--skill-name asd-ste` 跑時，第 7、66、453、454 行寫了 skill 名會 FAIL；asd-ste 的 README 第 477 行的 check 命令沒有 `--skill-name` 也沒有 `--c4`。
  - MermaidView 的 Execution Flow 有一張手畫的 Highlight 圖，以及一張會被當成 dynamic view 表讀的表。
- 使用者的決定：
  - A：改 c4 的 modeling rules，只有一個 module 的 container 也把它畫成一個 component（使用者先問能不能不要 container；C4 的 component 一定在 container 裡，container 不能省）。
  - E：改 c4，prompt 可以再給一個 C4 Dir，對 app 的目錄跑、寫到 RSDC 旁邊。
  - A 與 E 的修改，連同 template 補「頁面內的 flow 寫 —」，放進新的 [[Task 132.11]]，132.5 等它。
  - MermaidView 移出 132.5，另開 [[Task 141]] 決定 mod 的去留與 source 的位置。
  - B、C、D、F、G 與其他發現記在這裡，對應到各份 RSDC 的「要做的」。

#### Home-RSDC

- c4 run 261118.3：以新的 prompt 對 `imp-home/server` 跑，C4 Dir 是 `imp-home/references/c4/`；`server/` 沒有 SKILL.md，所以是 app。
  - model：person Reader、外部 system Client 與 Mounted app；container Pages（`public/`，只有 style sheet，沒有 component）、Node server（`server.js`，照 [[Task 132.11]] 的新規則有一個 component）與 App config；3 個 dynamic view：開 hub 頁、開掛載的 app、`/healthz`。
  - 使用者答 one computer；validate OK，4 個 finding 都是 modeling rules 說的 expected，7 個 view 都 export 了。
  - 對名稱：使用者選全部用 RSDC 的名稱，User 改成 Reader、Mount 改成 Mounted app、software system 從 `server` 改成 Home、component 從 Server 改成 Hub server；validate 後重新 export。
  - Structurizr local 在 port 8080（PID 10152）；`workspace.json` 與 `.structurizr/` 沒有 commit。
- Home-RSDC：
  - header quote 的 `[[DFD]]` 換成 `[[data-types]]`，重記三個指紋。
  - 補上 2.3 System Context、3.1 Containers 與 3.2 Components，原樣嵌入 view；之後的節依序改號，renumber_rsdc.py 改了 RSDC 自己 65 處與 imp-home 的 SKILL.md、SKILL-tw.md 各 6 處引用。
  - Dataflow 的 DFD 圖與圖例換成讀寫表；以手動修改的 role 寫成 `(assembler)`，因為 check_rsdc.py 以圓括號讀它；「What the diagram cannot show」改成 template 的「What the table cannot show」。
  - Core Component Responsibilities 只留 Hub server，寫出它的 view；Stylesheet 移到「How they interact」，說明它不是 component；Execution Flow 拿掉「drawn in the notation of the DFD」與 Stylesheet 一節，加上兩列 dynamic view 的表。
  - 第 3 章開頭與 Execution Flow 開頭照 template 的句子；Dataflow 開頭與「Node does all of it; there is no kernel」保留 Home 自己的寫法。
- 程式碼註解：`server/server.js` 20 行與 `scripts/test_hub.js` 8 行的「design 2.N」照新節號改；server.js 是 CRLF，第一次改時被轉成 LF，還原後以 bytes 重改；`node --check` 通過，`node scripts/test_hub.js` 26 項全部通過。
- 檢查：
  - `check_rsdc.py --c4`：英文檔 PASS 44、FAIL 0，1 個 WARN（第 1 章的 `file://`，原本就有）；System Context、名稱、Containers、Components、component 的檔與 view、dynamic view 全部 PASS。
  - 加 `--tw`：PASS 13、FAIL 0，term 的 WARN 和 HEAD 一樣。
  - twin 由 chinese run 261118.31 改，parity 0 failure、WARN 和 HEAD 一樣，verify 通過；imp-home 的 SKILL pair parity 的 WARN 和 HEAD 一樣；md-style 不變。
- 還沒解決：Home-RSDC 是 seed，imp-home 的 gen 把它複製到 target 的 `docs\`，但沒有複製 `references/c4/`；target 的 RSDC 說它的圖是 `c4/workspace.dsl` 的 view，那裡卻沒有 model。

#### ReviewPage-RSDC

- c4 run 261118.4：對 `asd-ste/scripts` 跑，C4 Dir 是 `asd-ste/references/c4/`；`scripts/` 沒有 SKILL.md，所以是 app，`source` 從 `scripts/` 起算，寫成 `make_review.py` 與 `review_server.js`，和 RSDC 的路徑一致，盤點的 C 類就不必改 RSDC 了。
  - model 先照規則畫出 scripts 的 5 支 Python 與 review_server.js；使用者答 one computer；validate OK，4 個 finding 都是 expected，7 個 view 都 export 了。
  - 對名稱：使用者選全部用 RSDC 的名稱，User 改成 Reviewer、Agent 改成 Caller、Source files 改成 The four files、Checkpoint 改成 Run checkpoint、Notes 改成 Review notes、Workspace config 改成 Workspace root、software system 從 `scripts` 改成 ReviewPage、component 改成 Review Builder 與 Review Server。
  - 照決定移除不屬於審核頁的 check_ste、convert_spec、draft 與 save_step 四個 component 和它們的關係；Python container 只剩 make_review.py，照 [[Task 132.11]] 的規則仍有它一個 component。
    validate 後重新 export。
  - Structurizr local 在 port 8081（PID 17111）；`workspace.json` 與 `.structurizr/` 沒有 commit。
- ReviewPage-RSDC：header quote 換成 `[[data-types]]` 並重記；補上 2.3 System Context、3.1 Containers 與 3.2 Components（Python scripts 與 Node server 各一個 view）；Dataflow 的 DFD 圖與圖例換成讀寫表，兩個 record 的 Made from 照原本圖例的藍色箭頭寫；renumber_rsdc.py 改了 53 處，引用它的 asd-ste 檔都沒有節號要改。
- Page Script 併入 Review Builder：它的那一條寫進 Review Builder 的 bullet，Execution Flow 的 `### Page Script` 改成 Review Builder 之下的「The Page Script it writes」一段，Presentation Form 的 Component 欄從 Page Script 改成 Review Builder；Execution Flow 的表為 6 個 flow 各一列，留在頁面上的 4 個寫 `—`。
- asd-ste 的 README 與 twin：When the Skill Is Changed 的樹加上 `references/c4/`，check 命令加上 `--c4 references/c4/workspace.dsl`。
- 檢查：`check_rsdc.py --c4` 英文檔 PASS 45、FAIL 0，1 個 WARN 是把「Python 3.9」讀成節號，原本就有；加 `--tw` PASS 13、FAIL 0，term 的 WARN 和 HEAD 一樣；twin 由 chinese run 261118.32 改，README pair 由 261118.33 改，parity 都是 0 failure；md-style 不變。
- asd-ste README 記錄的 chinese/SKILL.md 是 CHANGED，在這次之前就是，沒有重記。

#### SkillCompiler-RSDC

- 動手前問了兩輪 6 個問題，使用者都照建議選：
  - 保留 5 個 stage，在 3.3 寫明哪些由系統外的 role 做；check_rsdc.py 的 stage 檢查是在 3.3 找 stage 的名稱，所以會 PASS。
  - Compiler 在 Execution Flow 的 step 和 compile SOP（SKILL-Compile.md）對照：SOP 的 Step 1 到 Step 4 已經寫了 Classify、Write、Correct 與 Prove the Steps，圖與「Reads／Passes on」表是重複的，刪掉；Compile 與 Verify 內的順序是規則，寫進 2.4 的 Order Imposed by the Data。
  - Compiled Script 的三個部分寫進 2.2 的 Compiled Script 條目；它在 Execution Flow 的 4 個 step，2.8 CLI 與 2.6 Source Fingerprint 已經寫了，刪掉。
  - c4：no Deployment view；名稱全部用 RSDC 的，包括兩個 component；一起改完一個 commit，不跑 `/check-skill`。
- c4 run 261118.5：對 compile-skill 跑，C4 Dir 是 `references/c4/`；原始碼和複本驗證時一樣，model 沿用 c4 run 261118.2 的；validate OK，2 個 finding 都是 expected，5 個 view 都 export 了；名稱改成 Caller、Workspace configuration、Source Scanner 與 Contract Checker，software system 改成 SkillCompiler，view 裡不再有 skill 的名字；Structurizr local 在 port 8082（PID 20960）。
- SkillCompiler-RSDC：
  - header quote 換成 `[[data-types]]` 並重記；補上 2.3 System Context、3.1 Containers 與 3.2 Components；Dataflow 的 DFD 圖與圖例換成讀寫表，Skill Source 的寫入者寫成 `(person revising the skill)`。
  - 3.3 只留 Source Scanner 與 Contract Checker，寫出檔與 view；「How they interact」寫明 Compiler 做 Compile 與 Verify 的其餘部分、Compiled Script 做 Check freshness、Introspect 與 Run a step。
  - 3.4 加上兩個命令的 dynamic view 表，拿掉 Compiler 與 Compiled Script 兩節；Contract Checker 的第 3 步不再引用被拿掉的「Check contracts, above」。
  - 新寫的 Order 一行原本引用 2.6，是 forward reference，checker FAIL 後拿掉引用。
  - renumber_rsdc.py 改了 RSDC 自己與引用它的檔共 80 處、twin 60 處；`scan_source.py` 與 `check_compiled.py` 的 docstring 與註解另外改了 20 行（「section 2.7」等，script 認不出這種寫法），兩支都還能 parse。
- 引用它的檔：compile-skill 的 README 第 101 行與 gen-rsdc-skill 第 327 行的「§2.4 *Dataflow* draws」改成由讀寫表給出，README 第 208 行的 DFD.md 換成 data-types.md，第 227 行不再說 compile SOP 是 Execution Flow 裡 Compiler 的部分；兩者以 `cited` 記錄的 SkillCompiler-RSDC 讀過後重記。
  更正：盤點時以為 compile-skill README 第 226 行的第 4 章節號要改，Platform Traps 是 Optional，所以不改。
- 檢查：`check_rsdc.py --c4 --skill-name compile-skill` 英文檔 PASS 48、FAIL 0，1 個 WARN 是 CLI 寫了 Compiled Script、3.3 沒有拆解它，照決定接受；加 `--tw` PASS 13、FAIL 0；twin 的第 725 與 756 行改成照抄 template twin 的共有句子；twin 由 chinese run 261118.34 到 261118.36 改，parity 都是 0 failure；三對檔的 md-style 不變；CHANGES.md 為三份 RSDC 加一則。

#### imp-home 的 target model

- 動手前問了兩輪 6 個問題，使用者都照建議選：
  - gen 把 seed 的 `references/c4/` 複製到 target 的 `docs/c4/`，和複製 seed 文件同一步；target 的目錄結構和 `imp-home/server/` 相同，所以 model 的路徑對得上，也不必問 deployment 與名稱。
  - gen 在程式結構上偏離 seed（新增或拿掉一個檔、store 或它連到的 system）時，對 target 跑 c4 並重新嵌圖；只改文字、按鈕或值時不必。
  - imp-home 的 update 這次不改，記進 [[Task 136]]；Task 136 的那一步已改號成第 8 步。
  - 只複製 `workspace.dsl` 與 `views/`；根目錄的 `.gitignore` 加上 `.structurizr/`。
  - imp-home 的 SKILL.md：DEDICATED TERMINOLOGY 加 **seed model** 與 **target model**，CONFIGURATION 加 seed model、c4 skill 與 target model，MUST FOLLOW 的「gen copies」加上 C4 model，Step 2 加上複製與偏離時重跑 c4。
    imp-home 的 Step 0 沒有要確認的檔案清單，所以那裡不加。
  - 驗證：parity、md-style，以及在 scratchpad 模擬一次 gen 的複製。
- Home-RSDC 的 Directory Structure 加上 `docs/c4/`，因為 target 從此多了這個目錄；`check_rsdc.py --c4` 仍是 PASS 44、FAIL 0，加 `--tw` 是 PASS 13。
- 驗證：在 scratchpad 做一個假的 target，放進 `server.js`、`public/app.css`、四份 seed 文件與 `docs/c4/`；target 的 Home-RSDC 不加 `--c4` 也從旁邊的 `c4/` 找到 model，PASS 44、FAIL 0，加 `--tw` 是 PASS 13。
- twin 由 chinese run 261118.39（SKILL）與 261118.40（Home-RSDC）改，parity 0 failure，SKILL pair 的 4 個 WARN 和 HEAD 一樣；md-style 不變；CHANGES.md 加一則。

#### InvFinSight-RSDC 移出

- 使用者決定把 InvFinSight-RSDC 從這個 task 移除：它在 InvestForge，這個 workspace 不動 InvestForge，轉換交給 InvestForge 自己開 task 做，這裡不再記它的結果。
- 拿掉之後，「要做的」都已完成，使用者決定把這個 task 標成完成。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 每一份 RSDC 照這些做法轉成新格式，一份一個 commit：
  1. 對它的程式目錄跑 `/c4`，C4 Dir 指到 RSDC 旁的 `c4/`（[[Task 132.11]]），回答 deployment；和使用者對 SystemContext 的名稱；software system 改名成 RSDC 的系統名；移除不屬於這個系統的 component；validate 並重新 export views。
  2. 用 [[Task 132.6]] 的 [renumber_rsdc.py](../skill-groups/common/scripts/renumber_rsdc.py) 改節號，連同 twin。
  3. 補上 System Context、Containers 與 Components，原樣嵌入 view；Dataflow 拿掉圖，改成讀寫表的 4 個部分；Core Component Responsibilities 寫出每個 component 的檔與 view，Execution Flow 寫出 dynamic view；header quote 的 `[[DFD]]` 換成 `[[data-types]]`。
  4. twin 由 chinese skill 以 INCREMENTAL 改；重記 RSDC-Standard.md、data-types.md 與 template 的指紋。
  5. 跑 check-rsdc 加 `--c4`，比對差異是 0；停掉 Structurizr local。
- ✅ Step 2 - Home-RSDC（imp-home）：對 `imp-home/server/` 跑 c4，C4 Dir 是 `imp-home/references/c4/`；Stylesheet 移出 Core Component Responsibilities；`server/server.js` 與 `scripts/test_hub.js` 約 26 處引用節號的註解跟著改號；Dataflow 開頭與「swapping the kernel」等不成立的共用句照實改寫；[imp-home 的 SKILL.md](../skill-groups/archived/skills/imp-home/SKILL.md) 第 437 行引用的 §2.7、§2.5 等節號跟著改。
- ✅ Step 3 - ReviewPage-RSDC（asd-ste）：只對審核頁的程式跑 c4，C4 Dir 是 `asd-ste/references/c4/`；路徑寫成 `scripts/make_review.py` 與 `scripts/review_server.js`；Page Script 併入 Review Builder，Presentation Form 的 Component 欄跟著改；asd-ste 的 README 第 477 行的 check 命令加上 `--c4`；查引用它的 skill 的節號。
- ✅ Step 4 - 決定 imp-home 的 gen 是否也把 `references/c4/` 複製到 target 的 `docs/c4/`，或讓 target 自己跑 c4（複製；結構偏離時才跑 c4）。
- ✅ Step 5 - MermaidView-RSDC：source 分散、mod 的 source 不見，移到 [[Task 141]]。
- ✅ Step 6 - SkillCompiler-RSDC（compile-skill）：先決定重新設計的範圍，見「收集的資料」的「SkillCompiler 移到最後」。
  - 引用它的節號跟著改：[compile-skill 的 README](../skill-groups/archived/skills/compile-skill/README.md) 第 101 行的 §2.3 *Dataflow*；第 226 行的 §2.3 到 §2.8；第 4 章的 §4.1 到 §4.4 不變（Platform Traps 是 Optional）；第 227 行要改成 3.3 與 3.4 的 §3.1 *Core Component Responsibilities* 與 §3.2 *Execution Flow*；[gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 第 327 行的 §2.3 *Dataflow*。
  - 第 101 行與 gen-rsdc-skill 第 327 行說 Dataflow 會 draws；新格式的 Dataflow 不畫圖，這個字也要改。
  - compile-skill 的 README 與 twin 第 208 行說 SkillCompiler-RSDC 依賴「RSDC-Standard.md, DFD.md and the RSDC template of gen-rsdc-skill」，DFD.md 換成 data-types.md（[[Task 132.7]]）。

## 5. 驗證

- 每一份 RSDC 的 `depends_on.py check` 是 UNCHANGED。
  結果：通過，Home、ReviewPage 與 SkillCompiler 三份都在改完時重記了 RSDC-Standard.md、data-types.md 與 template。
- 每一份 RSDC 的 check-rsdc 通過，比對 `c4/workspace.dsl` 的差異是 0；這也是 [[Task 132.4]] 交過來的 reverse 完整驗證。
  結果：通過，三份加 `--c4` 都是 0 failure，加 `--tw` 也是 0 failure，見「收集的資料」的各份一節。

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
  - 建立 sub task：[[Task 132.1]] 換了 RSDC 的格式，舊的 RSDC 留到這裡改。
- 跟上 Task 132 的決定
  - [[Task 132]] 決定 System Context 自成 2.3：加上引用這些 RSDC 的 skill 跟著改節號，用 [[Task 132.6]] 的改號 script；背景補上新的第 2 章。
- 照 tw-keep-english.md 改詞
  - 照 [tw-keep-english.md](../skill-groups/common/references/tw-keep-english.md)，「模板」改成 template（[[Task 132]]）。
- 跟上 Task 132.6
  - [[Task 132.6]] 完成：改號 script 是 [renumber_rsdc.py](../skill-groups/common/scripts/renumber_rsdc.py)，用法見它的說明與 CHANGES.md；Home-RSDC 與 imp-home 的複本上試過，改 71 處。

#### 當天成果

- 狀態：尚未開始——等 gen-rsdc-app、gen-rsdc-skill 與 imp-app 能產生新格式，再重寫用 DFD 的 RSDC。

### 2026-11-17

#### 當天摘要

- 跟上 Task 132.7
  - [[Task 132.7]]：加上一項：compile-skill README 第 208 行的 DFD.md，在 SkillCompiler-RSDC 改成新格式後換成 data-types.md。

#### 當天成果

- 狀態：尚未開始——等 gen-rsdc-app、gen-rsdc-skill 與 imp-app 能產生新格式，再重寫用 DFD 的 RSDC。

### 2026-11-18

#### 當天摘要

- 跟上 Task 132.4
  - [[Task 132.4]] 完成，它的 reverse 完整比對（差異是 0）交給這裡驗證。
- 更新內容
  - 更新內容：決定手動轉格式、c4 對 skill 目錄跑再移除不屬於 app 的程式、MermaidView 先待查、順序與 commit；背景加上各份 RSDC 的程式與 C4 Dir，以及 [[Task 132.4]] 學到的事；「要做的」改成每份 RSDC 的 5 個步驟與各份的項目，過期的行號改成第 327 與 437 行。
  - SkillCompiler 移到最後：照 Compiler 與 Compiled Script 的決定，它要重新設計；更正第 4 章節號不變。
- 盤點並等 Task 132.11
  - 盤點三份 app RSDC：不一致分成 7 類；c4 的規則與 prompt 由新的 [[Task 132.11]] 改，這個 task 等它；MermaidView 移到 [[Task 141]]；Depends on 加 [[Task 132.11]]。
  - [[Task 132.11]] 完成：c4 的 prompt 可以指定 C4 Dir，單一 module 的 container 也畫一個 component，可以開始做 Home。
- Home-RSDC 轉成新格式
  - Home-RSDC 轉成新格式：c4 run 261118.3 對 `imp-home/server` 跑、寫到 `references/c4/`，`check_rsdc.py --c4` PASS；server.js 與 test_hub.js 的節號註解跟著改；狀態改成進行中。
- ReviewPage-RSDC 轉成新格式
  - ReviewPage-RSDC 轉成新格式：c4 run 261118.4 對 `asd-ste/scripts` 跑、寫到 `references/c4/`，移除 4 支不屬於審核頁的程式，Page Script 併入 Review Builder，`check_rsdc.py --c4` PASS。
- SkillCompiler-RSDC 轉成新格式
  - SkillCompiler-RSDC 轉成新格式：保留 5 個 stage，Compiler 與 Compiled Script 移到系統外，c4 run 261118.5，`check_rsdc.py --c4` PASS；引用它的 README、gen-rsdc-skill 與兩支 script 跟著改；CHANGES.md 為三份 RSDC 加一則。
- imp-home 複製 C4 model
  - imp-home 的 gen 把 seed 的 C4 model 複製到 target，結構偏離時重跑 c4；Home-RSDC 的 Directory Structure 加上 `docs/c4/`；`.gitignore` 加上 `.structurizr/`；[[Task 136]] 的第 8 步記下 imp-home 的 update。
- 結案
  - 完成：InvFinSight-RSDC 移出這個 task，交給 InvestForge；狀態改成完成。

#### 當天成果

- 狀態：完成——Home、ReviewPage 與 SkillCompiler 三份 RSDC 都已轉成新格式，imp-home 的 gen 也把 C4 model 複製到 target；MermaidView 移到 [[Task 141]]，InvFinSight-RSDC 交給 InvestForge。

### 2026-11-28

#### 當天摘要

- 連結改成文字
  - [[Task 141]] 刪掉了 MermaidView-RSDC，指向它的連結改成檔名的文字；意思不變。

#### 當天成果

- 狀態：完成——Home、ReviewPage 與 SkillCompiler 三份 RSDC 都已轉成新格式，imp-home 的 gen 也把 C4 model 複製到 target；MermaidView 移到 [[Task 141]]，InvFinSight-RSDC 交給 InvestForge。
- 指向 MermaidView-RSDC 的連結改成檔名的文字（[[Task 141]]）。

### 2026-12-01

#### 當天摘要

- 改連結
  - imp-home 的連結改指 `skill-groups/archived/skills/imp-home/`，字句沒有改（[[Task 177]]）。

#### 當天成果

- 狀態：完成——Home、ReviewPage 與 SkillCompiler 三份 RSDC 都已轉成新格式，imp-home 的 gen 也把 C4 model 複製到 target；MermaidView 移到 [[Task 141]]，InvFinSight-RSDC 交給 InvestForge。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；3 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——Home、ReviewPage 與 SkillCompiler 三份 RSDC 都已轉成新格式，imp-home 的 gen 也把 C4 model 複製到 target；MermaidView 移到 [[Task 141]]，InvFinSight-RSDC 交給 InvestForge。
