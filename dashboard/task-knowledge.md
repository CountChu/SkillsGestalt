# Task Knowledge

每個 task 的 `知識` 裡有哪些 topic。
知識的三欄都列出 `####` 的標題，已經寫進或併進 wiki 的前面有 ✅；還沒分 `####` 的寫項數。
有 ✅ 的標題下一行寫 `→` 與它的 topic，併進的寫出是 topic 的哪一節（`§N`）。
點標題跳到 task 裡的那個 `####`，點項數跳到 task 的那個 `###`。
每個 task 都有一列；沒有知識的 task，知識的三欄都是 —。
長的 Title 分成幾行。
Status 是產生本表時的狀態，圖示的意思見 `task-summary.md` 的圖例。
知識更新是上次讀完整個 task 挑知識的日期：✅ 是之後 task 沒改，⚠️ 是第 1–5 章改過，知識已經 stale，— 是從沒檢查過；— 與 ⚠️ 的用 skill `write-knowledge` 挑一次。
依 task 編號從大排到小；子 task 排在父 task 下面，也從大排到小。
改了 task 的 `知識`、標題或狀態後，在 workspace 的根目錄跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py` 重新產生本表，不要手工改。

**表 1：每個 task 的知識**

| Task | Title | Status | 知識更新 | 適合寫成新 topic | 適合併進現有 topic | 不算知識 |
| --- | --- | --- | --- | --- | --- | --- |
| [[Task 258]] | publish_snapshot 的 secrets scan 在<br>Windows 上讀不到 plugin 而當掉 | ✅ | — | — | — | — |
| [[Task 257]] | write-knowledge 每次都用<br>explain-findings 做 review page<br>讓使用者選候選 | ✅ | — | — | — | — |
| [[Task 256]] | 建立 write-knowledge skill：<br>讀 task 挑出知識，並顯示知識是不是 stale | ✅ | — | — | — | — |
| [[Task 255]] | task-knowledge 的表 1 列出所有 task，<br>並加 Status 欄 | ✅ | — | — | — | — |
| [[Task 254]] | 建立排程工作：使用者閒置、<br>額度夠時自動跑 recheck-skills | ✅ | — | — | — | — |
| [[Task 253]] | 兩份 RSDC template 跟上 data-types.md<br>的「前一次執行的紀錄」例外 | ✅ | — | — | — | [[Task 253#不算知識\|1 項]] |
| [[Task 252]] | 用 imp-app 取代 imp-dodo-ctl：<br>DodoCtl 交給 imp-app，舊 skill 封存 | ✅ | — | [[Task 252#把一個專屬 skill 的 app 交給 imp-app\|把一個專屬 skill 的 app 交給 imp-app]] | — | [[Task 252#不算知識\|1 項]] |
| [[Task 251]] | git 不追蹤 Structurizr local 寫的<br>workspace.json | ✅ | — | — | — | [[Task 251#不算知識\|1 項]] |
| [[Task 250]] | 修正 run_skill_checks.py 檢查 Forge 的<br>skill 時的 2 個 checker 缺陷 | ✅ | — | — | — | [[Task 250#不算知識\|1 項]] |
| [[Task 249]] | 處理 recheck-skills 2026-12-15 那一批<br>gen-skill、imp-app 與 asd-ste 的 finding | ⬜ | — | — | — | — |
| [[Task 248]] | reduce-md 與 explain-findings 的 review<br>server 都用 port 8793 | ⬜ | — | — | — | — |
| [[Task 247]] | 封存 compile-skill 與 gen-rsdc-skill，<br>取消 Task 72 | ✅ | — | — | — | [[Task 247#不算知識\|1 項]] |
| [[Task 246]] | task-band 支援 spike：<br>footer 的 Spike 行顯示在 band 上 | ✅ | — | — | — | [[Task 246#不算知識\|1 項]] |
| [[Task 245]] | 6 份 RSDC 與標準文件跟上<br>data-types.md 並重記指紋 | ⬜ | — | — | — | — |
| [[Task 244]] | 處理 check-skill 自我檢查 run 261213.104<br>的 recommendation 與幾個 checker defect | ⬜ | — | — | — | — |
| [[Task 243]] | 取消 run step N：11 個 skill、<br>SKILL-tmp.md、gen-skill 與<br>check-skill 的判準 | ✅ | — | — | — | [[Task 243#不算知識\|1 項]] |
| [[Task 242]] | explain-findings 改成兩個指令：<br>產生 review page，之後再讀回答 | ✅ | — | — | — | [[Task 242#不算知識\|1 項]] |
| [[Task 241]] | reduce-md 改成兩個指令：<br>產生 review page，看過之後再刪行 | ✅ | — | — | — | — |
| [[Task 240]] | asd-ste 改成兩個指令：<br>產生草稿與 review page，<br>看過之後再取代原檔 | ✅ | — | — | — | — |
| [[Task 239]] | 評估支援 run step N 的長 skill<br>能否切成小 skill，目標是取消 run step N | ✅ | — | — | — | [[Task 239#不算知識\|1 項]] |
| [[Task 238]] | review page：「直接修正」的<br>entry 預設為套用 | ✅ | — | — | — | — |
| [[Task 237]] | SKILL template 加通則：<br>run record 寫出之後停下的 step，<br>先以 save_step.py 加 --stopped 存檔 | ✅ | — | — | — | — |
| [[Task 236]] | 處理 recheck-skills 第一次執行的<br>finding：build-bundle、<br>asd-ste、reformat-md | ✅ | — | — | — | — |
| [[Task 235]] | 把 chore write-task-knowledge 從一個<br>Forge 搬來，給每個 Forge 用 | ✅ | — | — | — | — |
| [[Task 234]] | write-topic 接受 source: Task N，<br>Source 寫成「Task N @ Forge 名稱」 | ✅ | — | — | — | — |
| [[Task 233]] | task 的「不算知識」也每件事一個<br>`####` section | ✅ | — | — | — | [[Task 233#規則的位置\|規則的位置]] |
| [[Task 232]] | explain-findings 加上選項：<br>把要問使用者的問題做成可回答<br>的 review page | ✅ | — | [[Task 232#用 review page 問使用者問題\|用 review page 問使用者問題]] | — | [[Task 232#不算知識\|1 項]] |
| [[Task 231]] | check_tasks 的 rule 28 允許子<br>表「表 N.M」 | ✅ | — | — | — | [[Task 231#不算知識\|1 項]] |
| [[Task 230]] | check_tasks 的 rule 10 把表格裡別名連結<br>的反斜線當成檔名 | ✅ | — | — | — | [[Task 230#不算知識\|1 項]] |
| [[Task 229]] | common 的 6 支 skill 測試在<br>Windows 上 FAIL | ✅ | — | — | — | — |
| [[Task 228]] | 修 write-topic 的 test_gate.py：<br>Windows 上路徑的斜線對不上 | ✅ | — | — | — | — |
| [[Task 227]] | 更新 task 的「知識」格式：<br>依 topic 分 section、sub item、<br>steps 與 code block | ✅ | — | — | — | — |
| [[Task 226]] | publish 的掃描加 secrets：<br>用現成工具擋住明文密碼，不存密碼本身 | ✅ | — | [[Task 226#用 detect-secrets 找 note 裡的密碼\|用 detect-secrets 找 note 裡的密碼]] | — | [[Task 226#不算知識\|1 項]] |
| [[Task 225]] | imp-dodo-ctl：前置過時就擋下，<br>沿 requires 往上查 | ✅ | — | — | — | — |
| [[Task 224]] | AppDock 的 app 按鈕在新分頁開，<br>同一個 app 重用同一個分頁 | ✅ | — | [[Task 224#適合寫成新 topic\|1 項]] | — | — |
| [[Task 223]] | 修正 Task 207 試跑找到的 3 個<br>checker 缺陷 | ✅ | — | [[Task 223#以改前改後的 facts 驗證 scanner 的規則\|以改前改後的 facts 驗證 scanner 的規則]] | — | [[Task 223#不算知識\|1 項]] |
| [[Task 222]] | 修正 imp-dodo-ctl 在 check-skill<br>run 261205.1 與 261205.2 的 RSDC finding | ⊘ | — | — | — | — |
| [[Task 221]] | 修正 SKILL-tmp.md 與 README-tmp.md 的<br>2 個缺口：run record 的圖例與接續 run<br>的 run step N | ✅ | — | — | — | — |
| [[Task 220]] | 建立 explain-findings skill：<br>把找到的問題白話解釋，<br>附上有格式的原文，產生 HTML | ✅ | — | — | — | — |
| [[Task 219]] | imp-dodo-ctl：前置 task 與執行紀錄，<br>前置沒完成就擋下 Run | ✅ | — | — | — | [[Task 219#不算知識\|1 項]] |
| [[Task 218]] | imp-dodo-ctl：通用的 dodo 控制頁<br>skill（從 InvestForge 的<br>imp-inv-ctl 搬來） | ✅ | — | — | — | [[Task 218#不算知識\|1 項]] |
| [[Task 217]] | CONFIGURATION 的名字改用檔名：評估後修改 | ✅ | — | — | — | — |
| [[Task 216]] | 修正 check-skill run 261203.4 到<br>261203.6 找到的 3 個 checker 誤判與 2 個<br>criterion 空白 | ✅ | — | — | [[Task 216#適合併進現有 topic\|1 項]] | — |
| [[Task 215]] | AppDock 首頁有兩種模式：<br>dock 表格與展開所有 dock 的 app | ✅ | — | — | — | — |
| [[Task 214]] | 修正 check-skill 的 checker 缺陷、<br>save_step.py 的 run 檢查，與 imp-app、<br>c4 實跑找到的問題 | ✅ | — | — | — | — |
| [[Task 213]] | 修正 imp-app 在 check-skill run 261203.1<br>與 Task 162.1 實跑的 finding | ✅ | — | — | — | — |
| [[Task 212]] | 建立 build-bundle skill：<br>把 workspace 做成 git bundle，<br>publish 與 pull 的 chore 改用它 | ✅ | — | — | — | — |
| [[Task 211]] | update_dashboard.py：<br>只跑部分 criterion 的 run 不蓋掉整格<br>check 的舊結果 | ✅ | — | — | [[Task 211#適合併進現有 topic\|1 項]] | — |
| [[Task 210]] | SkillsGestalt 搬出 Dropbox：<br>bundle 備份改用 config.local.yaml 的<br>gestaltBundle | ✅ | — | — | — | — |
| [[Task 209]] | 修 reduce-md 三個缺陷並放回它誤刪的規則 | ✅ | — | — | — | [[Task 209#不算知識\|1 項]] |
| [[Task 208]] | check_ste.py 不分詞性：<br>只核可為形容詞的字當名詞用也 PASS | ✅ | — | [[Task 208#改了 ste-custom.md 之後 test_hooks.py 失敗\|改了 ste-custom.md 之後 test_hooks.py 失敗]] | — | [[Task 208#不算知識\|1 項]] |
| [[Task 207]] | 修正 check-skill run 261202.3 與<br>Task 206 找到的 6 個 checker 缺陷 | ✅ | — | [[Task 207#適合寫成新 topic\|3 項]] | — | [[Task 207#不算知識\|1 項]] |
| [[Task 206]] | 修正 gen-rsdc-app 在 check-skill<br>run 261202.1 的 finding | ✅ | — | — | [[Task 206#適合併進現有 topic\|1 項]] | [[Task 206#不算知識\|1 項]] |
| [[Task 205]] | 修正建 InvestTrade 時找到的兩個 Forge<br>setup 缺陷：commit_own.py 不能做第一個<br>commit，Task-1-tmp.md 缺白話說明 | ✅ | — | — | — | [[Task 205#不算知識\|1 項]] |
| [[Task 204]] | 禁止同名的 skill 與 chore，<br>並修正 spike-rules.md 的 spikesDir | ✅ | — | — | — | — |
| [[Task 203]] | 縮短 AGENTS：照<br>Spike 261201.1 刪行與合併 | ✅ | — | — | — | [[Task 203#不算知識\|1 項]] |
| [[Task 202]] | 修正 clean-checkpoints 在 check-skill<br>run 261201.3 的既有 finding | ✅ | — | — | [[Task 202#適合併進現有 topic\|1 項]] | [[Task 202#不算知識\|1 項]] |
| [[Task 201]] | 修正 gen-rsdc-skill 在 check-skill<br>run 261201.2 的既有 finding | ✅ | — | — | — | — |
| [[Task 200]] | 修正 gen-rsdc-app 在 check-skill<br>run 261201.1 的既有 finding | ✅ | — | [[Task 200#適合寫成新 topic\|1 項]] | — | [[Task 200#不算知識\|1 項]] |
| [[Task 199]] | 修正共用 script 與檢查程式在<br>Task 175 試跑找到的問題 | ✅ | — | — | — | [[Task 199#不算知識\|1 項]] |
| [[Task 198]] | 把「問問題」的規則從 memory 移到 AGENTS | ✅ | — | — | — | [[Task 198#不算知識\|1 項]] |
| [[Task 197]] | 放回 reduce-md 誤刪的<br>imp-app Step 1 內容 | ✅ | — | — | — | [[Task 197#不算知識\|2 項]] |
| [[Task 196]] | 在 Windows 驗證 script 寫出 LF | ✅ | — | — | — | — |
| [[Task 195]] | noteDir：Forge 用 config 覆寫 write-note<br>與 write-note-new-files 的<br>daily note 目錄 | ✅ | — | — | — | — |
| [[Task 194]] | hook 的規則 4 只查這次 stage 的<br>README，從 index 讀 | ✅ | — | — | — | — |
| [[Task 193]] | Forge 用 archiveDirs 宣告封存資料夾，<br>hook 規則 13、14、15 不檢查 | ✅ | — | — | — | — |
| [[Task 192]] | write-note 的例子拿掉一位同事的名字 | ✅ | — | — | — | — |
| [[Task 191]] | hook 的測試太慢：commit 改到 hooks.py<br>時要等好幾分鐘 | ✅ | — | — | — | — |
| [[Task 190]] | task 的第五種狀態：⏸ 等待中，<br>用在只等別人的 task | ✅ | — | — | — | — |
| [[Task 189]] | hooks 規則 1：tasksDir 在 repository<br>外的 Forge 也能用 task N: commit | ✅ | — | — | — | — |
| [[Task 188]] | 每個 task 都要有白話說明：<br>把一個 Forge 的規則改成所有 agency 共用 | ✅ | — | — | — | — |
| [[Task 187]] | 統一 workspace 的換行：<br>存檔與 script 寫檔都用 LF | ✅ | — | — | [[Task 187#適合併進現有 topic\|2 項]] | [[Task 187#不算知識\|1 項]] |
| [[Task 186]] | reduce 兩份 skill template，<br>再清掉 18 份 SKILL.md 的同句 | ✅ | — | — | — | [[Task 186#不算知識\|1 項]] |
| [[Task 185]] | hooks.py 在 Windows 讀不出檢查程式<br>的 UTF-8 輸出 | ✅ | — | — | — | — |
| [[Task 184]] | 修正 Task 181 的試跑與 check-skill<br>找到的既有問題 | ✅ | — | [[Task 184#用試跑驗證 skill 說明的改動\|用試跑驗證 skill 說明的改動]] | — | [[Task 184#不算知識\|1 項]] |
| [[Task 183]] | AGENTS 的兩處不清楚：<br>發佈的 commit 與新的 skill | ✅ | — | — | — | [[Task 183#不算知識\|1 項]] |
| [[Task 182]] | reduce-md skill：逐行標記 md 能不能刪，<br>先用在 imp-app 的 SKILL.md | ✅ | — | — | — | [[Task 182#不算知識\|1 項]] |
| [[Task 181]] | 用 script 找 skill 與 chore 的位置 | ✅ | — | — | — | — |
| [[Task 180]] | 縮短 AGENTS：刪掉別處已說的行 | ✅ | — | — | — | — |
| [[Task 179]] | spike 拿掉四個欄位與 check_spikes.py | ✅ | — | — | — | — |
| [[Task 178]] | 新增 spike：先試作、立刻看 feedback，<br>每天記 yymmdd.N | ✅ | — | [[Task 178#適合寫成新 topic\|1 項]] | — | [[Task 178#不算知識\|1 項]] |
| [[Task 177]] | AppDock：把 imp-home 的 seed 做成所有<br>Forge 共用的 home app | ✅ | — | — | — | [[Task 177#不算知識\|1 項]] |
| [[Task 176]] | hook 的規則 1 接受 agencies 的 chore，<br>pull-forge 的 template 寫 step | ✅ | — | — | — | — |
| [[Task 175]] | 釐清 Task 161.4 兩次試跑記下的<br>15 個不清楚之處 | ✅ | — | — | [[Task 175#適合併進現有 topic\|2 項]] | [[Task 175#不算知識\|1 項]] |
| [[Task 174]] | 釐清 imp-app run 261127.1 記下的<br>10 個不清楚之處 | ✅ | — | — | — | [[Task 174#不算知識\|1 項]] |
| [[Task 173]] | 釐清 imp-app run 261126.2 記下的<br>16 個不清楚之處 | ✅ | — | — | — | — |
| [[Task 172]] | 修正 check-skill run 261126.6 在<br>check-skill 找到的 8 個問題 | ✅ | — | — | — | [[Task 172#不算知識\|1 項]] |
| [[Task 171]] | check-skill 加上比對 step 指示與 script<br>行為的 criterion | ✅ | — | — | — | [[Task 171#不算知識\|1 項]] |
| [[Task 170]] | 修正 check-skill run 261126.2 在 chinese<br>找到的 5 個既有問題 | ✅ | — | — | — | [[Task 170#不算知識\|1 項]] |
| [[Task 169]] | 檢討 run record 的欄位，<br>每一步的時間拿掉或由 script 記 | ✅ | — | — | — | — |
| [[Task 168]] | check_parity.py 比對中文版的技術用字與英<br>文版的 Technical words | ✅ | — | — | — | — |
| [[Task 167]] | 釐清 imp-app run 261126.1 記下的<br>18 個不清楚之處 | ✅ | — | — | — | — |
| [[Task 166]] | 每個 Forge 都有 install-forge、<br>publish-forge、pull-forge 三個 chore | ✅ | — | — | — | — |
| [[Task 165]] | wikiDir 拆成 reportDir 與 llmWikiDir，<br>每個 workspace 都是 vault | ✅ | — | — | — | — |
| [[Task 165.3]] | 加 llmWikiDir，知識庫的 skill<br>寫進外部的匯集 vault | ✅ | — | — | — | — |
| [[Task 165.2]] | 加 reportDir，MD report 與 Skills<br>Dashboard 放進 workspace | ✅ | — | — | — | — |
| [[Task 165.1]] | 每個 workspace 都是 vault，<br>skill 的 Obsidian 連結以<br>workspace 為 vault | ✅ | — | — | — | — |
| [[Task 164]] | 用 setup_forge.py 建立 Forge | ✅ | — | — | — | — |
| [[Task 163]] | 把 gen-imp-app 移到 archived | ✅ | — | — | — | — |
| [[Task 162]] | imp-app 拿掉 MD report，<br>歷史合併進 History.md | ✅ | — | — | — | — |
| [[Task 162.1]] | imp-app 拿掉 MD report 之後，<br>實跑 vibe 到 doc 並跑 check-skill | ✅ | — | — | — | — |
| [[Task 161]] | 評估把 RSDC 的兩份 template 與填好的<br>RSDC 改成 STE | ✅ | — | — | — | — |
| [[Task 161.6]] | 整理各 STE 檔的 Technical words<br>與 ste-custom | ✅ | — | — | — | — |
| [[Task 161.5]] | SkillsGestalt 的 4 份 RSDC 改成 STE | ✅ | — | — | — | — |
| [[Task 161.4]] | gen-rsdc-app 與 gen-rsdc-skill<br>寫出 STE 的 RSDC | ✅ | — | — | — | [[Task 161.4#不算知識\|1 項]] |
| [[Task 161.3]] | RSDC-App-tmp 與<br>RSDC-Skill-System-tmp 改成 STE | ✅ | — | — | — | — |
| [[Task 161.2]] | RSDC-Standard 加上「RSDC 用 STE 寫」，<br>check-rsdc 檢查它 | ✅ | — | — | — | — |
| [[Task 161.1]] | check_ste.py 認得 RSDC 的 Terminology | ✅ | — | — | — | — |
| [[Task 160]] | 設計每天整理 LINE 聊天記錄的流程 | ✅ | — | [[Task 160#適合寫成新 topic\|1 項]] | — | [[Task 160#不算知識\|2 項]] |
| [[Task 159]] | 釐清 imp-app run 261120.1 記下的<br>7 個不清楚之處 | ✅ | — | — | — | — |
| [[Task 158]] | 盤點規則，評估改成 deterministic<br>check 與省 token | ✅ | — | — | — | — |
| [[Task 158.19]] | check_change_tree.py 認得帶括號說明的根 | ✅ | — | — | — | — |
| [[Task 158.18]] | commit 前不 commit 就跑 hook 的檢查 | ✅ | — | — | — | — |
| [[Task 158.17]] | 縮短 md：script 已做的規則只留一行 | ✅ | — | — | — | — |
| [[Task 158.16]] | imp-app 的 lifecycle record 與 {K}<br>編號由 script 寫 | ✅ | — | — | — | — |
| [[Task 158.15]] | hook 擋下沒有 chinese run record<br>的 twin 變更 | ✅ | — | — | — | — |
| [[Task 158.14]] | check_rsdc.py 現有的檢查加上編號，<br>寫進 rule doc 與 test | ✅ | — | [[Task 158.14#適合寫成新 topic\|2 項]] | — | — |
| [[Task 158.13]] | 整理 rule script 與 rule doc 的呼叫時機 | ✅ | — | — | — | — |
| [[Task 158.12]] | 縮短 task-rules.md：<br>程式已擋的規則只留在 rule doc | ✅ | — | [[Task 158.12#適合寫成新 topic\|1 項]] | — | — |
| [[Task 158.11]] | 把譯成中文的 rule doc 改成英文 | ✅ | — | — | — | [[Task 158.11#不算知識\|1 項]] |
| [[Task 158.10]] | md-style 的檢查 | ✅ | — | — | — | — |
| [[Task 158.9]] | run record 的共用 script | ✅ | — | — | — | — |
| [[Task 158.8]] | chinese 與 keep-English 的檢查 | ✅ | — | — | — | — |
| [[Task 158.7]] | check_rsdc.py 加檢查 | ✅ | — | [[Task 158.7#適合寫成新 topic\|1 項]] | — | [[Task 158.7#不算知識\|1 項]] |
| [[Task 158.6]] | git hook：commit 的開頭、<br>只 commit 自己的 hunk 與 pre-commit 檢查 | ✅ | — | — | — | [[Task 158.6#不算知識\|1 項]] |
| [[Task 158.5]] | run_skill_checks.py 一次跑完 README<br>的檢查，手動測試改成 test script | ✅ | — | [[Task 158.5#適合寫成新 topic\|2 項]] | — | [[Task 158.5#不算知識\|1 項]] |
| [[Task 158.4]] | check_tasks.py 加檢查 | ✅ | — | [[Task 158.4#適合寫成新 topic\|1 項]] | — | [[Task 158.4#不算知識\|3 項]] |
| [[Task 158.3]] | 各 skill 的 Step 0 script 擋錯的輸入 | ✅ | — | — | — | — |
| [[Task 158.2]] | scan_skill.py 加檢查，<br>去掉重述與重複的規則 | ✅ | — | [[Task 158.2#適合寫成新 topic\|2 項]] | — | [[Task 158.2#不算知識\|1 項]] |
| [[Task 158.1]] | check_change_tree.py 比對<br>README 的相依樹 | ✅ | — | — | — | — |
| [[Task 157]] | skill 的 README 開頭加上概述 | ✅ | — | — | — | — |
| [[Task 156]] | check-skill 比對 MUST FOLLOW 與 Workflow<br>開頭跟 step 的動作 | ✅ | — | [[Task 156#Skill 的總規則與 step 不一致\|Skill 的總規則與 step 不一致]] | — | [[Task 156#不算知識\|1 項]] |
| [[Task 155]] | 摘要表的「尚未完成的」也列出近兩<br>天完成的 task | ✅ | — | — | — | — |
| [[Task 154]] | task 檔的清單改用 ⬜ 與 ✅，<br>不用 [ ] 與 [x] | ✅ | — | — | — | [[Task 154#不算知識\|2 項]] |
| [[Task 153]] | imp-app 的 MUST FOLLOW 與 step<br>不一致的兩處 | ✅ | — | — | — | — |
| [[Task 152]] | scan_skill.py 比對 Dataflow 的 step<br>時解開 mermaid 標籤的 HTML entity | ✅ | — | — | — | — |
| [[Task 151]] | check-skill 的 review page<br>加「白話解釋」按鈕 | ✅ | — | — | — | [[Task 151#不算知識\|1 項]] |
| [[Task 150]] | 評估把已完成的舊格式 task 轉成<br>Task-tmp.md 格式的轉換 script | ✅ | — | — | — | — |
| [[Task 150.2]] | 補已完成 task 的日誌狀態、topic、<br>Step N 與決定 | ✅ | — | — | — | — |
| [[Task 150.1]] | 補已完成 task 的結論與 Goal | ✅ | — | — | — | — |
| [[Task 149]] | 拿掉 write-note 與<br>write-note-new-files 的 tag 功能 | ✅ | — | — | — | — |
| [[Task 148]] | 把 5 個 tag skill 搬到<br>skill-groups/archived | ✅ | — | — | — | — |
| [[Task 147]] | 修正 check_tasks.py 在 vault<br>外掃描整個硬碟時的 PermissionError | ✅ | — | — | — | — |
| [[Task 146]] | check_rsdc.py 的 C4 export<br>改寫進 Working Dir | ✅ | — | — | — | [[Task 146#不算知識\|1 項]] |
| [[Task 145]] | 修正 check-skill run 261118.20 找到的<br>7 個 checker 缺陷 | ✅ | — | — | — | [[Task 145#不算知識\|3 項]] |
| [[Task 144]] | 用 check-md-deps 重記 common 裡<br>stale 的相依記錄 | ⊘ | — | — | — | — |
| [[Task 143]] | 決定 skill README 的 Dataflow 怎麼寫，<br>並檢查 README-tmp | ✅ | — | — | — | — |
| [[Task 142]] | task-summary 分成進行中、<br>尚未開始與所有 task 三張表 | ✅ | — | — | — | [[Task 142#不算知識\|1 項]] |
| [[Task 141]] | 決定 mermaid-view mod 的去留與<br>source 的位置 | ✅ | — | — | — | — |
| [[Task 140]] | 修正 check-skill run 261118.4 找到的<br>3 個 checker 缺陷 | ✅ | — | [[Task 140#共用工作區時，commit 整份檔會帶走別的 session 的修改\|共用工作區時，commit 整份檔會帶走別的 session 的修改]] | — | [[Task 140#不算知識\|1 項]] |
| [[Task 139]] | check-skill 找出跨 skill 的 term 撞名 | ✅ | — | — | — | — |
| [[Task 138]] | 修正 check-skill run 261118.1 找到的<br>2 個 checker 缺陷 | ✅ | — | — | — | [[Task 138#不算知識\|3 項]] |
| [[Task 137]] | check-skill 與 check-rsdc 的報告在有<br>twin 時以中文為主 | ✅ | — | — | — | — |
| [[Task 136]] | 探討 imp-app update 改成先改 code、<br>再改 RSDC 與相關文件 | ✅ | — | — | — | — |
| [[Task 136.1]] | imp-app 加 doc 指令，update 改成只改程式 | ✅ | — | — | — | [[Task 136.1#不算知識\|5 項]] |
| [[Task 135]] | 修正第二次沙盒測試看到的 gen-skill 與<br>template 問題 | ✅ | — | — | — | — |
| [[Task 134]] | 修正 forge-setup.md 的 4 個問題 | ✅ | — | — | — | — |
| [[Task 133]] | keep-English list 的 glossary<br>加上「字彙表」 | ✅ | — | — | — | — |
| [[Task 132]] | RSDC 用 C4 圖與讀寫表取代 DFD，<br>c4 改成只讀 app | ✅ | — | — | — | — |
| [[Task 132.11]] | c4 畫單一檔的 component，並可指定 C4 Dir | ✅ | — | — | — | — |
| [[Task 132.10]] | check-rsdc 比對 workspace.dsl 的關係、<br>record 的 writer 與嵌入的圖 | ✅ | — | — | — | — |
| [[Task 132.9]] | check-skill、gen-skill、<br>imp-home 與 gen-imp-app 跟上<br>data-types.md | ✅ | — | — | — | — |
| [[Task 132.8]] | check-rsdc 以檔案路徑比對 RSDC 與<br>workspace.dsl | ✅ | — | — | — | — |
| [[Task 132.7]] | RSDC 的 Dataflow 不再引用 DFD | ✅ | — | [[Task 132.7#適合寫成新 topic\|1 項]] | — | — |
| [[Task 132.6]] | System Context 自成 2.3，<br>第 2 章從 Dataflow 起重新編號 | ✅ | — | — | — | [[Task 132.6#不算知識\|2 項]] |
| [[Task 132.5]] | 舊格式的 RSDC 改成新格式 | ✅ | — | — | — | — |
| [[Task 132.4]] | gen-rsdc-app、gen-rsdc-skill 與 imp-app<br>呼叫 /c4 {app} | ✅ | — | — | — | — |
| [[Task 132.3]] | c4 改成只讀 app | ✅ | — | [[Task 132.3#適合寫成新 topic\|1 項]] | — | [[Task 132.3#不算知識\|2 項]] |
| [[Task 132.2]] | check-rsdc 檢查讀寫表、<br>System Context 與第 3 章的 view | ✅ | — | — | — | [[Task 132.2#不算知識\|4 項]] |
| [[Task 132.1]] | RSDC 的 2.3 改用 System Context<br>與讀寫表，第 3 章用 Containers、<br>Components 與 dynamic view | ✅ | — | — | — | — |
| [[Task 131]] | 修正 asd-ste 的 description 長度與<br>depends_on.py 的記錄 | ✅ | — | — | — | [[Task 131#不算知識\|2 項]] |
| [[Task 130]] | template twin 的「識別碼」改<br>回 identifier | ✅ | — | — | — | — |
| [[Task 129]] | 修正 check-skill run 261115.7 找到的<br>3 個 checker 缺陷 | ✅ | — | — | — | [[Task 129#不算知識\|2 項]] |
| [[Task 128]] | 修正 check-skill run 261115.4<br>與沙盒測試找到的 7 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 127]] | 給 check-skill 一個審核頁，<br>在頁面上選要套用的 item | ✅ | — | — | — | — |
| [[Task 126]] | 建立 c4 skill：讀 RSDC 畫出 C4 model，<br>用 Structurizr 看圖 | ✅ | — | [[Task 126#適合寫成新 topic\|3 項]] | — | [[Task 126#不算知識\|3 項]] |
| [[Task 125]] | 給 check-rsdc 一個審核頁，<br>在頁面上選要套用的 item | ✅ | — | — | — | — |
| [[Task 124]] | 修正 check-skill run 261115.3 找到的<br>3 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 123]] | 改寫 STE 檔裡的 reader | ✅ | — | — | — | — |
| [[Task 122]] | 修正 check-skill run 261114.2 找到的<br>2 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 121]] | 寫清楚 asd-ste 審閱頁面上 review<br>status 的意思 | ✅ | — | — | — | — |
| [[Task 120]] | 修正 check-skill run 261114.1 找到的<br>4 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 119]] | 新增 check-rsdc skill：<br>對照 RSDC-Standard.md 檢查一份 RSDC | ✅ | — | — | — | [[Task 119#不算知識\|2 項]] |
| [[Task 118]] | 修正 check-skill run 261113.4 找到的<br>2 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 117]] | 修正 check-skill run 261113.3 找到的<br>3 個 checker 缺陷 | ✅ | — | — | — | — |
| [[Task 116]] | 修正 check-skill 重新檢查時找到的 10 個<br>checker 缺陷 | ✅ | — | — | — | — |
| [[Task 115]] | 修正沙盒測試找到的 gen-skill 與<br>SKILL-tmp.md 問題 | ✅ | — | — | — | [[Task 115#不算知識\|1 項]] |
| [[Task 114]] | 處理 check-skill 兩次檢查剩下的 finding<br>與 checker 缺陷，並重新檢查 | ✅ | — | — | — | — |
| [[Task 113]] | AGENTS-tmp.md 的指令能直接跑，<br>找 skill 與載入的 token 變少 | ✅ | — | — | — | — |
| [[Task 112]] | AGENTS.shared.md 裡通用的規則搬到<br>AGENTS-tmp.md | ✅ | — | — | — | — |
| [[Task 111]] | work branch 寫在 config.shared.yaml 與<br>config.local.yaml | ✅ | — | — | — | — |
| [[Task 110]] | config-tmp.yaml 與 AGENTS-local.md 改成<br>.shared. 的名稱 | ✅ | — | — | — | — |
| [[Task 109]] | SkillsGestalt 的 config.example.yaml<br>改為 config-tmp.yaml | ✅ | — | — | — | [[Task 109#不算知識\|1 項]] |
| [[Task 108]] | 用 config-tmp.yaml 與 config.local.yaml<br>產生 config.yaml | ✅ | — | — | — | [[Task 108#不算知識\|2 項]] |
| [[Task 107]] | commit 訊息不加 Co-Authored-By | ✅ | — | — | — | — |
| [[Task 106]] | publish-gestalt 第 4 步拿掉 --co-author | ✅ | — | — | — | — |
| [[Task 105]] | clone-gestalt 加上 core.autocrlf=false | ✅ | — | — | — | — |
| [[Task 104]] | 整理在新電腦上安裝 SkillsGestalt 的做法 | ✅ | — | — | — | — |
| [[Task 103]] | 加 skill 與 chore clean-checkpoints：<br>checkpoints\ 太大時列出舊的項<br>目，確認後清掉 | ✅ | — | — | — | — |
| [[Task 102]] | publish_snapshot.py 改成可以設定，<br>讓 Forge 也能照 publish-gestalt、<br>pull-gestalt 發佈快照 | ✅ | — | — | — | — |
| [[Task 101]] | 讓 Dropbox 不同步 SkillsGestalt 的 .git | ✅ | — | [[Task 101#適合寫成新 topic\|1 項]] | — | [[Task 101#不算知識\|1 項]] |
| [[Task 100]] | 決定 skill 執行中的資料該寫進<br>checkpoints 還是 temp | ✅ | — | — | — | — |
| [[Task 100.12]] | Temp Dir 與 Checkpoint Dir 合稱 Working<br>Dir，一個 skill 選一個 | ✅ | — | — | — | — |
| [[Task 100.11]] | Scratch files 改成 Temp Dir，<br>working data 在中文版保留英文 | ✅ | — | — | — | — |
| [[Task 100.10]] | set-tag-status 與 check-wiki-doc 在<br>CONFIGURATION 多列的輸出 | ✅ | — | — | — | — |
| [[Task 100.9]] | write-note 系列不寫暫存檔，<br>MUST FOLLOW 卻提到 scratch files | ✅ | — | — | — | — |
| [[Task 100.8]] | CONFIGURATION 的輸入與工具要不要<br>有自己的一組 | ✅ | — | — | — | — |
| [[Task 100.7]] | 各 skill 的 CONFIGURATION 分成兩類，<br>MD report 的 Checkpoint<br>欄改名為 Run record | ✅ | — | — | — | — |
| [[Task 100.6]] | 其餘 9 個 skill 補上 process record | ✅ | — | — | — | — |
| [[Task 100.5]] | 檢查 Task 100 是否完成 | ✅ | — | — | — | — |
| [[Task 100.4]] | 各個 skill 照 run-data-rules 改 | ✅ | — | — | — | — |
| [[Task 100.3]] | template 與 gen-skill、<br>check-skill 照 run-data-rules 改 | ✅ | — | — | — | — |
| [[Task 100.2]] | 寫 run-data-rules.md，<br>取代 scratch-rules 與 report-yaml-rules | ✅ | — | — | — | — |
| [[Task 100.1]] | 把很少用的 skill 搬到<br>skill-groups/archived | ✅ | — | — | — | — |
| [[Task 99]] | 評估 Claude Code 直接讀 AGENTS.md<br>之後是否還需要 CLAUDE.md | ✅ | — | — | [[Task 99#適合併進現有 topic\|3 項]] | [[Task 99#不算知識\|2 項]] |
| [[Task 98]] | 修正 imp-home seed 的三個缺陷 | ✅ | — | [[Task 98#適合寫成新 topic\|1 項]] | — | [[Task 98#不算知識\|3 項]] |
| [[Task 97]] | 讓 SkillsGestalt 同時適用於 VS Code<br>Copilot 與 Claude Code | ✅ | — | [[Task 97#適合寫成新 topic\|3 項]] | — | [[Task 97#不算知識\|1 項]] |
| [[Task 97.7]] | 把 .github 改名為 skill-groups | ✅ | — | — | — | — |
| [[Task 97.6]] | mermaid-view 的 mod 搬進 repo，<br>成為 marketplace 的 plugin | ⊘ | — | — | — | — |
| [[Task 97.5]] | 三個 chore 的做法改成 gestalt 的 skill，<br>並以 hook 提醒 | ⊘ | — | — | — | — |
| [[Task 97.4]] | 建 plugin marketplace：<br>gestalt 與 gestalt-ext 兩個 plugin | ⊘ | — | — | — | — |
| [[Task 97.3]] | skill 只寫動作，不寫某個 agent<br>才有的工具名稱 | ✅ | — | — | — | — |
| [[Task 97.2]] | 規則改寫在 AGENTS.md，CLAUDE.md 只引用它 | ✅ | — | — | — | — |
| [[Task 97.1]] | 實測 agent 照 AGENTS.md 找到<br>skill-groups 的 skill | ✅ | — | — | — | — |
| [[Task 96]] | Forge 必須有 .venv，<br>skill 以 .venv 的 Python 執行 script | ✅ | — | — | — | — |
| [[Task 95]] | SkillsGestalt 的 .venv，<br>以及修正 check-skill 對 asd-ste<br>報的 5.1 與 6.1 | ✅ | — | — | — | [[Task 95#不算知識\|1 項]] |
| [[Task 94]] | 為 asd-ste 的對照頁寫 RSDC | ✅ | — | — | — | — |
| [[Task 93]] | 縮短超過 1024 字元的 skill description，<br>並寫出 asd-ste 的 Step 6 會啟<br>動審核伺服器 | ✅ | — | — | — | [[Task 93#不算知識\|1 項]] |
| [[Task 92]] | 同一天再發佈時，保留較早的歷史 | ✅ | — | — | — | — |
| [[Task 91]] | chore publish-github 改名為<br>publish-gestalt | ✅ | — | — | — | — |
| [[Task 90]] | 快照的作者與 committer 由<br>publish_snapshot.py 指定 | ✅ | — | — | — | — |
| [[Task 89]] | 設計 chore pull-gestalt：<br>把 GitHub 上的新快照拿進 m1 | ✅ | — | — | — | — |
| [[Task 88]] | 讓別的 agency 能自己接上 SkillsGestalt | ✅ | — | — | — | — |
| [[Task 88.3]] | 改了會影響 Forge 的東西時怎麼通知 | ✅ | — | — | — | — |
| [[Task 88.2]] | 接上 SkillsGestalt 的指南 forge-setup.md | ✅ | — | — | — | — |
| [[Task 88.1]] | Forge 用的 config.yaml template | ✅ | — | — | — | — |
| [[Task 87]] | chore 不放自己的程式，<br>只呼叫 skill group 裡的 | ✅ | — | — | — | — |
| [[Task 86]] | chore 改用名稱，不用編號，和 skill 一樣 | ✅ | — | — | — | — |
| [[Task 85]] | 讓 Forge 像使用 skill 一樣使用本 agency<br>的 chore，以 {agencies.X} 定位 | ✅ | — | — | — | — |
| [[Task 84]] | 由 CLAUDE-tmp.md 與 CLAUDE-local.md<br>產生 CLAUDE.md | ✅ | — | — | — | — |
| [[Task 83]] | CLAUDE.md 裡 common 的路徑要和<br>config.yaml 一致 | ✅ | — | — | — | — |
| [[Task 82]] | 把每個 agency 共通的 CLAUDE.md 規則抽成<br>common 的一份 rule doc | ✅ | — | — | — | — |
| [[Task 81]] | glossary：Agency、Gestalt 與 Forge | ✅ | — | — | — | — |
| [[Task 80]] | 根目錄的 CLAUDE.md 改寫成英文 | ✅ | — | — | — | — |
| [[Task 79]] | 本機分支改名：master 改為 m1，<br>public 改為 main | ✅ | — | — | — | — |
| [[Task 78]] | 把 SkillsGestalt 公開到 GitHub，<br>排除 checkpoints 與公司內部資訊 | ✅ | — | — | — | — |
| [[Task 77]] | 拆出 SKILL-Compile.md，<br>並替 compile-skill 寫 README | ✅ | — | — | — | — |
| [[Task 76]] | skill-writing.md 加一條規則：<br>skill 執行的程式不呼叫 LLM | ✅ | — | — | — | — |
| [[Task 75]] | 讓 check_rsdc.py 與 depends_on.py<br>分辨範例引用 | ✅ | — | — | — | — |
| [[Task 74]] | 修正 compile-skill 兩支<br>script 的三個缺陷 | ✅ | — | [[Task 74#適合寫成新 topic\|1 項]] | — | — |
| [[Task 73]] | 照 keep-English 稽核改中文版的譯<br>法：261116 版 | ✅ | — | [[Task 73#適合寫成新 topic\|1 項]] | — | [[Task 73#不算知識\|2 項]] |
| [[Task 72]] | 建 Agentic Panel | ⊘ | — | — | — | — |
| [[Task 71]] | 把 skill 目錄下的 Tasks.md<br>交給 tasks 管理 | ✅ | — | — | — | — |
| [[Task 70]] | SKILL.md 的共用句子換成 STE<br>template 的寫法 | ✅ | — | [[Task 70#適合寫成新 topic\|1 項]] | — | [[Task 70#不算知識\|3 項]] |
| [[Task 69]] | 盤點 task 檔裡其他 keep-English 譯法，<br>決定 check_tasks.py 要不要掃描 | ✅ | — | [[Task 69#適合寫成新 topic\|1 項]] | — | [[Task 69#不算知識\|2 項]] |
| [[Task 68]] | 把 task 檔裡的「配對行」改成<br>pairing line | ✅ | — | — | — | — |
| [[Task 67]] | draft.py replace 把中文版的 pairing<br>line 指回原檔 | ✅ | — | — | — | — |
| [[Task 66]] | README 的共用句子換成 STE<br>template 的寫法 | ✅ | — | — | — | — |
| [[Task 65]] | 檢查 README-tmp 的 Dataflow | ⊘ | — | — | — | — |
| [[Task 64]] | gen-skill 抄 template 時，不帶 STE 檔頭 | ✅ | — | — | — | — |
| [[Task 63]] | 決定 task、chore 等新詞是否加進<br>keep-English list | ✅ | — | — | — | — |
| [[Task 62]] | 讓每個 workspace 有自己的 task 與 chore | ✅ | — | — | — | — |
| [[Task 62.7]] | asd-ste 的 Step 7 只重記本<br>workspace 的依賴方 | ✅ | — | — | — | — |
| [[Task 62.6]] | SkillsGestalt 自己的 config.yaml | ✅ | — | — | — | — |
| [[Task 62.5]] | 拆開 Task 32、38、54、55 與 Chore 2 | ✅ | — | — | — | — |
| [[Task 62.4]] | 搬走 InvestForge 的 9 個 task，<br>Task 18 只留這裡的 3 份 | ✅ | — | — | — | — |
| [[Task 62.3]] | 建立 InvestForge 的 task 與 chore | ✅ | — | — | — | — |
| [[Task 62.2]] | 檢查 script 允許空號，只掃 git 追蹤的檔 | ✅ | — | — | — | — |
| [[Task 62.1]] | task 與 chore 的規則搬進 common | ✅ | — | — | — | — |
| [[Task 61]] | 規則只寫一次：找出定規則的 md<br>之間重複的規則 | ✅ | — | — | — | — |
| [[Task 60]] | 修正 Home-RSDC 的 fenced blocks FAIL：<br>換行改成 LF，check_rsdc 報出換行不同 | ✅ | — | — | — | — |
| [[Task 59]] | 把 app 加進 tw-keep-english，<br>imp-home 中文版的「應用」改成 app | ✅ | — | — | — | — |
| [[Task 58]] | md-style 加一條規則：文件不寫自己的來歷 | ✅ | — | — | — | — |
| [[Task 57]] | 擴充 Chore 1：列出已是核准詞的技術用字，<br>並在拼法清單改了之後重查 | ⬜ | — | — | — | — |
| [[Task 56]] | 建立 md 巡檢的 chore：<br>md-style 與重複的規則 | ⬜ | — | — | — | — |
| [[Task 55]] | 建立依賴巡檢的 chore：<br>定期找出檔頭紀錄 stale 的文件 | ⬜ | — | — | — | — |
| [[Task 54]] | 建立 chore recheck-skills：<br>定期以 check-skill 檢查每個 skill | ✅ | — | [[Task 54#閒置時自動跑用得到的工具\|閒置時自動跑用得到的工具]] | — | — |
| [[Task 53]] | 建立 chore：會重複做的例行工作 | ✅ | — | — | — | — |
| [[Task 52]] | ste-custom 一天改好幾次時，集中一次重記 | ✅ | — | — | — | — |
| [[Task 51]] | 把 update 收進專案核准詞，<br>STE 檔不再把它列為技術用字 | ✅ | — | — | — | — |
| [[Task 50]] | 讓 ste-custom.md 分成 Words 與 Rules，<br>加上第一條專案規則：不用雙重否定 | ✅ | — | — | — | — |
| [[Task 49]] | 把 false 與 false alarm 收進專案核准詞 | ✅ | — | — | — | — |
| [[Task 48]] | 把中文版裡指 term 的「術語」改成 term | ✅ | — | — | — | — |
| [[Task 47]] | 把 phrase 收進專案核准詞，<br>STE 檔不再把它列為技術用字 | ✅ | — | — | — | — |
| [[Task 46]] | 把 RSDC 的 Terms 改名為 Terminology | ✅ | — | — | — | — |
| [[Task 45]] | 把文件的版本寫進 header<br>quote，讓工具讀它 | ✅ | — | — | — | — |
| [[Task 44]] | 把 rule 收進專案核准詞，<br>STE 檔不再把它列為技術用字 | ✅ | — | — | — | — |
| [[Task 43]] | 把 technical term 改稱 term（術語），<br>STE customization 改稱 project-approved<br>word（專案核准詞） | ✅ | — | — | — | — |
| [[Task 42]] | 讓 reformat_md.py 斷句時不把 inline code<br>誤當成數學式 | ✅ | — | — | — | — |
| [[Task 41]] | 讓 check_ste.py 提醒字典不核准的技術用字 | ✅ | — | [[Task 41#適合寫成新 topic\|3 項]] | — | — |
| [[Task 41.1]] | 處理現有 STE 檔裡字典不核准的技術<br>用字與標題字 | ✅ | — | — | — | [[Task 41.1#不算知識\|1 項]] |
| [[Task 40]] | 更新 asd-ste 的對照頁 | ✅ | — | — | — | — |
| [[Task 39]] | 讓 asd-ste 產生 STE 草稿的對照頁 | ✅ | — | — | — | — |
| [[Task 38]] | 為英文文件訂下美式拼法的規則與檢查 | ✅ | — | — | — | — |
| [[Task 36]] | 讓 reformat_md.py 在直引號內不斷句，<br>並認得以 ⌘ 或小寫名稱開頭的句子 | ✅ | — | — | — | — |
| [[Task 35]] | 為 asd-ste 加上自訂核准字的<br>customization 檔 | ✅ | — | — | — | — |
| [[Task 34]] | 為 .github/common 中沒有中文版的<br>4 份原檔執行 /chinese | ✅ | — | — | — | — |
| [[Task 33]] | 從所有原檔拿掉指向中文版的那一句 | ✅ | — | — | — | — |
| [[Task 32]] | 人工審核 STE 草稿，通過後由<br>asd-ste 取代原檔 | ✅ | — | — | — | — |
| [[Task 32.11]] | SKILL-tmp | ✅ | — | — | — | — |
| [[Task 32.10]] | README-tmp | ✅ | — | — | — | — |
| [[Task 32.9]] | tools | ✅ | — | — | — | — |
| [[Task 32.8]] | skill-writing | ✅ | — | — | — | — |
| [[Task 32.7]] | scratch-rules | ✅ | — | — | — | — |
| [[Task 32.6]] | report-yaml-rules | ✅ | — | — | — | — |
| [[Task 32.5]] | report-md-rules | ✅ | — | — | — | — |
| [[Task 32.4]] | md-style | ✅ | — | — | — | — |
| [[Task 32.3]] | tw-keep-english | ✅ | — | — | — | — |
| [[Task 32.2]] | RSDC-Standard | ✅ | — | — | — | — |
| [[Task 32.1]] | DFD | ✅ | — | — | — | — |
| [[Task 31]] | 交給 asd-ste 為 .github/common 的<br>references、rules、templates<br>產生 STE 草稿 | ✅ | — | — | — | — |
| [[Task 27]] | 確認在桌面版刪除 session 時是否會觸發<br>SessionEnd hook | ✅ | — | [[Task 27#適合寫成新 topic\|3 項]] | — | [[Task 27#不算知識\|1 項]] |
| [[Task 26]] | 決定 ASD-STE100 規格的 PDF<br>是否留在 git 中 | ✅ | — | — | — | — |
| [[Task 25]] | 舊檔中的 `___PLACEHOLDER___`<br>一律視為錯誤 | ✅ | — | — | — | — |
| [[Task 24]] | 把其餘 skill 改成 SKILL.md 與<br>README.md 的新格式 | ✅ | — | [[Task 24#適合寫成新 topic\|1 項]] | — | [[Task 24#不算知識\|3 項]] |
| [[Task 23]] | 建立 asd-ste skill：<br>把 Markdown 改寫成 ASD-STE100 STE | ✅ | — | — | — | — |
| [[Task 22]] | 讓 gen-skill、check-skill 與 SKILL<br>template 跟上 README.md 的拆分 | ✅ | — | — | — | — |
| [[Task 21]] | 把 SKILL.md 中執行時用不到的內容移<br>到 README.md | ✅ | — | — | — | — |
| [[Task 20]] | 為 skill 建立 README.md：Dependency，<br>以及 SKILL.md 執行時用不到的內容 | ✅ | — | — | — | — |
| [[Task 19]] | 決定 md 檔是否採用每個句子一行的寫法 | ✅ | — | — | — | — |
| [[Task 18]] | 讓已寫好的 RSDC 跟上對齊後的 template | ✅ | — | — | — | — |
| [[Task 18.8]] | MermaidView-RSDC | ✅ | — | — | — | [[Task 18.8#不算知識\|2 項]] |
| [[Task 18.7]] | Home-RSDC（imp-home 的 seed） | ✅ | — | — | — | — |
| [[Task 18.2]] | SkillCompiler-RSDC | ✅ | — | — | — | — |
| [[Task 17]] | 讓 gen-rsdc-app 與 imp-app 跟上對齊後的<br>App template | ✅ | — | — | — | — |
| [[Task 16]] | 讓 compile-skill 與 gen-skill<br>處理檔頭引用區的依賴格式 | ✅ | — | — | — | — |
| [[Task 15]] | 把其餘 template 與 skill 的 placeholder<br>改成大括號寫法 | ✅ | — | — | — | — |
| [[Task 14]] | 將 imp-app 的 reverse 抽成 gen-rsdc-code<br>skill，由 imp-app reverse 呼叫 | ✅ | — | — | — | — |
| [[Task 13]] | 讓其他 skill 處理檔頭引用區的依賴格式 | ✅ | — | — | — | — |
| [[Task 12]] | 對齊 RSDC-App-tmp 與<br>RSDC-Skill-System-tmp 兩份 template<br>的格式與內容 | ✅ | — | — | — | — |
| [[Task 11]] | 統一六份 twin 中被 keep-English list<br>新標記的譯法 | ✅ | — | — | — | — |
| [[Task 10]] | 讓 chinese skill 承接 RSDC<br>twin 的專用規則 | ✅ | — | — | — | — |
| [[Task 9]] | 修正三份未通過 chinese parity<br>check 的既有 twin | ✅ | — | — | — | — |
| [[Task 8]] | 文件依賴的檢查方式——依賴方記下被<br>依賴方的 hash | ✅ | — | — | — | — |
| [[Task 7]] | 決定如何處理 gen-rsdc-skill 與 chinese<br>的 Dataflow 揭露的多寫入者與往回讀取 | ✅ | — | — | — | — |
| [[Task 6]] | 評估是否建立 tasks skill 來處理 tasks.md | ✅ | — | — | — | — |
| [[Task 5]] | 將兩份 RSDC template 第 2 章的<br>Flowchart 改稱 DFD | ✅ | — | — | — | — |
| [[Task 4]] | 為 RSDC-Responsibilities<br>改一個較短的名稱 | ✅ | — | — | — | — |
| [[Task 3]] | 決定 RSDC-Skill-System-tmp 的 Dataflow<br>是否只留 DFD | ✅ | — | — | — | — |
| [[Task 2]] | 兩份 RSDC template 的 Naming and Data<br>Structures 對齊標準 | ✅ | — | — | — | — |
| [[Task 1]] | 決定 Skill Source 是否改名為<br>Skill MD File | ✅ | — | — | — | — |
