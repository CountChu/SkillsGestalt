# Tasks

跨 session 的待辦工作。
每個 task 是 `tasks/Task N.md` 一個檔案。
本檔有三張摘要表：「正在進行的」一節的表 1 只列正在進行的 task；「尚未完成的」一節的表 2 列出尚未完成的 task（⬜、🔄 與 ⏸），分成表 2.1、表 2.2 等子表；「所有 Task」一節的表 3 列出所有 task；「圖例」一節說明圖示與空號。
先讀表 1 與表 2，再只開需要的那個 task。
task 檔的格式與摘要表的維護方式，見 [task-rules.md](../skill-groups/common/rules/task-rules.md)；檢查指令見根目錄的 [AGENTS.md](../AGENTS.md)。

## 1. 正在進行的

**表 1：正在進行的 task**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |

## 2. 尚未完成的

**表 2.1：check-skill 的 checker 缺陷與準則**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 248]] | reduce-md 與 explain-findings 的 review server 都用 port 8793 | ⬜ | — |
| [[Task 244]] | 處理 check-skill 自我檢查 run 261213.104 的 recommendation 與幾個 checker defect | ⬜ | — |
| [[Task 250]] | 修正 run_skill_checks.py 檢查 Forge 的 skill 時的 2 個 checker 缺陷 | ✅ | — |
| [[Task 243]] | 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | ✅ | [[Task 240]] ✅、[[Task 241]] ✅、[[Task 242]] ✅ |
| [[Task 242]] | explain-findings 改成兩個指令：產生 review page，之後再讀回答 | ✅ | — |
| [[Task 241]] | reduce-md 改成兩個指令：產生 review page，看過之後再刪行 | ✅ | — |
| [[Task 240]] | asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔 | ✅ | — |
| [[Task 239]] | 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | ✅ | — |
| [[Task 238]] | review page：「直接修正」的 entry 預設為套用 | ✅ | — |
| [[Task 237]] | SKILL template 加通則：run record 寫出之後停下的 step，先以 save_step.py 加 --stopped 存檔 | ✅ | — |
| [[Task 223]] | 修正 Task 207 試跑找到的 3 個 checker 缺陷 | ✅ | — |
| [[Task 216]] | 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | ✅ | — |
| [[Task 214]] | 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | ✅ | — |
| [[Task 211]] | update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果 | ✅ | — |
| [[Task 184]] | 修正 Task 181 的試跑與 check-skill 找到的既有問題 | ✅ | — |
| [[Task 156]] | check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | ✅ | — |
| [[Task 140]] | 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | ✅ | [[Task 132.9]] ✅、[[Task 217]] ✅ |
| [[Task 139]] | check-skill 找出跨 skill 的 term 撞名 | ✅ | — |

**表 2.2：相依記錄與定期巡檢的 chore**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 249]] | 處理 recheck-skills 2026-12-15 那一批 gen-skill、imp-app 與 asd-ste 的 finding | ⬜ | — |
| [[Task 57]] | 擴充 Chore 1：列出已是核准詞的技術用字，並在拼法清單改了之後重查 | ⬜ | — |
| [[Task 56]] | 建立 md 巡檢的 chore：md-style 與重複的規則 | ⬜ | — |
| [[Task 55]] | 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件 | ⬜ | — |
| [[Task 254]] | 建立排程工作：使用者閒置、額度夠時自動跑 recheck-skills | ✅ | — |
| [[Task 144]] | 用 check-md-deps 重記 common 裡 stale 的相依記錄 | ⊘ | — |
| [[Task 62]] | 讓每個 workspace 有自己的 task 與 chore | ✅ | — |
| └─ [[Task 62.7]] | asd-ste 的 Step 7 只重記本 workspace 的依賴方 | ✅ | [[Task 62.5]] ✅ |
| [[Task 54]] | 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | ✅ | [[Task 165.2]] ✅ |

**表 2.3：imp-app 與 RSDC**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 245]] | 6 份 RSDC 與標準文件跟上 data-types.md 並重記指紋 | ⬜ | — |
| [[Task 253]] | 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外 | ✅ | — |
| [[Task 252]] | 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存 | ✅ | — |
| [[Task 251]] | git 不追蹤 Structurizr local 寫的 workspace.json | ✅ | — |
| [[Task 225]] | imp-dodo-ctl：前置過時就擋下，沿 requires 往上查 | ✅ | — |
| [[Task 219]] | imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run | ✅ | [[Task 218]] ✅ |
| [[Task 218]] | imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來） | ✅ | — |
| [[Task 215]] | AppDock 首頁有兩種模式：dock 表格與展開所有 dock 的 app | ✅ | — |
| [[Task 213]] | 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding | ✅ | — |
| [[Task 209]] | 修 reduce-md 三個缺陷並放回它誤刪的規則 | ✅ | — |
| [[Task 206]] | 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | ✅ | — |
| [[Task 202]] | 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 201]] | 修正 gen-rsdc-skill 在 check-skill run 261201.2 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 200]] | 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 199]] | 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | ✅ | — |
| [[Task 197]] | 放回 reduce-md 誤刪的 imp-app Step 1 內容 | ✅ | — |
| [[Task 186]] | reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句 | ✅ | — |
| [[Task 175]] | 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | ✅ | — |
| [[Task 162]] | imp-app 拿掉 MD report，歷史合併進 History.md | ✅ | — |
| └─ [[Task 162.1]] | imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | ✅ | [[Task 162]] ✅ |

**表 2.4：task 與發佈的 script**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 235]] | 把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用 | ✅ | — |
| [[Task 234]] | write-topic 接受 source: Task N，Source 寫成「Task N @ Forge 名稱」 | ✅ | — |
| [[Task 233]] | task 的「不算知識」也每件事一個 `####` section | ✅ | — |
| [[Task 231]] | check_tasks 的 rule 28 允許子表「表 N.M」 | ✅ | — |
| [[Task 230]] | check_tasks 的 rule 10 把表格裡別名連結的反斜線當成檔名 | ✅ | — |
| [[Task 226]] | publish 的掃描加 secrets：用現成工具擋住明文密碼，不存密碼本身 | ✅ | — |
| [[Task 212]] | 建立 build-bundle skill：把 workspace 做成 git bundle，publish 與 pull 的 chore 改用它 | ✅ | — |
| [[Task 210]] | SkillsGestalt 搬出 Dropbox：bundle 備份改用 config.local.yaml 的 gestaltBundle | ✅ | — |
| [[Task 205]] | 修正建 InvestTrade 時找到的兩個 Forge setup 缺陷：commit_own.py 不能做第一個 commit，Task-1-tmp.md 缺白話說明 | ✅ | — |
| [[Task 204]] | 禁止同名的 skill 與 chore，並修正 spike-rules.md 的 spikesDir | ✅ | — |
| [[Task 196]] | 在 Windows 驗證 script 寫出 LF | ✅ | [[Task 187]] ✅ |
| [[Task 190]] | task 的第五種狀態：⏸ 等待中，用在只等別人的 task | ✅ | — |
| [[Task 189]] | hooks 規則 1：tasksDir 在 repository 外的 Forge 也能用 task N: commit | ✅ | — |
| [[Task 187]] | 統一 workspace 的換行：存檔與 script 寫檔都用 LF | ✅ | — |
| [[Task 181]] | 用 script 找 skill 與 chore 的位置 | ✅ | — |
| [[Task 179]] | spike 拿掉四個欄位與 check_spikes.py | ✅ | — |
| [[Task 178]] | 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N | ✅ | — |
| [[Task 92]] | 同一天再發佈時，保留較早的歷史 | ✅ | — |

**表 2.5：keep-English 與中文版**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 208]] | check_ste.py 不分詞性：只核可為形容詞的字當名詞用也 PASS | ✅ | — |

**表 2.6：新工具**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 247]] | 封存 compile-skill 與 gen-rsdc-skill，取消 Task 72 | ✅ | — |
| [[Task 246]] | task-band 支援 spike：footer 的 Spike 行顯示在 band 上 | ✅ | — |
| [[Task 232]] | explain-findings 加上選項：把要問使用者的問題做成可回答的 review page | ✅ | — |
| [[Task 220]] | 建立 explain-findings skill：把找到的問題白話解釋，附上有格式的原文，產生 HTML | ✅ | — |
| [[Task 177]] | AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | ✅ | — |
| [[Task 72]] | 建 Agentic Panel | ⊘ | — |

**表 2.7：縮短 AGENTS**

| Task | Title | Status | Depends on |
| --- | --- | --- | --- |
| [[Task 203]] | 縮短 AGENTS：照 Spike 261201.1 刪行與合併 | ✅ | — |
| [[Task 198]] | 把「問問題」的規則從 memory 移到 AGENTS | ✅ | — |
| [[Task 183]] | AGENTS 的兩處不清楚：發佈的 commit 與新的 skill | ✅ | — |
| [[Task 180]] | 縮短 AGENTS：刪掉別處已說的行 | ✅ | — |

## 3. 所有 Task

**表 3：所有 task**

| Task | Raised | Title | Status | Depends on |
| --- | --- | --- | --- | --- |
| [[Task 254]] | 2026-12-13 | 建立排程工作：使用者閒置、額度夠時自動跑 recheck-skills | ✅ | — |
| [[Task 253]] | 2026-12-13 | 兩份 RSDC template 跟上 data-types.md 的「前一次執行的紀錄」例外 | ✅ | — |
| [[Task 252]] | 2026-12-13 | 用 imp-app 取代 imp-dodo-ctl：DodoCtl 交給 imp-app，舊 skill 封存 | ✅ | — |
| [[Task 251]] | 2026-12-19 | git 不追蹤 Structurizr local 寫的 workspace.json | ✅ | — |
| [[Task 250]] | 2026-12-16 | 修正 run_skill_checks.py 檢查 Forge 的 skill 時的 2 個 checker 缺陷 | ✅ | — |
| [[Task 249]] | 2026-12-15 | 處理 recheck-skills 2026-12-15 那一批 gen-skill、imp-app 與 asd-ste 的 finding | ⬜ | — |
| [[Task 248]] | 2026-12-14 | reduce-md 與 explain-findings 的 review server 都用 port 8793 | ⬜ | — |
| [[Task 247]] | 2026-12-14 | 封存 compile-skill 與 gen-rsdc-skill，取消 Task 72 | ✅ | — |
| [[Task 246]] | 2026-12-14 | task-band 支援 spike：footer 的 Spike 行顯示在 band 上 | ✅ | — |
| [[Task 245]] | 2026-12-14 | 6 份 RSDC 與標準文件跟上 data-types.md 並重記指紋 | ⬜ | — |
| [[Task 244]] | 2026-12-13 | 處理 check-skill 自我檢查 run 261213.104 的 recommendation 與幾個 checker defect | ⬜ | — |
| [[Task 243]] | 2026-12-13 | 取消 run step N：11 個 skill、SKILL-tmp.md、gen-skill 與 check-skill 的判準 | ✅ | [[Task 240]] ✅、[[Task 241]] ✅、[[Task 242]] ✅ |
| [[Task 242]] | 2026-12-13 | explain-findings 改成兩個指令：產生 review page，之後再讀回答 | ✅ | — |
| [[Task 241]] | 2026-12-13 | reduce-md 改成兩個指令：產生 review page，看過之後再刪行 | ✅ | — |
| [[Task 240]] | 2026-12-13 | asd-ste 改成兩個指令：產生草稿與 review page，看過之後再取代原檔 | ✅ | — |
| [[Task 239]] | 2026-12-13 | 評估支援 run step N 的長 skill 能否切成小 skill，目標是取消 run step N | ✅ | — |
| [[Task 238]] | 2026-12-13 | review page：「直接修正」的 entry 預設為套用 | ✅ | — |
| [[Task 237]] | 2026-12-13 | SKILL template 加通則：run record 寫出之後停下的 step，先以 save_step.py 加 --stopped 存檔 | ✅ | — |
| [[Task 236]] | 2026-12-13 | 處理 recheck-skills 第一次執行的 finding：build-bundle、asd-ste、reformat-md | ✅ | — |
| [[Task 235]] | 2026-12-19 | 把 chore write-task-knowledge 從一個 Forge 搬來，給每個 Forge 用 | ✅ | — |
| [[Task 234]] | 2026-12-17 | write-topic 接受 source: Task N，Source 寫成「Task N @ Forge 名稱」 | ✅ | — |
| [[Task 233]] | 2026-12-17 | task 的「不算知識」也每件事一個 `####` section | ✅ | — |
| [[Task 232]] | 2026-12-10 | explain-findings 加上選項：把要問使用者的問題做成可回答的 review page | ✅ | — |
| [[Task 231]] | 2026-12-11 | check_tasks 的 rule 28 允許子表「表 N.M」 | ✅ | — |
| [[Task 230]] | 2026-12-10 | check_tasks 的 rule 10 把表格裡別名連結的反斜線當成檔名 | ✅ | — |
| [[Task 229]] | 2026-12-10 | common 的 6 支 skill 測試在 Windows 上 FAIL | ✅ | — |
| [[Task 228]] | 2026-12-10 | 修 write-topic 的 test_gate.py：Windows 上路徑的斜線對不上 | ✅ | — |
| [[Task 227]] | 2026-12-10 | 更新 task 的「知識」格式：依 topic 分 section、sub item、steps 與 code block | ✅ | — |
| [[Task 226]] | 2026-12-07 | publish 的掃描加 secrets：用現成工具擋住明文密碼，不存密碼本身 | ✅ | — |
| [[Task 225]] | 2026-12-06 | imp-dodo-ctl：前置過時就擋下，沿 requires 往上查 | ✅ | — |
| [[Task 224]] | 2026-12-06 | AppDock 的 app 按鈕在新分頁開，同一個 app 重用同一個分頁 | ✅ | — |
| [[Task 223]] | 2026-12-06 | 修正 Task 207 試跑找到的 3 個 checker 缺陷 | ✅ | — |
| [[Task 222]] | 2026-12-05 | 修正 imp-dodo-ctl 在 check-skill run 261205.1 與 261205.2 的 RSDC finding | ⊘ | — |
| [[Task 221]] | 2026-12-04 | 修正 SKILL-tmp.md 與 README-tmp.md 的 2 個缺口：run record 的圖例與接續 run 的 run step N | ✅ | — |
| [[Task 220]] | 2026-12-04 | 建立 explain-findings skill：把找到的問題白話解釋，附上有格式的原文，產生 HTML | ✅ | — |
| [[Task 219]] | 2026-12-04 | imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run | ✅ | [[Task 218]] ✅ |
| [[Task 218]] | 2026-12-04 | imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來） | ✅ | — |
| [[Task 217]] | 2026-12-04 | CONFIGURATION 的名字改用檔名：評估後修改 | ✅ | — |
| [[Task 216]] | 2026-12-03 | 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | ✅ | — |
| [[Task 215]] | 2026-12-03 | AppDock 首頁有兩種模式：dock 表格與展開所有 dock 的 app | ✅ | — |
| [[Task 214]] | 2026-12-03 | 修正 check-skill 的 checker 缺陷、save_step.py 的 run 檢查，與 imp-app、c4 實跑找到的問題 | ✅ | — |
| [[Task 213]] | 2026-12-03 | 修正 imp-app 在 check-skill run 261203.1 與 Task 162.1 實跑的 finding | ✅ | — |
| [[Task 212]] | 2026-12-03 | 建立 build-bundle skill：把 workspace 做成 git bundle，publish 與 pull 的 chore 改用它 | ✅ | — |
| [[Task 211]] | 2026-12-03 | update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果 | ✅ | — |
| [[Task 210]] | 2026-12-03 | SkillsGestalt 搬出 Dropbox：bundle 備份改用 config.local.yaml 的 gestaltBundle | ✅ | — |
| [[Task 209]] | 2026-12-02 | 修 reduce-md 三個缺陷並放回它誤刪的規則 | ✅ | — |
| [[Task 208]] | 2026-12-02 | check_ste.py 不分詞性：只核可為形容詞的字當名詞用也 PASS | ✅ | — |
| [[Task 207]] | 2026-12-02 | 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | ✅ | — |
| [[Task 206]] | 2026-12-02 | 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | ✅ | — |
| [[Task 205]] | 2026-12-02 | 修正建 InvestTrade 時找到的兩個 Forge setup 缺陷：commit_own.py 不能做第一個 commit，Task-1-tmp.md 缺白話說明 | ✅ | — |
| [[Task 204]] | 2026-12-01 | 禁止同名的 skill 與 chore，並修正 spike-rules.md 的 spikesDir | ✅ | — |
| [[Task 203]] | 2026-12-01 | 縮短 AGENTS：照 Spike 261201.1 刪行與合併 | ✅ | — |
| [[Task 202]] | 2026-12-01 | 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 201]] | 2026-12-01 | 修正 gen-rsdc-skill 在 check-skill run 261201.2 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 200]] | 2026-12-01 | 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding | ✅ | [[Task 175]] ✅ |
| [[Task 199]] | 2026-12-01 | 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | ✅ | — |
| [[Task 198]] | 2026-12-01 | 把「問問題」的規則從 memory 移到 AGENTS | ✅ | — |
| [[Task 197]] | 2026-12-01 | 放回 reduce-md 誤刪的 imp-app Step 1 內容 | ✅ | — |
| [[Task 196]] | 2026-12-01 | 在 Windows 驗證 script 寫出 LF | ✅ | [[Task 187]] ✅ |
| [[Task 195]] | 2026-12-01 | noteDir：Forge 用 config 覆寫 write-note 與 write-note-new-files 的 daily note 目錄 | ✅ | — |
| [[Task 194]] | 2026-12-01 | hook 的規則 4 只查這次 stage 的 README，從 index 讀 | ✅ | — |
| [[Task 193]] | 2026-11-30 | Forge 用 archiveDirs 宣告封存資料夾，hook 規則 13、14、15 不檢查 | ✅ | — |
| [[Task 192]] | 2026-11-30 | write-note 的例子拿掉一位同事的名字 | ✅ | — |
| [[Task 191]] | 2026-11-30 | hook 的測試太慢：commit 改到 hooks.py 時要等好幾分鐘 | ✅ | — |
| [[Task 190]] | 2026-11-30 | task 的第五種狀態：⏸ 等待中，用在只等別人的 task | ✅ | — |
| [[Task 189]] | 2026-11-30 | hooks 規則 1：tasksDir 在 repository 外的 Forge 也能用 task N: commit | ✅ | — |
| [[Task 188]] | 2026-11-30 | 每個 task 都要有白話說明：把一個 Forge 的規則改成所有 agency 共用 | ✅ | — |
| [[Task 187]] | 2026-11-30 | 統一 workspace 的換行：存檔與 script 寫檔都用 LF | ✅ | — |
| [[Task 186]] | 2026-11-30 | reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句 | ✅ | — |
| [[Task 185]] | 2026-11-30 | hooks.py 在 Windows 讀不出檢查程式的 UTF-8 輸出 | ✅ | — |
| [[Task 184]] | 2026-11-30 | 修正 Task 181 的試跑與 check-skill 找到的既有問題 | ✅ | — |
| [[Task 183]] | 2026-11-29 | AGENTS 的兩處不清楚：發佈的 commit 與新的 skill | ✅ | — |
| [[Task 182]] | 2026-11-29 | reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | ✅ | — |
| [[Task 181]] | 2026-11-29 | 用 script 找 skill 與 chore 的位置 | ✅ | — |
| [[Task 180]] | 2026-11-29 | 縮短 AGENTS：刪掉別處已說的行 | ✅ | — |
| [[Task 179]] | 2026-11-29 | spike 拿掉四個欄位與 check_spikes.py | ✅ | — |
| [[Task 178]] | 2026-11-29 | 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N | ✅ | — |
| [[Task 177]] | 2026-11-28 | AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | ✅ | — |
| [[Task 176]] | 2026-11-28 | hook 的規則 1 接受 agencies 的 chore，pull-forge 的 template 寫 step | ✅ | — |
| [[Task 175]] | 2026-11-27 | 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | ✅ | — |
| [[Task 174]] | 2026-11-27 | 釐清 imp-app run 261127.1 記下的 10 個不清楚之處 | ✅ | — |
| [[Task 173]] | 2026-11-27 | 釐清 imp-app run 261126.2 記下的 16 個不清楚之處 | ✅ | — |
| [[Task 172]] | 2026-11-26 | 修正 check-skill run 261126.6 在 check-skill 找到的 8 個問題 | ✅ | — |
| [[Task 171]] | 2026-11-26 | check-skill 加上比對 step 指示與 script 行為的 criterion | ✅ | — |
| [[Task 170]] | 2026-11-26 | 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題 | ✅ | — |
| [[Task 169]] | 2026-11-26 | 檢討 run record 的欄位，每一步的時間拿掉或由 script 記 | ✅ | — |
| [[Task 168]] | 2026-11-26 | check_parity.py 比對中文版的技術用字與英文版的 Technical words | ✅ | — |
| [[Task 167]] | 2026-11-26 | 釐清 imp-app run 261126.1 記下的 18 個不清楚之處 | ✅ | — |
| [[Task 166]] | 2026-11-25 | 每個 Forge 都有 install-forge、publish-forge、pull-forge 三個 chore | ✅ | — |
| [[Task 165]] | 2026-11-24 | wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | ✅ | — |
| ├─ [[Task 165.1]] | 2026-11-24 | 每個 workspace 都是 vault，skill 的 Obsidian 連結以 workspace 為 vault | ✅ | — |
| ├─ [[Task 165.2]] | 2026-11-24 | 加 reportDir，MD report 與 Skills Dashboard 放進 workspace | ✅ | [[Task 165.1]] ✅ |
| └─ [[Task 165.3]] | 2026-11-24 | 加 llmWikiDir，知識庫的 skill 寫進外部的匯集 vault | ✅ | [[Task 165.1]] ✅ |
| [[Task 164]] | 2026-11-21 | 用 setup_forge.py 建立 Forge | ✅ | — |
| [[Task 163]] | 2026-11-21 | 把 gen-imp-app 移到 archived | ✅ | — |
| [[Task 162]] | 2026-11-21 | imp-app 拿掉 MD report，歷史合併進 History.md | ✅ | — |
| └─ [[Task 162.1]] | 2026-11-29 | imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | ✅ | [[Task 162]] ✅ |
| [[Task 161]] | 2026-11-20 | 評估把 RSDC 的兩份 template 與填好的 RSDC 改成 STE | ✅ | — |
| ├─ [[Task 161.1]] | 2026-11-21 | check_ste.py 認得 RSDC 的 Terminology | ✅ | — |
| ├─ [[Task 161.2]] | 2026-11-21 | RSDC-Standard 加上「RSDC 用 STE 寫」，check-rsdc 檢查它 | ✅ | [[Task 161.1]] ✅ |
| ├─ [[Task 161.3]] | 2026-11-21 | RSDC-App-tmp 與 RSDC-Skill-System-tmp 改成 STE | ✅ | [[Task 161.1]] ✅ |
| ├─ [[Task 161.4]] | 2026-11-21 | gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | ✅ | [[Task 161.2]] ✅、[[Task 161.3]] ✅ |
| ├─ [[Task 161.5]] | 2026-11-21 | SkillsGestalt 的 4 份 RSDC 改成 STE | ✅ | [[Task 161.4]] ✅ |
| └─ [[Task 161.6]] | 2026-11-26 | 整理各 STE 檔的 Technical words 與 ste-custom | ✅ | [[Task 161.3]] ✅ |
| [[Task 160]] | 2026-11-20 | 設計每天整理 LINE 聊天記錄的流程 | ✅ | — |
| [[Task 159]] | 2026-11-20 | 釐清 imp-app run 261120.1 記下的 7 個不清楚之處 | ✅ | — |
| [[Task 158]] | 2026-11-20 | 盤點規則，評估改成 deterministic check 與省 token | ✅ | — |
| ├─ [[Task 158.1]] | 2026-11-27 | check_change_tree.py 比對 README 的相依樹 | ✅ | — |
| ├─ [[Task 158.2]] | 2026-11-27 | scan_skill.py 加檢查，去掉重述與重複的規則 | ✅ | — |
| ├─ [[Task 158.3]] | 2026-11-27 | 各 skill 的 Step 0 script 擋錯的輸入 | ✅ | — |
| ├─ [[Task 158.4]] | 2026-11-27 | check_tasks.py 加檢查 | ✅ | — |
| ├─ [[Task 158.5]] | 2026-11-27 | run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | ✅ | [[Task 158.1]] ✅ |
| ├─ [[Task 158.6]] | 2026-11-27 | git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | ✅ | — |
| ├─ [[Task 158.7]] | 2026-11-27 | check_rsdc.py 加檢查 | ✅ | — |
| ├─ [[Task 158.8]] | 2026-11-27 | chinese 與 keep-English 的檢查 | ✅ | — |
| ├─ [[Task 158.9]] | 2026-11-27 | run record 的共用 script | ✅ | — |
| ├─ [[Task 158.10]] | 2026-11-27 | md-style 的檢查 | ✅ | — |
| ├─ [[Task 158.11]] | 2026-11-27 | 把譯成中文的 rule doc 改成英文 | ✅ | — |
| ├─ [[Task 158.12]] | 2026-11-27 | 縮短 task-rules.md：程式已擋的規則只留在 rule doc | ✅ | — |
| ├─ [[Task 158.13]] | 2026-11-28 | 整理 rule script 與 rule doc 的呼叫時機 | ✅ | [[Task 158.5]] ✅ |
| ├─ [[Task 158.14]] | 2026-11-28 | check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | ✅ | — |
| ├─ [[Task 158.15]] | 2026-11-28 | hook 擋下沒有 chinese run record 的 twin 變更 | ✅ | — |
| ├─ [[Task 158.16]] | 2026-11-28 | imp-app 的 lifecycle record 與 {K} 編號由 script 寫 | ✅ | — |
| ├─ [[Task 158.17]] | 2026-11-29 | 縮短 md：script 已做的規則只留一行 | ✅ | — |
| ├─ [[Task 158.18]] | 2026-11-29 | commit 前不 commit 就跑 hook 的檢查 | ✅ | — |
| └─ [[Task 158.19]] | 2026-11-29 | check_change_tree.py 認得帶括號說明的根 | ✅ | — |
| [[Task 157]] | 2026-11-20 | skill 的 README 開頭加上概述 | ✅ | — |
| [[Task 156]] | 2026-11-20 | check-skill 比對 MUST FOLLOW 與 Workflow 開頭跟 step 的動作 | ✅ | — |
| [[Task 155]] | 2026-11-20 | 摘要表的「尚未完成的」也列出近兩天完成的 task | ✅ | [[Task 154]] ✅ |
| [[Task 154]] | 2026-11-19 | task 檔的清單改用 ⬜ 與 ✅，不用 [ ] 與 [x] | ✅ | [[Task 150.2]] ✅ |
| [[Task 153]] | 2026-11-19 | imp-app 的 MUST FOLLOW 與 step 不一致的兩處 | ✅ | — |
| [[Task 152]] | 2026-11-19 | scan_skill.py 比對 Dataflow 的 step 時解開 mermaid 標籤的 HTML entity | ✅ | — |
| [[Task 151]] | 2026-11-19 | check-skill 的 review page 加「白話解釋」按鈕 | ✅ | — |
| [[Task 150]] | 2026-11-19 | 評估把已完成的舊格式 task 轉成 Task-tmp.md 格式的轉換 script | ✅ | — |
| ├─ [[Task 150.1]] | 2026-11-19 | 補已完成 task 的結論與 Goal | ✅ | [[Task 150]] ✅ |
| └─ [[Task 150.2]] | 2026-11-19 | 補已完成 task 的日誌狀態、topic、Step N 與決定 | ✅ | [[Task 150.1]] ✅ |
| [[Task 149]] | 2026-11-19 | 拿掉 write-note 與 write-note-new-files 的 tag 功能 | ✅ | — |
| [[Task 148]] | 2026-11-19 | 把 5 個 tag skill 搬到 skill-groups/archived | ✅ | — |
| [[Task 147]] | 2026-11-19 | 修正 check_tasks.py 在 vault 外掃描整個硬碟時的 PermissionError | ✅ | — |
| [[Task 146]] | 2026-11-19 | check_rsdc.py 的 C4 export 改寫進 Working Dir | ✅ | — |
| [[Task 145]] | 2026-11-19 | 修正 check-skill run 261118.20 找到的 7 個 checker 缺陷 | ✅ | — |
| [[Task 144]] | 2026-11-19 | 用 check-md-deps 重記 common 裡 stale 的相依記錄 | ⊘ | — |
| [[Task 143]] | 2026-11-18 | 決定 skill README 的 Dataflow 怎麼寫，並檢查 README-tmp | ✅ | [[Task 132]] ✅ |
| [[Task 142]] | 2026-11-18 | task-summary 分成進行中、尚未開始與所有 task 三張表 | ✅ | — |
| [[Task 141]] | 2026-11-18 | 決定 mermaid-view mod 的去留與 source 的位置 | ✅ | — |
| [[Task 140]] | 2026-11-18 | 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | ✅ | [[Task 132.9]] ✅、[[Task 217]] ✅ |
| [[Task 139]] | 2026-11-18 | check-skill 找出跨 skill 的 term 撞名 | ✅ | — |
| [[Task 138]] | 2026-11-18 | 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷 | ✅ | — |
| [[Task 137]] | 2026-11-17 | check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | ✅ | [[Task 132.2]] ✅ |
| [[Task 136]] | 2026-11-17 | 探討 imp-app update 改成先改 code、再改 RSDC 與相關文件 | ✅ | [[Task 132.4]] ✅ |
| └─ [[Task 136.1]] | 2026-11-18 | imp-app 加 doc 指令，update 改成只改程式 | ✅ | — |
| [[Task 135]] | 2026-11-15 | 修正第二次沙盒測試看到的 gen-skill 與 template 問題 | ✅ | — |
| [[Task 134]] | 2026-11-15 | 修正 forge-setup.md 的 4 個問題 | ✅ | — |
| [[Task 133]] | 2026-11-15 | keep-English list 的 glossary 加上「字彙表」 | ✅ | — |
| [[Task 132]] | 2026-11-15 | RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app | ✅ | — |
| ├─ [[Task 132.1]] | 2026-11-16 | RSDC 的 2.3 改用 System Context 與讀寫表，第 3 章用 Containers、Components 與 dynamic view | ✅ | — |
| ├─ [[Task 132.2]] | 2026-11-16 | check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | ✅ | [[Task 132.1]] ✅、[[Task 132.6]] ✅、[[Task 132.7]] ✅ |
| ├─ [[Task 132.3]] | 2026-11-16 | c4 改成只讀 app | ✅ | — |
| ├─ [[Task 132.4]] | 2026-11-16 | gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app} | ✅ | [[Task 132.1]] ✅、[[Task 132.3]] ✅、[[Task 132.6]] ✅、[[Task 132.7]] ✅ |
| ├─ [[Task 132.5]] | 2026-11-16 | 舊格式的 RSDC 改成新格式 | ✅ | [[Task 132.2]] ✅、[[Task 132.4]] ✅、[[Task 132.11]] ✅ |
| ├─ [[Task 132.6]] | 2026-11-16 | System Context 自成 2.3，第 2 章從 Dataflow 起重新編號 | ✅ | [[Task 132.1]] ✅ |
| ├─ [[Task 132.7]] | 2026-11-16 | RSDC 的 Dataflow 不再引用 DFD | ✅ | [[Task 132.6]] ✅ |
| ├─ [[Task 132.8]] | 2026-11-16 | check-rsdc 以檔案路徑比對 RSDC 與 workspace.dsl | ✅ | [[Task 132.2]] ✅、[[Task 132.3]] ✅ |
| ├─ [[Task 132.9]] | 2026-11-17 | check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md | ✅ | [[Task 132.7]] ✅ |
| ├─ [[Task 132.10]] | 2026-11-17 | check-rsdc 比對 workspace.dsl 的關係、record 的 writer 與嵌入的圖 | ✅ | [[Task 132.8]] ✅ |
| └─ [[Task 132.11]] | 2026-11-18 | c4 畫單一檔的 component，並可指定 C4 Dir | ✅ | — |
| [[Task 131]] | 2026-11-15 | 修正 asd-ste 的 description 長度與 depends_on.py 的記錄 | ✅ | — |
| [[Task 130]] | 2026-11-15 | template twin 的「識別碼」改回 identifier | ✅ | — |
| [[Task 129]] | 2026-11-15 | 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷 | ✅ | [[Task 127]] ✅ |
| [[Task 128]] | 2026-11-15 | 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | ✅ | — |
| [[Task 127]] | 2026-11-15 | 給 check-skill 一個審核頁，在頁面上選要套用的 item | ✅ | [[Task 124]] ✅ |
| [[Task 126]] | 2026-11-15 | 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖 | ✅ | — |
| [[Task 125]] | 2026-11-15 | 給 check-rsdc 一個審核頁，在頁面上選要套用的 item | ✅ | — |
| [[Task 124]] | 2026-11-15 | 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | ✅ | — |
| [[Task 123]] | 2026-11-15 | 改寫 STE 檔裡的 reader | ✅ | — |
| [[Task 122]] | 2026-11-14 | 修正 check-skill run 261114.2 找到的 2 個 checker 缺陷 | ✅ | — |
| [[Task 121]] | 2026-11-14 | 寫清楚 asd-ste 審閱頁面上 review status 的意思 | ✅ | — |
| [[Task 120]] | 2026-11-14 | 修正 check-skill run 261114.1 找到的 4 個 checker 缺陷 | ✅ | — |
| [[Task 119]] | 2026-11-14 | 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC | ✅ | — |
| [[Task 118]] | 2026-11-14 | 修正 check-skill run 261113.4 找到的 2 個 checker 缺陷 | ✅ | — |
| [[Task 117]] | 2026-11-13 | 修正 check-skill run 261113.3 找到的 3 個 checker 缺陷 | ✅ | — |
| [[Task 116]] | 2026-11-13 | 修正 check-skill 重新檢查時找到的 10 個 checker 缺陷 | ✅ | — |
| [[Task 115]] | 2026-11-13 | 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | ✅ | — |
| [[Task 114]] | 2026-11-12 | 處理 check-skill 兩次檢查剩下的 finding 與 checker 缺陷，並重新檢查 | ✅ | — |
| [[Task 113]] | 2026-11-13 | AGENTS-tmp.md 的指令能直接跑，找 skill 與載入的 token 變少 | ✅ | — |
| [[Task 112]] | 2026-11-13 | AGENTS.shared.md 裡通用的規則搬到 AGENTS-tmp.md | ✅ | [[Task 111]] ✅ |
| [[Task 111]] | 2026-11-13 | work branch 寫在 config.shared.yaml 與 config.local.yaml | ✅ | [[Task 110]] ✅ |
| [[Task 110]] | 2026-11-13 | config-tmp.yaml 與 AGENTS-local.md 改成 .shared. 的名稱 | ✅ | [[Task 108]] ✅、[[Task 109]] ✅ |
| [[Task 109]] | 2026-11-13 | SkillsGestalt 的 config.example.yaml 改為 config-tmp.yaml | ✅ | [[Task 108]] ✅ |
| [[Task 108]] | 2026-11-13 | 用 config-tmp.yaml 與 config.local.yaml 產生 config.yaml | ✅ | — |
| [[Task 107]] | 2026-11-13 | commit 訊息不加 Co-Authored-By | ✅ | — |
| [[Task 106]] | 2026-11-13 | publish-gestalt 第 4 步拿掉 --co-author | ✅ | — |
| [[Task 105]] | 2026-11-13 | clone-gestalt 加上 core.autocrlf=false | ✅ | — |
| [[Task 104]] | 2026-11-13 | 整理在新電腦上安裝 SkillsGestalt 的做法 | ✅ | — |
| [[Task 103]] | 2026-11-12 | 加 skill 與 chore clean-checkpoints：checkpoints\ 太大時列出舊的項目，確認後清掉 | ✅ | — |
| [[Task 102]] | 2026-11-10 | publish_snapshot.py 改成可以設定，讓 Forge 也能照 publish-gestalt、pull-gestalt 發佈快照 | ✅ | — |
| [[Task 101]] | 2026-11-10 | 讓 Dropbox 不同步 SkillsGestalt 的 .git | ✅ | — |
| [[Task 100]] | 2026-11-05 | 決定 skill 執行中的資料該寫進 checkpoints 還是 temp | ✅ | — |
| ├─ [[Task 100.1]] | 2026-11-06 | 把很少用的 skill 搬到 skill-groups/archived | ✅ | — |
| ├─ [[Task 100.2]] | 2026-11-06 | 寫 run-data-rules.md，取代 scratch-rules 與 report-yaml-rules | ✅ | — |
| ├─ [[Task 100.3]] | 2026-11-06 | template 與 gen-skill、check-skill 照 run-data-rules 改 | ✅ | [[Task 100.2]] ✅ |
| ├─ [[Task 100.4]] | 2026-11-06 | 各個 skill 照 run-data-rules 改 | ✅ | [[Task 100.2]] ✅、[[Task 100.3]] ✅ |
| ├─ [[Task 100.5]] | 2026-11-06 | 檢查 Task 100 是否完成 | ✅ | [[Task 100.2]] ✅、[[Task 100.3]] ✅、[[Task 100.4]] ✅、[[Task 100.6]] ✅ |
| ├─ [[Task 100.6]] | 2026-11-06 | 其餘 9 個 skill 補上 process record | ✅ | [[Task 100.4]] ✅ |
| ├─ [[Task 100.7]] | 2026-11-06 | 各 skill 的 CONFIGURATION 分成兩類，MD report 的 Checkpoint 欄改名為 Run record | ✅ | — |
| ├─ [[Task 100.8]] | 2026-11-06 | CONFIGURATION 的輸入與工具要不要有自己的一組 | ✅ | — |
| ├─ [[Task 100.9]] | 2026-11-06 | write-note 系列不寫暫存檔，MUST FOLLOW 卻提到 scratch files | ✅ | — |
| ├─ [[Task 100.10]] | 2026-11-06 | set-tag-status 與 check-wiki-doc 在 CONFIGURATION 多列的輸出 | ✅ | — |
| ├─ [[Task 100.11]] | 2026-11-06 | Scratch files 改成 Temp Dir，working data 在中文版保留英文 | ✅ | — |
| └─ [[Task 100.12]] | 2026-11-06 | Temp Dir 與 Checkpoint Dir 合稱 Working Dir，一個 skill 選一個 | ✅ | [[Task 100.11]] ✅ |
| [[Task 99]] | 2026-11-02 | 評估 Claude Code 直接讀 AGENTS.md 之後是否還需要 CLAUDE.md | ✅ | — |
| [[Task 98]] | 2026-11-02 | 修正 imp-home seed 的三個缺陷 | ✅ | — |
| [[Task 97]] | 2026-11-02 | 讓 SkillsGestalt 同時適用於 VS Code Copilot 與 Claude Code | ✅ | — |
| ├─ [[Task 97.1]] | 2026-11-02 | 實測 agent 照 AGENTS.md 找到 skill-groups 的 skill | ✅ | [[Task 97.2]] ✅、[[Task 97.7]] ✅ |
| ├─ [[Task 97.2]] | 2026-11-02 | 規則改寫在 AGENTS.md，CLAUDE.md 只引用它 | ✅ | — |
| ├─ [[Task 97.3]] | 2026-11-02 | skill 只寫動作，不寫某個 agent 才有的工具名稱 | ✅ | — |
| ├─ [[Task 97.4]] | 2026-11-02 | 建 plugin marketplace：gestalt 與 gestalt-ext 兩個 plugin | ⊘ | [[Task 97.1]] ✅ |
| ├─ [[Task 97.5]] | 2026-11-02 | 三個 chore 的做法改成 gestalt 的 skill，並以 hook 提醒 | ⊘ | [[Task 97.4]] ⊘ |
| ├─ [[Task 97.6]] | 2026-11-02 | mermaid-view 的 mod 搬進 repo，成為 marketplace 的 plugin | ⊘ | [[Task 97.4]] ⊘ |
| └─ [[Task 97.7]] | 2026-11-02 | 把 .github 改名為 skill-groups | ✅ | — |
| [[Task 96]] | 2026-11-02 | Forge 必須有 .venv，skill 以 .venv 的 Python 執行 script | ✅ | — |
| [[Task 95]] | 2026-11-02 | SkillsGestalt 的 .venv，以及修正 check-skill 對 asd-ste 報的 5.1 與 6.1 | ✅ | — |
| [[Task 94]] | 2026-11-01 | 為 asd-ste 的對照頁寫 RSDC | ✅ | — |
| [[Task 93]] | 2026-11-01 | 縮短超過 1024 字元的 skill description，並寫出 asd-ste 的 Step 6 會啟動審核伺服器 | ✅ | — |
| [[Task 92]] | 2026-10-31 | 同一天再發佈時，保留較早的歷史 | ✅ | — |
| [[Task 91]] | 2026-10-31 | chore publish-github 改名為 publish-gestalt | ✅ | — |
| [[Task 90]] | 2026-10-31 | 快照的作者與 committer 由 publish_snapshot.py 指定 | ✅ | [[Task 89]] ✅ |
| [[Task 89]] | 2026-10-31 | 設計 chore pull-gestalt：把 GitHub 上的新快照拿進 m1 | ✅ | — |
| [[Task 88]] | 2026-10-31 | 讓別的 agency 能自己接上 SkillsGestalt | ✅ | — |
| ├─ [[Task 88.1]] | 2026-10-31 | Forge 用的 config.yaml template | ✅ | — |
| ├─ [[Task 88.2]] | 2026-10-31 | 接上 SkillsGestalt 的指南 forge-setup.md | ✅ | [[Task 88.1]] ✅ |
| └─ [[Task 88.3]] | 2026-10-31 | 改了會影響 Forge 的東西時怎麼通知 | ✅ | — |
| [[Task 87]] | 2026-10-30 | chore 不放自己的程式，只呼叫 skill group 裡的 | ✅ | [[Task 86]] ✅ |
| [[Task 86]] | 2026-10-30 | chore 改用名稱，不用編號，和 skill 一樣 | ✅ | [[Task 85]] ✅ |
| [[Task 85]] | 2026-10-30 | 讓 Forge 像使用 skill 一樣使用本 agency 的 chore，以 {agencies.X} 定位 | ✅ | — |
| [[Task 84]] | 2026-10-30 | 由 CLAUDE-tmp.md 與 CLAUDE-local.md 產生 CLAUDE.md | ✅ | [[Task 82]] ✅、[[Task 83]] ✅ |
| [[Task 83]] | 2026-10-30 | CLAUDE.md 裡 common 的路徑要和 config.yaml 一致 | ✅ | [[Task 82]] ✅ |
| [[Task 82]] | 2026-10-30 | 把每個 agency 共通的 CLAUDE.md 規則抽成 common 的一份 rule doc | ✅ | — |
| [[Task 81]] | 2026-10-30 | glossary：Agency、Gestalt 與 Forge | ✅ | — |
| [[Task 80]] | 2026-10-30 | 根目錄的 CLAUDE.md 改寫成英文 | ✅ | — |
| [[Task 79]] | 2026-10-30 | 本機分支改名：master 改為 m1，public 改為 main | ✅ | — |
| [[Task 78]] | 2026-10-30 | 把 SkillsGestalt 公開到 GitHub，排除 checkpoints 與公司內部資訊 | ✅ | — |
| [[Task 77]] | 2026-10-20 | 拆出 SKILL-Compile.md，並替 compile-skill 寫 README | ✅ | — |
| [[Task 76]] | 2026-10-20 | skill-writing.md 加一條規則：skill 執行的程式不呼叫 LLM | ✅ | — |
| [[Task 75]] | 2026-10-20 | 讓 check_rsdc.py 與 depends_on.py 分辨範例引用 | ✅ | — |
| [[Task 74]] | 2026-10-20 | 修正 compile-skill 兩支 script 的三個缺陷 | ✅ | — |
| [[Task 73]] | 2026-10-20 | 照 keep-English 稽核改中文版的譯法：261116 版 | ✅ | — |
| [[Task 72]] | 2026-10-04 | 建 Agentic Panel | ⊘ | — |
| [[Task 71]] | 2026-10-20 | 把 skill 目錄下的 Tasks.md 交給 tasks 管理 | ✅ | — |
| [[Task 70]] | 2026-10-19 | SKILL.md 的共用句子換成 STE template 的寫法 | ✅ | — |
| [[Task 69]] | 2026-10-19 | 盤點 task 檔裡其他 keep-English 譯法，決定 check_tasks.py 要不要掃描 | ✅ | — |
| [[Task 68]] | 2026-10-19 | 把 task 檔裡的「配對行」改成 pairing line | ✅ | — |
| [[Task 67]] | 2026-10-19 | draft.py replace 把中文版的 pairing line 指回原檔 | ✅ | — |
| [[Task 66]] | 2026-10-19 | README 的共用句子換成 STE template 的寫法 | ✅ | — |
| [[Task 65]] | 2026-10-18 | 檢查 README-tmp 的 Dataflow | ⊘ | [[Task 32.10]] ✅、[[Task 143]] ✅ |
| [[Task 64]] | 2026-10-18 | gen-skill 抄 template 時，不帶 STE 檔頭 | ✅ | — |
| [[Task 63]] | 2026-10-18 | 決定 task、chore 等新詞是否加進 keep-English list | ✅ | — |
| [[Task 62]] | 2026-10-18 | 讓每個 workspace 有自己的 task 與 chore | ✅ | — |
| ├─ [[Task 62.1]] | 2026-10-18 | task 與 chore 的規則搬進 common | ✅ | — |
| ├─ [[Task 62.2]] | 2026-10-18 | 檢查 script 允許空號，只掃 git 追蹤的檔 | ✅ | — |
| ├─ [[Task 62.3]] | 2026-10-18 | 建立 InvestForge 的 task 與 chore | ✅ | [[Task 62.1]] ✅ |
| ├─ [[Task 62.4]] | 2026-10-18 | 搬走 InvestForge 的 9 個 task，Task 18 只留這裡的 3 份 | ✅ | [[Task 62.2]] ✅、[[Task 62.3]] ✅ |
| ├─ [[Task 62.5]] | 2026-10-18 | 拆開 Task 32、38、54、55 與 Chore 2 | ✅ | [[Task 62.3]] ✅ |
| ├─ [[Task 62.6]] | 2026-10-18 | SkillsGestalt 自己的 config.yaml | ✅ | — |
| └─ [[Task 62.7]] | 2026-10-18 | asd-ste 的 Step 7 只重記本 workspace 的依賴方 | ✅ | [[Task 62.5]] ✅ |
| [[Task 61]] | 2026-10-18 | 規則只寫一次：找出定規則的 md 之間重複的規則 | ✅ | — |
| [[Task 60]] | 2026-10-18 | 修正 Home-RSDC 的 fenced blocks FAIL：換行改成 LF，check_rsdc 報出換行不同 | ✅ | — |
| [[Task 59]] | 2026-10-18 | 把 app 加進 tw-keep-english，imp-home 中文版的「應用」改成 app | ✅ | — |
| [[Task 58]] | 2026-10-18 | md-style 加一條規則：文件不寫自己的來歷 | ✅ | — |
| [[Task 57]] | 2026-10-18 | 擴充 Chore 1：列出已是核准詞的技術用字，並在拼法清單改了之後重查 | ⬜ | — |
| [[Task 56]] | 2026-10-18 | 建立 md 巡檢的 chore：md-style 與重複的規則 | ⬜ | — |
| [[Task 55]] | 2026-10-18 | 建立依賴巡檢的 chore：定期找出檔頭紀錄 stale 的文件 | ⬜ | — |
| [[Task 54]] | 2026-10-18 | 建立 chore recheck-skills：定期以 check-skill 檢查每個 skill | ✅ | [[Task 165.2]] ✅ |
| [[Task 53]] | 2026-10-18 | 建立 chore：會重複做的例行工作 | ✅ | — |
| [[Task 52]] | 2026-10-18 | ste-custom 一天改好幾次時，集中一次重記 | ✅ | — |
| [[Task 51]] | 2026-10-18 | 把 update 收進專案核准詞，STE 檔不再把它列為技術用字 | ✅ | — |
| [[Task 50]] | 2026-10-17 | 讓 ste-custom.md 分成 Words 與 Rules，加上第一條專案規則：不用雙重否定 | ✅ | — |
| [[Task 49]] | 2026-10-17 | 把 false 與 false alarm 收進專案核准詞 | ✅ | — |
| [[Task 48]] | 2026-10-16 | 把中文版裡指 term 的「術語」改成 term | ✅ | — |
| [[Task 47]] | 2026-10-16 | 把 phrase 收進專案核准詞，STE 檔不再把它列為技術用字 | ✅ | — |
| [[Task 46]] | 2026-10-16 | 把 RSDC 的 Terms 改名為 Terminology | ✅ | — |
| [[Task 45]] | 2026-10-16 | 把文件的版本寫進 header quote，讓工具讀它 | ✅ | — |
| [[Task 44]] | 2026-10-16 | 把 rule 收進專案核准詞，STE 檔不再把它列為技術用字 | ✅ | — |
| [[Task 43]] | 2026-10-14 | 把 technical term 改稱 term（術語），STE customization 改稱 project-approved word（專案核准詞） | ✅ | — |
| [[Task 42]] | 2026-10-14 | 讓 reformat_md.py 斷句時不把 inline code 誤當成數學式 | ✅ | — |
| [[Task 41]] | 2026-10-14 | 讓 check_ste.py 提醒字典不核准的技術用字 | ✅ | — |
| └─ [[Task 41.1]] | 2026-11-01 | 處理現有 STE 檔裡字典不核准的技術用字與標題字 | ✅ | — |
| [[Task 40]] | 2026-10-13 | 更新 asd-ste 的對照頁 | ✅ | — |
| [[Task 39]] | 2026-10-13 | 讓 asd-ste 產生 STE 草稿的對照頁 | ✅ | — |
| [[Task 38]] | 2026-10-13 | 為英文文件訂下美式拼法的規則與檢查 | ✅ | — |
| [[Task 36]] | 2026-10-13 | 讓 reformat_md.py 在直引號內不斷句，並認得以 ⌘ 或小寫名稱開頭的句子 | ✅ | — |
| [[Task 35]] | 2026-10-12 | 為 asd-ste 加上自訂核准字的 customization 檔 | ✅ | — |
| [[Task 34]] | 2026-10-12 | 為 .github/common 中沒有中文版的 4 份原檔執行 /chinese | ✅ | [[Task 33]] ✅ |
| [[Task 33]] | 2026-10-12 | 從所有原檔拿掉指向中文版的那一句 | ✅ | — |
| [[Task 32]] | 2026-10-12 | 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | ✅ | [[Task 31]] ✅、[[Task 38]] ✅、[[Task 39]] ✅ |
| ├─ [[Task 32.1]] | 2026-10-12 | DFD | ✅ | — |
| ├─ [[Task 32.2]] | 2026-10-12 | RSDC-Standard | ✅ | — |
| ├─ [[Task 32.3]] | 2026-10-12 | tw-keep-english | ✅ | — |
| ├─ [[Task 32.4]] | 2026-10-12 | md-style | ✅ | — |
| ├─ [[Task 32.5]] | 2026-10-12 | report-md-rules | ✅ | — |
| ├─ [[Task 32.6]] | 2026-10-12 | report-yaml-rules | ✅ | — |
| ├─ [[Task 32.7]] | 2026-10-12 | scratch-rules | ✅ | — |
| ├─ [[Task 32.8]] | 2026-10-12 | skill-writing | ✅ | — |
| ├─ [[Task 32.9]] | 2026-10-12 | tools | ✅ | — |
| ├─ [[Task 32.10]] | 2026-10-12 | README-tmp | ✅ | [[Task 64]] ✅ |
| └─ [[Task 32.11]] | 2026-10-12 | SKILL-tmp | ✅ | [[Task 64]] ✅、[[Task 67]] ✅ |
| [[Task 31]] | 2026-10-12 | 交給 asd-ste 為 .github/common 的 references、rules、templates 產生 STE 草稿 | ✅ | [[Task 33]] ✅、[[Task 34]] ✅、[[Task 35]] ✅ |
| [[Task 27]] | 2026-10-12 | 確認在桌面版刪除 session 時是否會觸發 SessionEnd hook | ✅ | — |
| [[Task 26]] | 2026-10-12 | 決定 ASD-STE100 規格的 PDF 是否留在 git 中 | ✅ | — |
| [[Task 25]] | 2026-10-12 | 舊檔中的 `___PLACEHOLDER___` 一律視為錯誤 | ✅ | [[Task 15]] ✅ |
| [[Task 24]] | 2026-10-11 | 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | ✅ | [[Task 22]] ✅、[[Task 32]] ✅ |
| [[Task 23]] | 2026-10-11 | 建立 asd-ste skill：把 Markdown 改寫成 ASD-STE100 STE | ✅ | — |
| [[Task 22]] | 2026-10-11 | 讓 gen-skill、check-skill 與 SKILL template 跟上 README.md 的拆分 | ✅ | [[Task 20]] ✅ |
| [[Task 21]] | 2026-10-11 | 把 SKILL.md 中執行時用不到的內容移到 README.md | ✅ | — |
| [[Task 20]] | 2026-10-11 | 為 skill 建立 README.md：Dependency，以及 SKILL.md 執行時用不到的內容 | ✅ | — |
| [[Task 19]] | 2026-10-11 | 決定 md 檔是否採用每個句子一行的寫法 | ✅ | — |
| [[Task 18]] | 2026-10-10 | 讓已寫好的 RSDC 跟上對齊後的 template | ✅ | [[Task 12]] ✅、[[Task 10]] ✅、[[Task 33]] ✅ |
| ├─ [[Task 18.2]] | 2026-10-10 | SkillCompiler-RSDC | ✅ | — |
| ├─ [[Task 18.7]] | 2026-10-10 | Home-RSDC（imp-home 的 seed） | ✅ | — |
| └─ [[Task 18.8]] | 2026-10-10 | MermaidView-RSDC | ✅ | — |
| [[Task 17]] | 2026-10-10 | 讓 gen-rsdc-app 與 imp-app 跟上對齊後的 App template | ✅ | [[Task 12]] ✅ |
| [[Task 16]] | 2026-10-10 | 讓 compile-skill 與 gen-skill 處理檔頭引用區的依賴格式 | ✅ | [[Task 13]] ✅ |
| [[Task 15]] | 2026-10-10 | 把其餘 template 與 skill 的 placeholder 改成大括號寫法 | ✅ | — |
| [[Task 14]] | 2026-10-10 | 將 imp-app 的 reverse 抽成 gen-rsdc-code skill，由 imp-app reverse 呼叫 | ✅ | [[Task 10]] ✅、[[Task 12]] ✅、[[Task 17]] ✅ |
| [[Task 13]] | 2026-10-10 | 讓其他 skill 處理檔頭引用區的依賴格式 | ✅ | — |
| [[Task 12]] | 2026-10-10 | 對齊 RSDC-App-tmp 與 RSDC-Skill-System-tmp 兩份 template 的格式與內容 | ✅ | — |
| [[Task 11]] | 2026-10-10 | 統一六份 twin 中被 keep-English list 新標記的譯法 | ✅ | — |
| [[Task 10]] | 2026-10-10 | 讓 chinese skill 承接 RSDC twin 的專用規則 | ✅ | — |
| [[Task 9]] | 2026-10-09 | 修正三份未通過 chinese parity check 的既有 twin | ✅ | — |
| [[Task 8]] | 2026-10-09 | 文件依賴的檢查方式——依賴方記下被依賴方的 hash | ✅ | — |
| [[Task 7]] | 2026-10-09 | 決定如何處理 gen-rsdc-skill 與 chinese 的 Dataflow 揭露的多寫入者與往回讀取 | ✅ | — |
| [[Task 6]] | 2026-10-09 | 評估是否建立 tasks skill 來處理 tasks.md | ✅ | — |
| [[Task 5]] | 2026-10-09 | 將兩份 RSDC template 第 2 章的 Flowchart 改稱 DFD | ✅ | — |
| [[Task 4]] | 2026-10-09 | 為 RSDC-Responsibilities 改一個較短的名稱 | ✅ | — |
| [[Task 3]] | 2026-10-09 | 決定 RSDC-Skill-System-tmp 的 Dataflow 是否只留 DFD | ✅ | — |
| [[Task 2]] | 2026-10-09 | 兩份 RSDC template 的 Naming and Data Structures 對齊標準 | ✅ | — |
| [[Task 1]] | 2026-10-09 | 決定 Skill Source 是否改名為 Skill MD File | ✅ | — |

## 4. 圖例

Status：⬜ 尚未開始　🔄 進行中　⏸ 等待中　✅ 完成　⊘ 取消。
每一項的細節（例如「尚未決定」）寫在它自己的 **Status** 行。
Depends on：這個 task 開始之前要先完成的 task，後面的圖示是那個 task 現在的狀態；— 表示沒有。
空號：18.1、18.3、18.4、18.5、18.6、28、29、30、37。
空號是移出本 workspace 的 task 留下的號碼，不再使用。
