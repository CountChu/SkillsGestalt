# Task 126 - 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖

**Status**：
- 完成——c4 skill 與三份 twin 已寫好；對 InvFinSight-RSDC.md 的 run 261115.1 一次通過 `validate`，Structurizr local 顯示 12 個 view；check-skill run 261115.7 的 14 項都已處理。

**Goal**：
- 新的 c4 skill：讀一份 RSDC，在 RSDC 旁邊寫出 C4 model 的 `c4/workspace.dsl`，在本機檢查，再開 Structurizr local 給使用者看圖。
  - 照與使用者定下的設計（表 1）寫 SKILL.md、README.md、`references/c4-modeling-rules.md` 與它們的 twin，以及算元素與關係數的 script。
  - 開 `structurizr local` 前先看 port，被佔用時換下一個空的 port。
- 跑 `gen_config.py`，CHANGES.md 加一條。
- 對 InvFinSight-RSDC.md 跑一次 `/c4`：五種 view 都在，`validate` 通過，看得到 System Context 與 Container 圖。
- 跑 `/check-skill c4`，處理找到的每一項；三份 twin 的 `check_parity.py` 都是 0 failure。

**Raised**：
- 2026-11-15，使用者上完 Hello World 2026 的 AI-Driven Architecture workshop，裝好 Homebrew 的 structurizr，要一個讀 RSDC、畫出 C4 model 的 skill。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 125]] - 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | 同一天做的 check-rsdc 審核頁，對象也是 InvFinSight-RSDC.md；c4 讀的 RSDC 最好先過 check-rsdc。 |
| [[Task 127]] - 給 check-skill 一個審核頁，在頁面上選要套用的 item | 同時在改 check-skill 的審核頁與 Working Dir；本 task 的 check-skill run 用的是改之前的 `temp/check-skill/`。 |

## 1. 背景

workshop 用 Structurizr DSL 畫 C4，規則寫在講者的 `AGENTS.md`：只改 `structurizr/workspace.dsl`，完成前用 Structurizr MCP 跑 `validate`、`inspect`、`parse`。
這份 `AGENTS.md` 在課程資料夾 `3-Res/Courses/Hellow World 2026/courses/ai-driven architecture/hello-world-2026/`，不在本 repo。
課程資料夾的 Notes.md〈有沒有能畫 C4 的 skill 或 MCP〉記下：有 Structurizr MCP，但沒有專門畫 C4 的 skill。

本 repo 的 app 與 skill 都有 RSDC，例如 InvFinSight-RSDC.md、[Home-RSDC.md](../skill-groups/archived/skills/imp-home/references/Home-RSDC.md)。
RSDC 的第 3 章 Design 寫 component、module 與 Execution Flow，見 [RSDC-Standard.md](../skill-groups/common/references/RSDC-Standard.md)，內容足以畫出 C4。
另一個 session 已依 InvFinSight-RSDC 手寫過一份 C4 草稿 `InvFinSight-c4.dsl`（課程資料夾，165 行），並用 `structurizr local` 看過圖。
本 task 把這件事做成 skill：讀一份 RSDC，寫出 `workspace.dsl`，在本機檢查，再開 Structurizr 給使用者看圖。

## 2. 結論

- 新增 [c4](../skill-groups/common/skills/c4/SKILL.md) skill，六個 step：Warmup、讀 RSDC 成 model、取得部署、寫 workspace file、檢查、開圖（表 3）。
- 對 InvFinSight-RSDC.md 實際跑一次（run 261115.1）：model 有 8 個 container、12 個 component、7 個 external system、30 條 relationship、6 個 flow；DSL 第一次就通過 `validate`，`inspect` 的 6 項都是規則說預期會報的；Structurizr local 開在 http://127.0.0.1:8080/，System Context 與 Container 圖都畫得出來（表 6）。
- check-skill run 261115.7 報 5 個 issue、9 個 recommendation，全部處理，其中 3 項由使用者選（表 7）。
- 留下的事：check-skill run 261115.7 的 Step 5 沒有更新 vault 的 Skills Dashboard，因為 subagent 跑 `update_dashboard.py` 被權限擋下；三份 twin 照 chinese skill 的 step 手寫並通過 `check_parity.py`，但沒有寫 chinese 的 run record。
- InvestForge 的 `InvFinSight/docs/c4/` 是另一個 repo 的新目錄，還沒 commit。

**表 1：與使用者定下的設計（2026-11-15，四輪提問）**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | skill 名 | `c4`，放在 `skill-groups/common/skills/c4/`，呼叫時打 `/c4 <RSDC 路徑>` |
| 2 | 輸出位置 | RSDC 旁邊的 `c4/`，例如 `c4/workspace.dsl`；Structurizr 存的 `workspace.json` 版面也留在那裡 |
| 3 | 第一版的 view | System Context、Container、Component、Dynamic 與 Deployment 都要 |
| 4 | 建模規則 | 把課程 `AGENTS.md` 的通用規則改寫成 [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 加 twin；去掉只屬於 Lab 的部分 |
| 5 | 檢查 | 本機 structurizr 的 `validate` 與 `inspect`；方塊與線的數目由 `export -format json` 算，不用遠端 MCP |
| 6 | 看圖 | 在背景於 `c4/` 開 `structurizr local`，給使用者網址 |
| 7 | 語言 | 元素名照 RSDC 英文的 component 名；描述與關係的動詞片語用 twin 的繁中 |
| 8 | 做法 | 照 gen-skill 的 step 產生，不先寫 C4-RSDC.md；之後用 check-skill 檢查 |
| 9 | RSDC component 怎麼對到 C4 | 依執行期分 container，RSDC component 變成 C4 component；每個資料檔一個 `"Database"` container |
| 10 | RSDC 沒寫部署 | 問使用者（Step 2） |
| 11 | ADR | 不搬，第一版不寫 ADR |
| 12 | port 被佔用 | 換 8080 到 8099 之間下一個空的 port |
| 13 | 輸出與 Working Dir | 有 step file、沒有 MD report；Working Dir 是 `checkpoints/c4/{yymmdd}.{N}/` |
| 14 | twin | SKILL、README 與 reference 都有 twin |
| 15 | Dynamic view | 3.4 每一項會離開頁面的能力各一張 |
| 16 | check-skill 4.6、5.2、6.4 | (c)、(a)、(a)，見表 7 |
| 17 | twin 裡的 C4 term | 在 reference 加 `## Terminology`，不改共用的 tw-keep-english.md |

**表 2：新增與修改的檔案**

| 檔案 | 內容 |
| --- | --- |
| [SKILL.md](../skill-groups/common/skills/c4/SKILL.md) 與 SKILL-tw.md | 六個 step；glossary 有 RSDC、C4 Dir、workspace file、model file（含它的鍵）、DSL Checker、Viewer Opener 等；只在 macOS 與 Linux 執行 |
| [README.md](../skill-groups/common/skills/c4/README.md) 與 README-tw.md | Dataflow（34 條箭頭）、Step Purposes、Files Each Step Uses、When the Skill Is Changed；header quote 以 `depends_on.py record` 記錄 |
| [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 與 twin | Terminology、From an RSDC to a C4 Model、Writing the DSL（Syntax、Content、Themes、Views、Before the Run Ends） |
| [check_dsl.py](../skill-groups/common/skills/c4/scripts/check_dsl.py) | 跑 `validate`、`inspect`、`export -format json`，寫 `check.json`：finding、每個 view 的數目與 element、`not_shown` |
| [open_viewer.py](../skill-groups/common/skills/c4/scripts/open_viewer.py) | 找已在服務 C4 Dir 的 Structurizr local，否則以 `SERVER_PORT` 與 `SERVER_ADDRESS=127.0.0.1` 在背景開一個，等到它回應 |
| [AGENTS.md](../AGENTS.md) | `gen_config.py` 重新產生，skill 表多了 `c4` |
| [CHANGES.md](../skill-groups/common/CHANGES.md) | 2026-11-15 一條：Forge 要 `brew install structurizr`，並跑 `gen_config.py` |

**表 3：c4 的 step**

| Step | 做什麼 | script |
| --- | --- | --- |
| 0 - Warmup | 查作業系統、`lsof`、`structurizr version`、RSDC 與 twin；取 Run Number | — |
| 1 - Read the RSDC into a model | 照 modeling rules 寫 `model.yaml`，每項附 RSDC 章節 | — |
| 2 - Get the deployment | RSDC 沒寫部署時問使用者 | — |
| 3 - Write the workspace file | 寫 `c4/workspace.dsl`；已存在時先問取代或停止 | — |
| 4 - Check the workspace file | 跑 DSL Checker，validate 失敗最多修三次；每項 finding 判 fix 或 keep | check_dsl.py |
| 5 - Open the diagrams | 跑 Viewer Opener，給 URL、PID 與 `kill <pid>` | open_viewer.py |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 讀課程的 AGENTS.md

**表 4：課程 AGENTS.md 的規則分成兩類**

| 類別 | 規則 |
| --- | --- |
| 通用，搬進 reference | `{` 放在宣告行尾；view key 只用 `a-zA-Z0-9_-`；`autoLayout` 一定寫方向；`include *` 只含直接相連的元素，經外部系統才連到的人要另寫 `include`；每個元素一句職責描述；container 與 component 要寫 technology；關係寫成動詞片語，機器之間的協定放在最後一個字串；人到系統通常不寫協定，不為了讓 `inspect` 不報錯而編協定；不屬於我們的系統加 `"External System"` tag；主題只用 raw GitHub URL，不用 `theme default`；雲端主題固定在 release tag；deployment view 不重畫 model 已有的關係；完成前跑 `validate` 與 `inspect`，照實回報 |
| 只屬於 Lab，不搬 | 「只改 `structurizr/workspace.dsl`」；「只做這一步要求的」；first step 與 deployment step 的時機；ADR 範例檔名 `0001-reuse-existing-realname-app.md`；連不上 MCP 要照實說 |

- 講者在 2026-10-13 改過一次：人到系統的關係不硬加協定，`inspect` 報缺 technology 時照實回報（QA session 查 git 紀錄得知）。

#### 試本機的 structurizr

在 scratchpad 複製課程的 `workspace.dsl` 與 `adrs/` 試跑 Homebrew 的 structurizr 2026.10.26：

**表 5：本機指令的結果**

| 指令 | 結果 |
| --- | --- |
| `structurizr validate -workspace workspace.dsl` | 沒有 `adrs/` 時報 `!adrs adrs` 找不到；複製 `adrs/` 後通過，結束碼 0；寫壞的 `autoLayout xx` 結束碼 1 |
| `structurizr inspect -workspace workspace.dsl` | 每項一行 `ERROR \| <規則> \| <說明>`，例如人到系統缺 technology、有 container 的系統缺 documentation、workspace 沒有 scope |
| `structurizr export -workspace workspace.dsl -format json -output out` | 寫出 `out/workspace.json`；每個元素的 `properties` 留著 DSL identifier，例如 `ifs.pages` |
| `structurizr local help` | 不是說明，而是以 `help` 為目錄啟動 local 伺服器 |
| `structurizr local -port 8099 .` | 沒有 `-port` 選項，它把 `-port` 當成目錄建了一個 workspace |
| `SERVER_PORT=8099 structurizr local .` | 有效；約 18 秒開始監聽，20 到 30 秒才回應 HTTP；加 `SERVER_ADDRESS=127.0.0.1` 只綁本機 |

- 輸出夾雜很多 `WARNING` 行，script 會濾掉。
- `structurizr local` 在它的目錄寫 `workspace.json` 與 `.structurizr/`。
- 試的時候用 `pkill -n` 停自己開的伺服器；之後 8080 上另一個 session 的伺服器也不在了，`pkill -n` 只停最新的一個，所以推斷是那個 session 自己停的。

#### 寫 skill

- 照 gen-skill 的 Step 1 到 Step 5 手寫：SKILL.md 從 SKILL-tmp.md、README.md 從 README-tmp.md；`depends_on.py record` 記錄 README 的 header quote；跑 `gen_config.py`。
- reference 用一般英文，沒有 STE 的 header：沒有人用 asd-ste 檢查過它，加了會宣稱一個沒做的檢查。
- 寫規則時補了三條：workspace 要 `configuration { scope softwaresystem }`；沒有 documentation 與沒有 decisions 的 finding 是預期中的；只在頁面內作用的能力不畫 dynamic view。
- `open_viewer.py` 測過三種情況：新開（8080，22 秒）、同一個目錄再跑一次會沿用、8080 被佔時改開 8081。
- `check_dsl.py` 的 `not_shown` 測過：拿掉 Kernel 的 component view，列出它的 4 個 component。

#### run 261115.1：對 InvFinSight-RSDC.md 跑 /c4

**表 6：run 261115.1 的結果**

| 項目 | 結果 |
| --- | --- |
| model | 2 個 person、7 個 external system、8 個 container（其中 5 個是資料儲存）、12 個 component、30 條 relationship、6 個 flow |
| 沒畫 flow 的能力 | 3.4 的 14 項中 8 項：選 unit、在 MOPS 打開、只保留持有中、停止 batch 等只在頁面內作用 |
| 部署 | RSDC 1.1 的「一個人，一台機器」與 3.3 給出，Step 2 不必問 |
| validate | 第一次就通過（rounds 1） |
| inspect | 6 項全部 keep：4 項人到系統沒有 technology，1 項沒有 documentation，1 項沒有 decisions |
| view | SystemContext、Containers、3 個 Components-、6 個 Dynamic-、Deployment-Standalone，共 12 個；沒有不在任何 view 的元素 |
| 看圖 | http://127.0.0.1:8080/，pid 22945；內建瀏覽器確認 System Context 與 Container 圖 |

和 `InvFinSight-c4.dsl` 草稿比：草稿的外部系統 tag 是 `External`，c4 用 `"External System"`；草稿手寫 styles，c4 用 default theme 的 URL；草稿只有 1 張 dynamic view，c4 有 6 張；草稿把 Callers 叫 Client；c4 多了 `scope softwaresystem`，人到系統的關係不寫「瀏覽器」這種協定。

#### check-skill run 261115.7

由 subagent 跑，六項 check 都做（沒有使用者挑選，因為 subagent 不能問）。

**表 7：check-skill run 261115.7 的 item 與處理**

| item | 問題 | 處理 |
| --- | --- | --- |
| 3.1 | description 沒說 Structurizr local 會在旁邊加檔案 | 補上 |
| 3.2 | 觸發語沒有 architecture、dynamic、deployment diagram | 補上 |
| 4.1 | Step 2 直接寫 `model.yaml` | 改成 **model file** |
| 4.2 | CONFIGURATION 的 run data rules 沒用到 | 刪掉 |
| 4.3 | DSL Checker、Viewer Opener、RSDC twin 的 glossary 重述 step | 縮成「它是什麼」 |
| 4.4 | CONFIGURATION 用 Scripts 而不是兩個 term | 分成兩行 |
| 4.5 | 「the workspace」「the model」各指兩個東西 | 改成 `workspace` 區塊、`model` 區塊、**workspace file** |
| 4.6 | Step 1 與 reference 對只有一個 component 的 container 說法相反 | (c) Step 1 改成照 modeling rules |
| 5.1 | 指令範例用 `\` | 改成 `/` |
| 5.2 | `ps`、`lsof`、`start_new_session`、`brew`、`kill` 在 Windows 不能用 | (a) 聲明只支援 macOS 與 Linux；Step 0 在 Windows 停止並查 `lsof` |
| 6.1 | 圖少了 Step 0 讀 RSDC、Step 3 與 5 讀 step_0、Step 3 讀已有的 workspace file 與取代的回答 | 補上箭頭與 replace answer |
| 6.2 | 三條箭頭顏色錯 | `MODEL --> S4` 改藍；到使用者與 Structurizr local 的改黑 |
| 6.3 | Step 4 沒提 `validate.txt` 等 | 補上 |
| 6.4 | Step 4 要找沒顯示的元素，但 check.json 只有數目 | (a) `check_dsl.py` 寫出每個 view 的 element 與 `not_shown` |

subagent 也記下三個 checker 缺陷：沒有準則判 step 重述並違反它讀的 reference；`scan_skill.py` 把一行兩個粗體 term 讀成一個；`unsourced_data` 只看圖。

#### 寫 twin

- 照 chinese skill 的 Step 1 到 Step 3：`scan_md.py`、`diff_md.py`（三份都是 FULL，沒有 twin），翻譯，`check_parity.py`。
- 三份都 0 failure；剩下的警告都讀過：reference 的 person 少一次是引用的「一個人，一台機器」，是一般用語。
- C4 term（person、container、component、view 等）不在共用的 keep-English 清單上；改在 reference 加 `## Terminology`，讓它們是 glossary term 而保留英文。
- 六份檔案都以 `reformat_md.py --mode clean` 在副本上跑過，沒有改動。

#### container 的 component 改成正面寫法

- 使用者問能不能把 container 定義成「含兩個以上 component」；不採用：資料儲存沒有 component，只有一個 component 的執行期也是獨立的 process，兩者都還是 container。
- 改寫 [c4-modeling-rules.md](../skill-groups/common/skills/c4/references/c4-modeling-rules.md) 第 46 行與 twin 的同一行：從「只有一個 RSDC component 的 container 沒有 component」改成「container 沒有 component，或有兩個以上：只有在它含有兩個以上的 RSDC component 時，它才有 component」。
- 意思沒變，Terminology 的 component 定義不重述這條規則；InvFinSight 的 container 不是 0 個就是 2 個以上 component，`c4/workspace.dsl` 不必重跑。
- twin 的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 決定 RSDC 到 C4 的對應，寫進 skill。
- ✅ Step 2 - 決定 ADR 規則要不要搬：不搬。
- ✅ Step 3 - 寫 `references/c4-modeling-rules.md` 與 twin。
- ✅ Step 4 - 照 gen-skill 產生 SKILL.md、SKILL-tw.md、README.md、README-tw.md。
- ✅ Step 5 - 寫算元素與關係數的 script。
- ✅ Step 6 - 開 `structurizr local` 前先看 port；被佔用時換下一個空的 port。
- ✅ Step 7 - 跑 `gen_config.py`。
- ✅ Step 8 - 在 CHANGES.md 加一條。
- ✅ Step 9 - 對 InvFinSight-RSDC.md 跑一次 `/c4`，和草稿比較。
- ✅ Step 10 - 跑 `/check-skill c4`，修正找到的問題。

## 5. 驗證

- run 261115.1 在 RSDC 旁邊寫出 `c4/workspace.dsl`，五種 view 都在。
- `check_dsl.py`：`validate: OK`；`inspect` 的 6 項都回報並判 keep；元素與關係數由 script 從 JSON 算出。
- 內建瀏覽器開 http://127.0.0.1:8080/ 看得到 System Context 與 Container 圖。
- check-skill run 261115.7 的 14 項都處理；三份 twin 的 `check_parity.py` 都是 0 failure；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

- Structurizr 本機 CLI 的檢查迴圈：`validate`、`inspect`、`export -format json` 三個指令取代遠端 MCP 的 `validate`、`inspect`、`parse`，DSL 不必送到第三方；export 的 JSON 留著 DSL identifier，可以算出每個 view 有哪些元素（來源：本 task 的表 5 與 check_dsl.py）。
- Structurizr local 換 port：沒有 `-port` 選項，用環境變數 `SERVER_PORT`，加 `SERVER_ADDRESS=127.0.0.1` 只綁本機；啟動要 20 到 30 秒（來源：表 5）。
- 從 RSDC 到 C4 的對應：依執行期把 RSDC component 分成 container，資料檔各一個 container，3.4 的能力變成 dynamic view（來源：c4-modeling-rules.md）。

### 適合併進現有 topic

—

### 不算知識

- `structurizr local help` 會啟動伺服器，不是印說明。
- check-skill 的 subagent 跑 `update_dashboard.py` 被權限擋下，vault 的 Skills Dashboard 沒有 c4 的這次結果。
- 課程 `AGENTS.md` 與 `InvFinSight-c4.dsl` 的位置。

## 7. 日誌

### 2026-11-15

#### 當天摘要

- 提出
  - 開 task：讀課程 `AGENTS.md` 與 QA session，兩輪提問定下表 1 的設計；在 scratchpad 試本機 structurizr 的指令。
- 寫 skill 並結案
  - 做 task：再兩輪提問定下表 1 的 9 到 15；寫 c4 的 SKILL、README、reference 與兩支 script；跑 run 261115.1；check-skill run 261115.7 的 14 項全部處理（使用者選 4.6(c)、5.2(a)、6.4(a)）；寫三份 twin；task 完成。
- 改寫 container 的 component 規則
  - 把 container 的 component 規則改成正面寫法：0 個或 2 個以上。

#### 當天成果

- 狀態：完成——c4 skill 與三份 twin 已寫好；對 InvFinSight-RSDC.md 的 run 261115.1 一次通過 `validate`，Structurizr local 顯示 12 個 view；check-skill run 261115.7 的 14 項都已處理。

### 2026-12-01

#### 當天摘要

- 改連結
  - imp-home 的連結改指 `skill-groups/archived/skills/imp-home/`，字句沒有改（[[Task 177]]）。

#### 當天成果

- 狀態：完成——c4 skill 與三份 twin 已寫好；對 InvFinSight-RSDC.md 的 run 261115.1 一次通過 `validate`，Structurizr local 顯示 12 個 view；check-skill run 261115.7 的 14 項都已處理。
