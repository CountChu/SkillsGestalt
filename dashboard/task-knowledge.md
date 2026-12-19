# Task Knowledge

每個 task 的 `知識` 裡有哪些 topic。
三欄都列出 `####` 的標題，已經寫進或併進 wiki 的前面有 ✅；還沒分 `####` 的寫項數。
有 ✅ 的標題下一行寫 `→` 與它的 topic，併進的寫出是 topic 的哪一節（`§N`）。
點標題跳到 task 裡的那個 `####`，點項數跳到 task 的那個 `###`。
三欄都是空的 task 不列。
依 task 編號從大排到小；子 task 排在父 task 下面，也從大排到小。
改了 task 的 `知識` 後，在 workspace 的根目錄跑 `python {skillGroups.common}/scripts/gen_task_knowledge.py` 重新產生本表，不要手工改。

**表 1：每個 task 的知識**

| Task | Title | 適合寫成新 topic | 適合併進現有 topic | 不算知識 |
| --- | --- | --- | --- | --- |
| [[Task 233]] | task 的「不算知識」也每件事一個 `####` section | — | — | [[Task 233#規則的位置\|規則的位置]] |
| [[Task 232]] | explain-findings 加上選項：把要問使用者的問題做成可回答的 review page | [[Task 232#用 review page 問使用者問題\|用 review page 問使用者問題]] | — | [[Task 232#不算知識\|1 項]] |
| [[Task 231]] | check_tasks 的 rule 28 允許子表「表 N.M」 | — | — | [[Task 231#不算知識\|1 項]] |
| [[Task 230]] | check_tasks 的 rule 10 把表格裡別名連結的反斜線當成檔名 | — | — | [[Task 230#不算知識\|1 項]] |
| [[Task 224]] | AppDock 的 app 按鈕在新分頁開，同一個 app 重用同一個分頁 | [[Task 224#適合寫成新 topic\|1 項]] | — | — |
| [[Task 219]] | imp-dodo-ctl：前置 task 與執行紀錄，前置沒完成就擋下 Run | — | — | [[Task 219#不算知識\|1 項]] |
| [[Task 218]] | imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來） | — | — | [[Task 218#不算知識\|1 項]] |
| [[Task 216]] | 修正 check-skill run 261203.4 到 261203.6 找到的 3 個 checker 誤判與 2 個 criterion 空白 | — | [[Task 216#適合併進現有 topic\|1 項]] | — |
| [[Task 211]] | update_dashboard.py：只跑部分 criterion 的 run 不蓋掉整格 check 的舊結果 | — | [[Task 211#適合併進現有 topic\|1 項]] | — |
| [[Task 209]] | 修 reduce-md 三個缺陷並放回它誤刪的規則 | — | — | [[Task 209#不算知識\|1 項]] |
| [[Task 207]] | 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | [[Task 207#適合寫成新 topic\|3 項]] | — | [[Task 207#不算知識\|1 項]] |
| [[Task 206]] | 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | — | [[Task 206#適合併進現有 topic\|1 項]] | [[Task 206#不算知識\|1 項]] |
| [[Task 205]] | 修正建 InvestTrade 時找到的兩個 Forge setup 缺陷：commit_own.py 不能做第一個 commit，Task-1-tmp.md 缺白話說明 | — | — | [[Task 205#不算知識\|1 項]] |
| [[Task 203]] | 縮短 AGENTS：照 Spike 261201.1 刪行與合併 | — | — | [[Task 203#不算知識\|1 項]] |
| [[Task 202]] | 修正 clean-checkpoints 在 check-skill run 261201.3 的既有 finding | — | [[Task 202#適合併進現有 topic\|1 項]] | [[Task 202#不算知識\|1 項]] |
| [[Task 200]] | 修正 gen-rsdc-app 在 check-skill run 261201.1 的既有 finding | [[Task 200#適合寫成新 topic\|1 項]] | — | [[Task 200#不算知識\|1 項]] |
| [[Task 199]] | 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | — | — | [[Task 199#不算知識\|1 項]] |
| [[Task 198]] | 把「問問題」的規則從 memory 移到 AGENTS | — | — | [[Task 198#不算知識\|1 項]] |
| [[Task 197]] | 放回 reduce-md 誤刪的 imp-app Step 1 內容 | — | — | [[Task 197#不算知識\|2 項]] |
| [[Task 187]] | 統一 workspace 的換行：存檔與 script 寫檔都用 LF | — | [[Task 187#適合併進現有 topic\|2 項]] | [[Task 187#不算知識\|1 項]] |
| [[Task 186]] | reduce 兩份 skill template，再清掉 18 份 SKILL.md 的同句 | — | — | [[Task 186#不算知識\|1 項]] |
| [[Task 184]] | 修正 Task 181 的試跑與 check-skill 找到的既有問題 | [[Task 184#用試跑驗證 skill 說明的改動\|用試跑驗證 skill 說明的改動]] | — | [[Task 184#不算知識\|1 項]] |
| [[Task 183]] | AGENTS 的兩處不清楚：發佈的 commit 與新的 skill | — | — | [[Task 183#不算知識\|1 項]] |
| [[Task 182]] | reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | — | — | [[Task 182#不算知識\|1 項]] |
| [[Task 178]] | 新增 spike：先試作、立刻看 feedback，每天記 yymmdd.N | [[Task 178#適合寫成新 topic\|1 項]] | — | [[Task 178#不算知識\|1 項]] |
| [[Task 177]] | AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | — | — | [[Task 177#不算知識\|1 項]] |
| [[Task 175]] | 釐清 Task 161.4 兩次試跑記下的 15 個不清楚之處 | — | [[Task 175#適合併進現有 topic\|2 項]] | [[Task 175#不算知識\|1 項]] |
| [[Task 174]] | 釐清 imp-app run 261127.1 記下的 10 個不清楚之處 | — | — | [[Task 174#不算知識\|1 項]] |
| [[Task 172]] | 修正 check-skill run 261126.6 在 check-skill 找到的 8 個問題 | — | — | [[Task 172#不算知識\|1 項]] |
| [[Task 171]] | check-skill 加上比對 step 指示與 script 行為的 criterion | — | — | [[Task 171#不算知識\|1 項]] |
| [[Task 170]] | 修正 check-skill run 261126.2 在 chinese 找到的 5 個既有問題 | — | — | [[Task 170#不算知識\|1 項]] |
| [[Task 161.4]] | gen-rsdc-app 與 gen-rsdc-skill 寫出 STE 的 RSDC | — | — | [[Task 161.4#不算知識\|1 項]] |
| [[Task 160]] | 設計每天整理 LINE 聊天記錄的流程 | [[Task 160#適合寫成新 topic\|1 項]] | — | [[Task 160#不算知識\|2 項]] |
| [[Task 158.14]] | check_rsdc.py 現有的檢查加上編號，寫進 rule doc 與 test | [[Task 158.14#適合寫成新 topic\|2 項]] | — | — |
| [[Task 158.12]] | 縮短 task-rules.md：程式已擋的規則只留在 rule doc | [[Task 158.12#適合寫成新 topic\|1 項]] | — | — |
| [[Task 158.11]] | 把譯成中文的 rule doc 改成英文 | — | — | [[Task 158.11#不算知識\|1 項]] |
| [[Task 158.7]] | check_rsdc.py 加檢查 | [[Task 158.7#適合寫成新 topic\|1 項]] | — | [[Task 158.7#不算知識\|1 項]] |
| [[Task 158.6]] | git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | — | — | [[Task 158.6#不算知識\|1 項]] |
| [[Task 158.5]] | run_skill_checks.py 一次跑完 README 的檢查，手動測試改成 test script | [[Task 158.5#適合寫成新 topic\|2 項]] | — | [[Task 158.5#不算知識\|1 項]] |
| [[Task 158.4]] | check_tasks.py 加檢查 | [[Task 158.4#適合寫成新 topic\|1 項]] | — | [[Task 158.4#不算知識\|3 項]] |
| [[Task 158.2]] | scan_skill.py 加檢查，去掉重述與重複的規則 | [[Task 158.2#適合寫成新 topic\|2 項]] | — | [[Task 158.2#不算知識\|1 項]] |
| [[Task 154]] | task 檔的清單改用 ⬜ 與 ✅，不用 [ ] 與 [x] | — | — | [[Task 154#不算知識\|2 項]] |
| [[Task 151]] | check-skill 的 review page 加「白話解釋」按鈕 | — | — | [[Task 151#不算知識\|1 項]] |
| [[Task 146]] | check_rsdc.py 的 C4 export 改寫進 Working Dir | — | — | [[Task 146#不算知識\|1 項]] |
| [[Task 145]] | 修正 check-skill run 261118.20 找到的 7 個 checker 缺陷 | — | — | [[Task 145#不算知識\|3 項]] |
| [[Task 142]] | task-summary 分成進行中、尚未開始與所有 task 三張表 | — | — | [[Task 142#不算知識\|1 項]] |
| [[Task 138]] | 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷 | — | — | [[Task 138#不算知識\|3 項]] |
| [[Task 136.1]] | imp-app 加 doc 指令，update 改成只改程式 | — | — | [[Task 136.1#不算知識\|5 項]] |
| [[Task 132.7]] | RSDC 的 Dataflow 不再引用 DFD | [[Task 132.7#適合寫成新 topic\|1 項]] | — | — |
| [[Task 132.6]] | System Context 自成 2.3，第 2 章從 Dataflow 起重新編號 | — | — | [[Task 132.6#不算知識\|2 項]] |
| [[Task 132.3]] | c4 改成只讀 app | [[Task 132.3#適合寫成新 topic\|1 項]] | — | [[Task 132.3#不算知識\|2 項]] |
| [[Task 132.2]] | check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | — | — | [[Task 132.2#不算知識\|4 項]] |
| [[Task 131]] | 修正 asd-ste 的 description 長度與 depends_on.py 的記錄 | — | — | [[Task 131#不算知識\|2 項]] |
| [[Task 129]] | 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷 | — | — | [[Task 129#不算知識\|2 項]] |
| [[Task 126]] | 建立 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr 看圖 | [[Task 126#適合寫成新 topic\|3 項]] | — | [[Task 126#不算知識\|3 項]] |
| [[Task 119]] | 新增 check-rsdc skill：對照 RSDC-Standard.md 檢查一份 RSDC | — | — | [[Task 119#不算知識\|2 項]] |
| [[Task 115]] | 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題 | — | — | [[Task 115#不算知識\|1 項]] |
| [[Task 109]] | SkillsGestalt 的 config.example.yaml 改為 config-tmp.yaml | — | — | [[Task 109#不算知識\|1 項]] |
| [[Task 108]] | 用 config-tmp.yaml 與 config.local.yaml 產生 config.yaml | — | — | [[Task 108#不算知識\|2 項]] |
| [[Task 101]] | 讓 Dropbox 不同步 SkillsGestalt 的 .git | [[Task 101#適合寫成新 topic\|1 項]] | — | [[Task 101#不算知識\|1 項]] |
| [[Task 99]] | 評估 Claude Code 直接讀 AGENTS.md 之後是否還需要 CLAUDE.md | — | [[Task 99#適合併進現有 topic\|3 項]] | [[Task 99#不算知識\|2 項]] |
| [[Task 98]] | 修正 imp-home seed 的三個缺陷 | [[Task 98#適合寫成新 topic\|1 項]] | — | [[Task 98#不算知識\|3 項]] |
| [[Task 97]] | 讓 SkillsGestalt 同時適用於 VS Code Copilot 與 Claude Code | [[Task 97#適合寫成新 topic\|3 項]] | — | [[Task 97#不算知識\|1 項]] |
| [[Task 95]] | SkillsGestalt 的 .venv，以及修正 check-skill 對 asd-ste 報的 5.1 與 6.1 | — | — | [[Task 95#不算知識\|1 項]] |
| [[Task 93]] | 縮短超過 1024 字元的 skill description，並寫出 asd-ste 的 Step 6 會啟動審核伺服器 | — | — | [[Task 93#不算知識\|1 項]] |
| [[Task 74]] | 修正 compile-skill 兩支 script 的三個缺陷 | [[Task 74#適合寫成新 topic\|1 項]] | — | — |
| [[Task 73]] | 照 keep-English 稽核改中文版的譯法：261116 版 | [[Task 73#適合寫成新 topic\|1 項]] | — | [[Task 73#不算知識\|2 項]] |
| [[Task 70]] | SKILL.md 的共用句子換成 STE template 的寫法 | [[Task 70#適合寫成新 topic\|1 項]] | — | [[Task 70#不算知識\|3 項]] |
| [[Task 69]] | 盤點 task 檔裡其他 keep-English 譯法，決定 check_tasks.py 要不要掃描 | [[Task 69#適合寫成新 topic\|1 項]] | — | [[Task 69#不算知識\|2 項]] |
| [[Task 54]] | 建立 Chore 3：定期以 check-skill 檢查每個 skill | [[Task 54#閒置時自動跑用得到的工具\|閒置時自動跑用得到的工具]] | — | — |
| [[Task 41]] | 讓 check_ste.py 提醒字典不核准的技術用字 | [[Task 41#適合寫成新 topic\|3 項]] | — | — |
| [[Task 41.1]] | 處理現有 STE 檔裡字典不核准的技術用字與標題字 | — | — | [[Task 41.1#不算知識\|1 項]] |
| [[Task 27]] | 確認在桌面版刪除 session 時是否會觸發 SessionEnd hook | [[Task 27#適合寫成新 topic\|3 項]] | — | [[Task 27#不算知識\|1 項]] |
| [[Task 24]] | 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | [[Task 24#適合寫成新 topic\|1 項]] | — | [[Task 24#不算知識\|3 項]] |
| [[Task 18.8]] | MermaidView-RSDC | — | — | [[Task 18.8#不算知識\|2 項]] |
