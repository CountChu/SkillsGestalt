# CHANGES

SkillsGestalt 的 `common` skill group 裡，會影響 Forge 的改動。
「會影響」是指：Forge 必須做點什麼，或它的檢查會從 PASS 變成 FAIL；只改措辭、不改做法的改動不記。
每一筆寫明改了什麼、commit，以及 Forge 要做什麼；新的日期在前。
Forge 以 chore [follow-gestalt](../../chores/follow-gestalt.md) 處理這裡的條目：它的執行紀錄記下處理到哪一筆，比那一筆新的就該做了。

### 2026-12-22

- **explain-findings：說「選好了」但頁面沒有存，就用建議的選項**（Task 257）：
  以前 [explain-findings](skills/explain-findings/SKILL.md) 的 Step 4 會停下，要使用者存檔；頁面上每個改動都會立刻存，所以沒有 `answers.json` 表示使用者沒有改過。
  現在它用每題建議的選項，並在回覆裡說明；write-knowledge 的 commit 那一題也一樣。
  server 沒有回應，或 `answers.json` 不能讀時，仍然先問使用者。
  Forge 要做的：
  - 不用改檔；有自己的 skill 用 explain-findings 問問題時，確認它的建議選項可以直接做。
- **`dashboard/task-knowledge.md` 的「知識更新」只顯示日期**（Task 256）：
  以前是日期加時分；時分仍在 task「6. 知識」的第一行，✅ 與 ⚠️ 的判斷不變。
  規則是 [gen_task_knowledge.md](scripts/gen_task_knowledge.md) 的規則 6。
  Forge 要做的：
  - 有 `dashboard/task-knowledge.md` 的 Forge：在 workspace 的根目錄重跑 `gen_task_knowledge.py`，再 commit 這個檔。
- **write-knowledge 每次都用 explain-findings 做 review page 讓使用者選**（Task 257）：
  [write-knowledge](skills/write-knowledge/SKILL.md) 的 Step 3 不再在對話裡列表；頁面有每個候選、看過而沒有列的內容，最後一題是要不要 commit。
  使用者存下選擇並說「選好了」之後，同一次執行接著寫；沒有候選時不做頁面。
  Forge 可以做的：
  - 要能在頁面存下選擇，電腦要有 Node.js；沒有時，在對話裡回答。
- **task 的「6. 知識」第一行記下檢查的時間與第 1–5 章的 fingerprint**（Task 256）：
  新的 [knowledge_stamp.py](scripts/knowledge_stamp.py)：`stamp` 在讀完整個 task 之後寫下這一行，`state` 印出 `current`、`stale` 或 `never`，`due` 列出該檢查的 task。
  [task-rules.md](rules/task-rules.md) 與中文版的「`6. 知識`」一節說明何時寫、何時是 stale；[check_tasks.md](scripts/check_tasks.md) 的規則 31 接受這一行。
  Forge 要做的：
  - 不用改舊的 task：沒有這一行只表示沒有人檢查過，check_tasks.py 不會 FAIL。
- **`dashboard/task-knowledge.md` 的表 1 多一欄「知識更新」**（Task 256）：
  ✅ 加時間表示最新，⚠️ 加時間表示 stale，`—` 表示從沒檢查過；規則是 [gen_task_knowledge.md](scripts/gen_task_knowledge.md) 的規則 6。
  Forge 要做的：
  - 有 `dashboard/task-knowledge.md` 的 Forge：在 workspace 的根目錄重跑 `gen_task_knowledge.py`，再 commit 這個檔。
- **新的 skill write-knowledge，從 task 挑出知識**（Task 256）：
  [write-knowledge](skills/write-knowledge/SKILL.md) 讀整個 task，和 wiki 與 rule doc 比對，在對話裡列出候選；只把使用者選的寫進「知識」那一章，再記下時間與 fingerprint。
  沒給 task 號碼時，它列出 stale 的，以及已完成而沒檢查過的 task。
  Forge 可以做的：
  - 用 `/write-knowledge Task N` 檢查 task；不必一次補完舊的 task。
- **chore write-task-knowledge 改名為 knowledge-to-wiki**（Task 256）：
  做的事不變：把 task 裡已寫好的知識寫進 LLM wiki；檔案是 [knowledge-to-wiki.md](../../chores/knowledge-to-wiki.md)，`locate.py` 找不到舊名。
  Forge 要做的：
  - 有這個 chore 的 Forge：把 `dashboard/chore-summary.md` 表裡那一列與執行紀錄的 `### write-task-knowledge` 標題改成 `knowledge-to-wiki`；舊的紀錄內文、commit 與 task 保留舊名。

### 2026-12-21

- **`dashboard/task-knowledge.md` 的表 1 列出所有 task，並多一欄 Status**（Task 255）：
  [gen_task_knowledge.py](scripts/gen_task_knowledge.py) 以前只列有知識的 task；現在每個 task 都有一列，沒有知識的三欄都是 `—`，Status 來自 task 摘要的表 3。
  比 40 寬（約 20 個中文字）的標題在 Title 欄以 `<br>` 換行，先在標點之後，再在空格處；知識的三欄不換行。
  它印出的訊息改成 `<總數> tasks, <有知識的數> with knowledge`。
  Forge 要做的：
  - 有 `dashboard/task-knowledge.md` 的 Forge：在 workspace 的根目錄重跑 `gen_task_knowledge.py`，再 commit 這個檔。

### 2026-12-19

- **chore write-task-knowledge 從一個 Forge 搬來，每個 Forge 都能把 task 的知識寫進 LLM wiki**（Task 235）：
  新的 chore [write-task-knowledge](../../chores/knowledge-to-wiki.md)：使用者要求時，用 write-topic 把 task 的「6. 知識」寫進 `{llmWikiDir}/write-topic/`，並在 task 寫回 ✅。
  新的 [gen_task_knowledge.py](scripts/gen_task_knowledge.py) 在 workspace 的根目錄執行，把每個 task 的知識寫成 `dashboard/task-knowledge.md`；規則在 [gen_task_knowledge.md](scripts/gen_task_knowledge.md)。
  Forge 要做的：
  - 要做這個 chore 的 Forge：確認 `config.local.yaml` 的 `llmWikiDir` 是存在的資料夾，跑 `gen_task_knowledge.py`，在 `dashboard/chore-summary.md` 加一列，Chore 寫純文字 `write-task-knowledge`，標題與「何時要做」照 chore 檔。
  - 原本有這個 chore 的 Forge：刪掉自己的 `chores/write-task-knowledge.md` 與 `scripts/gen_task_knowledge.py`，那一列改成純文字；執行紀錄留著。
- **C4 Dir 的 `workspace.json` 不放進 git**（Task 251）：
  Structurizr local 在 C4 Dir 寫的 `workspace.json` 只多了使用者在畫面上拖過的版面，c4 skill 不讀它，RSDC 嵌入的是 `views/*.mmd`。
  SkillsGestalt 的 `.gitignore` 在 `.structurizr/` 之後加上 `**/c4/workspace.json`，已經在 git 裡的以 `git rm --cached` 移出，檔留在磁碟上；這改掉了 2026-11-15 c4 條目「`workspace.json` 可以 commit」的說法。
  Forge 可以做的：
  - 在根目錄的 `.gitignore` 加上 `**/c4/workspace.json`，再以 `git rm --cached` 移出已追蹤的；要保留手動版面的 Forge 可以不做。

### 2026-12-17

- **task 的「不算知識」也每件事一個 `####` section，check_tasks.py 的規則 31 也檢查它**（Task 233）：
  [task-rules.md](rules/task-rules.md) 與中文版的「`6. 知識`」一節：`不算知識` 每件事寫一個 `#### <Title>`，同一件事的項目照原樣放進去，不必分成 topic 的那些組；三個 `###` 的項目都要在 `####` 裡。
  [check_tasks.md](scripts/check_tasks.md) 的規則 31：尚未開始、進行中或等待中的 task，`不算知識` 在第一個 `####` 之前有項目，也會 FAIL；訊息改成 `put each topic or matter in a section of its own`。
  Forge 要做的：
  - 跑 check_tasks.py：規則 31 列出要搬的 task，把它們的「不算知識」搬成 `####` section，以自己的 task 編號 commit。
  - 完成與取消的 task 不檢查；要一致，也可以一起搬。

### 2026-12-15

- **skill 不再支援 `run step N`；拆成兩個 command 的 skill，第一個 command 跑完就是 completed**（Task 243）：
  c4、chinese、clean-checkpoints、imp-app 與 reformat-md 拿掉 `run step N`，每次執行都做完所有的 step；[SKILL-tmp.md](templates/SKILL-tmp.md) 與每個 skill 拿掉「This skill has no `run step N` selector」那一句，[gen-skill](skills/gen-skill/SKILL.md) 不再問，`run-step-n.md` 刪掉。
  [check-skill](skills/check-skill/SKILL.md) 的 criterion 1.4 不再要 `run step N` 規則或「沒有它」的聲明，1.9 不再要示範它的 Prompt Example。
  asd-ste 的 `draft` 與 explain-findings 的 `page` 最後一步以 `--last` 存檔，和 reduce-md 的 `mark` 一樣，run record 是 `result: completed`；第二個 command 以 `--prompt` 再打開那次執行。
  Forge 要做的：
  - 呼叫這些 skill 的 prompt、筆記或 chore，拿掉結尾的 `run step N`；要重做某一步，就整次重跑。
  - 自己寫的 skill，拿掉 `run step N` 的支援與「沒有 `run step N`」那一句；check-skill 不再因為少了那一句而報 1.4。

- **compile-skill 與 gen-rsdc-skill 封存；check-rsdc 只檢查 app 的 RSDC**（Task 247）：
  skill 取消 `run step N` 之後，compile-skill 寫出的 Compiled Script 就沒有用處，gen-rsdc-skill 寫的 skill 系統 RSDC 只有 SkillCompiler-RSDC 一份；兩個 skill 搬到 `skill-groups/archived`，不再發佈。
  [check_rsdc.py](scripts/check_rsdc.py) 的預設 template 改成 gen-rsdc-app 的 `RSDC-App-tmp.md`；[check-rsdc](skills/check-rsdc/SKILL.md) 的 Step 0 不再要 `RSDC-Skill-System-tmp.md`，Step 1 遇到 header quote 寫 `[[RSDC-Skill-System-tmp]]` 的 RSDC 就說不檢查它，沒寫 template 的 RSDC 用 `RSDC-App-tmp.md`，不再問使用者。
  Forge 要做的：
  - 呼叫 compile-skill 或 gen-rsdc-skill 的 prompt、筆記或 chore，拿掉或改用 gen-rsdc-app。
  - 自己寫的 skill 系統 RSDC，check-rsdc 不再檢查；要檢查的話，改寫成 `RSDC-App-tmp.md` 的 app RSDC。

### 2026-12-14

- **reduce-md 改成 `mark` 與 `cut` 兩個 command，不再支援 `run step N`**（Task 241）：
  prompt 的第三行要寫 command：`mark` 跑 Step 0 到 Step 3，列行、標記、做 review page，最後印出下一步的 `cut` prompt；`cut` 在使用者勾選之後跑 Step 0 與 Step 4，刪行、改 twin、跑檢查，使用者答應才 commit。
  `cut` 接最新一次做好 review page、還沒 cut 過的同一份檔的執行，或第四行寫的 `{yymmdd}.{N}`；它的 prompt 記進同一個 run record。
  以前的 `done` 與 `run step 3` 都拿掉了，只有 `cut` 會刪行；[make_review.py](skills/reduce-md/scripts/make_review.py) 加 `runs --file`，以 JSON 列出一份檔的各次執行與狀態。
  term **mark** 改名 **line mark**、**item** 改名 **list item**，**candidate source** 拿掉；[SKILL.md](skills/reduce-md/SKILL.md)、README.md 與兩份中文版都已跟著改。
  Forge 要做的：
  - 呼叫 reduce-md 的 prompt、筆記或 chore 若寫了 `done`、`run step N`，或第三行沒有 command，改成 `mark` 或 `cut`。

- **explain-findings 改成 `page` 與 `answers` 兩個 command，不再支援 `run step N`**（Task 242）：
  prompt 的第二行要寫 command，source 從第三行起：`page` 跑 Step 0 到 Step 3，寫 findings、做頁面、檢查標示的行；有 question 時，最後印出下一步的 `answers` prompt。
  `answers` 在使用者回答之後跑 Step 0 與 Step 4，讀回答；它接最新一次有 question、還沒有 `step_4.yaml` 的執行，或第三行寫的 `{yymmdd}.{N}`，prompt 記進同一個 run record。
  使用者在對話裡說選好了，或直接給答案，agent 就跑 `answers`，不必再打 prompt；以文字要求 review page 的 prompt 算 `page`。
  [render_findings.py](skills/explain-findings/scripts/render_findings.py) 加 `--runs`，以 JSON 列出各次執行；[SKILL.md](skills/explain-findings/SKILL.md) 與 README.md 都已跟著改。
  Forge 要做的：
  - 呼叫 explain-findings 的 prompt、筆記或 chore 若寫了 `run step N`，或第二行沒有 command，改成 `page` 或 `answers`。

- **asd-ste 改成 `draft` 與 `replace` 兩個 command，不再支援 `run step N`**（Task 240）：
  prompt 的第三行要寫 command：`draft` 跑 Step 0 到 Step 6，寫草稿、檢查、問 commit 與 TW twin、做 review page，最後印出下一步的 `replace` prompt；`replace` 在看過 review page 之後跑 Step 0 與 Step 7，取代原檔。
  `replace` 依原檔找最新的那次執行，或第四行寫的 `{yymmdd}.{N}`；它的 prompt 記進同一個 run record。
  第三行沒有 command 的 prompt 會在寫入任何東西之前停下；以文字要求寫 STE 草稿的 prompt 算 `draft`。
  [SKILL.md](skills/asd-ste/SKILL.md)、README.md 與兩份中文版都已跟著改。
  Forge 要做的：
  - 呼叫 asd-ste 的 prompt、筆記或 chore 若寫了 `run step N`，或第三行沒有 command，改成 `draft` 或 `replace`。

### 2026-12-13

- **DodoCtl 改由 imp-app 維護，搬到 `apps/DodoCtl`；imp-dodo-ctl 封存**（Task 252）：
  DodoCtl 的原始碼、設計文件與 wireframe 從 imp-dodo-ctl 搬到 SkillsGestalt 的 [apps/DodoCtl](../../apps/DodoCtl)，以後的修改用 imp-app 的 `update` 與 `doc`；imp-dodo-ctl 搬到 `skill-groups/archived`，不再發佈。
  DodoCtl 不再用 Express：只用 Node 與 Python 的標準函式庫，不必 `npm install`；多了 `/healthz`、`start.cmd`、`README.txt` 與 unit tests。
  `app.config.json` 的 `serverPort` 改名 `port`，並多了 `python`；組裝用的 `build_app.py` 搬到 `apps/DodoCtl/build/`，它照收舊的 `serverPort`，沒給 `python` 時填 workspace `.venv` 的 Python，所以 `dodoCtl` 區塊不必改。
  Forge 要做的：
  - 組裝改用 `{python} {gestaltRoot}/apps/DodoCtl/build/build_app.py --workspace .`，取代 imp-dodo-ctl 的 `build_app.py`；`config.shared.yaml` 裡提到 imp-dodo-ctl 的註解改成 `apps/DodoCtl`。
  - 組裝會刪掉 app 目錄的 `package.json` 與 `package-lock.json`；`node_modules/` 不再用到，手動刪掉。
  - 想改用新名稱時，把 `dodoCtl.config.serverPort` 改成 `port`；兩個都寫會被擋下。
  - 組裝後重啟 AppDock：app 只在啟動時讀一次設定。

- **lint_skill.py 加 rule 17：SKILL.md 的 frontmatter 要能以 YAML 解析（FAIL）；rule 18：相鄰的兩行相同（WARN）**（Task 236）：
  [lint_skill.md](skills/check-skill/scripts/lint_skill.md) 的 rule 17 報出沒加引號而含 `": "` 或 `" #"` 的值、沒關閉的引號、沒有結尾 `---` 的 frontmatter，以及不是 mapping 的 frontmatter，附行號與 parser 的訊息；commit 的 hook 會擋下改到這種 skill 的 commit。
  rule 18 查 SKILL.md 與 README.md，不查 code block、表格分隔列、`---`／`***`／`___`、只有 `>` 的行與空白行。
  common 的 explain-findings 因此把 description 加上引號。
  Forge 要做的：
  - 對自己的 skill 跑 `lint_skill.py --all`，把 rule 17 報出的 description 加上引號。

- **check-skill 判準 1.3 反過來：step 用到的每個工具都列在 CONFIGURATION**（Task 236）：
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 1.3 不再把只有一個 step 用的工具判為 recommendation；改成 step 以路徑指名、`# CONFIGURATION` 卻沒給的工具是 recommendation。
  這取代下面 Task 184 那一筆。
  [gen-skill](skills/gen-skill/SKILL.md) 為 step 用到的每個工具在 `# CONFIGURATION` 寫一行。
  另外：1.17 不報 run-step-n.md 要放在 `# TERMINOLOGY` 的 `run step N`；1.20 要讀 script 每一處印出 step 所處理的 `[WARN]` 或 exit status 的地方；check 3 的修法要讓 frontmatter 仍能解析；5.2 也判定由 prompt 的 `\` 路徑填入的 placeholder；6.3 判定 step 用到的每個 Step 0 值與資料檔，不只 Run Number。
  Forge 要做的：
  - 下一次對自己的 skill 跑 `/check-skill` 時，step 以路徑指名的工具可能成為新的 recommendation，舊 1.3 的那一條則不再出現；照判準決定。

- **check-skill 與 check-rsdc 的 review page：沒有選擇的「直接修正」預設為套用**（Task 238）：
  兩個 `make_review.py` 的頁面把沒有選擇的直接修正的「套用」標為「（預設）」，計數多一項「預設套用」；`selections` 把它印成 `apply (default)`，並列進選取行。
  「需要你決定」的 entry 沒有選擇時仍是待定；review-status.json 不寫預設值。
  兩個 SKILL.md 的 **choice** 與套用的 step 跟著說明，中文版也改了。
  Forge 要做的：
  - 已建好、還沒套用的 review page，以 `make_review.py build` 重建才會顯示預設；不想修的直接修正要點「略過」，否則 Step 6 會套用它。

- **每個 skill 在 run record 寫出之後停下時，先以 save_step.py 加 `--stopped` 與原因存檔**（Task 237）：
  [SKILL-tmp.md](templates/SKILL-tmp.md) 與中文版的 `# MUST FOLLOW` 加了這條通則；沒有 step file 的 skill，save_step.py 只更新 run record。
  common 裡寫 run record 的 21 個 skill 都加了；asd-ste 與 gen-rsdc-skill 原有的停止規則併進通則。
  Forge 要做的：
  - Forge 自己的 skill 若寫 run record，在 `# MUST FOLLOW` 的 save_step.py 那一項之後加上同樣的兩行；下一次 `/check-skill` 的範本對齊也會指出缺少它。

- **build-bundle 不再有 Dropbox 的預設資料夾，script 也自己往上找 workspace 的根**（Task 236）：
  [build_bundle.py](skills/build-bundle/scripts/build_bundle.py) 拿掉寫死的 `~/Library/CloudStorage/Dropbox/2-Areas-I` 與 `~/Dropbox/2-Areas-I`；沒有 `--dest`，`config.local.yaml` 也沒有 `gestaltBundle` 時，以 `2` 結束，要使用者設定。
  沒給 `--root` 時，script 從目前目錄往上，找第一個 `config.yaml` 有 `skillGroups` 的目錄當根，所以從子目錄執行也可以。
  [SKILL.md](skills/build-bundle/SKILL.md) 的 description、glossary、Step 1 的 exit `2` 與 README 跟著改；`test_build_bundle.py` 有 10 個 case。
  Forge 要做的：
  - 在 Forge 的 `config.local.yaml` 設 `gestaltBundle`，否則 publish 與 pull 的最後一步 build-bundle 會停下。

- **STE 核可 check、display、copy、test 當動詞，`check_ste.py` 不再把檔名當成開頭的動詞**（Task 208）：
  [ste-custom.md](skills/asd-ste/references/ste-custom.md) 與中文版加了 4 列，把這 4 個字核可為 n 與 v，連同 -s、-ed、-ing 的字形。
  [check_ste.py](skills/asd-ste/scripts/check_ste.py) 的 `is_instruction` 把含底線的字與帶副檔名的檔名當成一個名詞，例如 `check_rsdc.py writes …` 是描述，不是指令；新的 `test_check_ste.py` 驗證它。
  以這 4 個字開頭的句子現在算指令，句長上限是 20 字，不再是 25 字。
  Forge 要做的：
  - `depends_on.py check` 會把每個 STE 檔報成 CHANGED：照 ste-custom.md 開頭的說明，當天最後跑一次 `draft.py recheck`，修好它列出的 `[FAIL]`，再 commit 它記下的。

- **兩份 RSDC template 跟上 `data-types.md`：前一次執行的紀錄**（Task 253）：
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與 [RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 和中文版的 2.2 各加兩句：只讀取前一次執行寫下的紀錄時，它是 external input；讀寫表的 **Written by** 在括號裡寫出前一次執行的寫入者，並說明這次執行怎麼找到它。
  四份檔重記了 `[[data-types]]` 的指紋；之前 `check_rsdc.py --template` 的 rule 5 FAIL，gen-rsdc-app 與 gen-rsdc-skill 會在 Step 0 停下。
  Forge 要做的：拉這一版就好；Forge 自己的 RSDC 若記著舊的 `[[data-types]]` 或 template 指紋，下次 doc 或 check-rsdc 時照新的兩句讀過再重記。

- **check-skill 的 `scan_skill.py` 修正三種事實：別份文件的 step、句首的動詞、較長 term 裡的字**（Task 223）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 只有在檔案把一個粗體名稱或 code span 寫在 Step N 與斜體標題之前時，才把該名稱後的 Step N 當成別份文件的 step；其他名稱後的往後提改列為 `forward_references`。
  一般的行或清單項的第一個字當成指令的動詞，不再組成 `undefined_names` 的名稱，例如 Confirm Node。
  較長的 glossary term 或檔名之內的字，不再算短 term 的 `used`，例如 lifecycle record 與 `lifecycle.py` 裡的 lifecycle。
  [SKILL.md](skills/check-skill/SKILL.md) 的 Step 2 與 [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 1.7、§4 跟著改。
  Forge 要做的：
  - 下一次 `/check-skill` 時，留意新出現的 1.7 forward reference 與 4.5 unused term：一個 term 的用處若都在較長的 term 或檔名裡，現在會列為 unused。

- **publish 多了 scan `secrets`：用 detect-secrets 找明文密碼，允許清單只存 hash**（Task 226）：
  [publish_snapshot.py](scripts/publish_snapshot.py) 的 `SCANS` 多了 `secrets`；它用 detect-secrets 與 [secret_plugins.py](scripts/secret_plugins.py) 的 `NotePasswordDetector`，找 note 裡寫在 password 或「密碼」等字後面的值，以及 `/pass:` 選項的值。
  finding 只寫檔、行號與種類，不寫值；`check --allow-secrets` 把看過、確定不是密碼的命中的 SHA-1 寫進根目錄的 `secrets-allow.shared.json`，`publish:` 的 `secretsAllow:` 可以改這個路徑。
  [requirements.txt](requirements.txt) 多了 detect-secrets 1.5.0 與它依賴的套件。
  Forge 要做的：
  - 以 `{python} -m pip install -r {skillGroups.common}/requirements.txt` 裝 detect-secrets。
  - 想擋明文密碼時，在 `publish:` 的 `scans:` 加上 `secrets`，跑 `check`；看過每個 finding，確定不是密碼的，以 `check --allow-secrets` 加進允許清單並 commit 它。
  - 沒有 `scans:` 的 Forge 用預設，預設現在包含 `secrets`：沒裝 detect-secrets 時 `check` 會停下並說明怎麼裝。

- **keep-English list 換成 261212 版：加了 task、sub task、chore、session、vault、wikilink 與 git 的 4 個詞**（Task 63）：
  [tw-keep-english.md](references/tw-keep-english.md) 與中文版加了 10 列：task、sub task、chore、session、vault、wikilink、git stage、git index、git blob 與 git HEAD；git 的 4 個詞在 Term 欄加上 git，和 RSDC 的 stage 分開。
  Flagged 是：chore 的「雜務」、session 的「工作階段」與「會話」、vault 的「保險庫」與「筆記庫」、wikilink 的「維基連結」；其他的寫 —。
  Forge 要做的：
  - 做 keep-English 稽核的 chore：twin 裡這些譯法改回英文。
  - `check_tasks.py` 的 rule 17 也掃 task 檔：task 檔寫了這些 Flagged 的譯法就 FAIL；把詞改回英文，或照 rule 17 的例外把譯法放進「」。

### 2026-12-12

- **check-skill 加判準 1.25 MUST FOLLOW and the steps：step 要做到 `# MUST FOLLOW` 與 `# Workflow` 開頭對 run、command 或 step 說的事**（Task 156）：
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 §1 加了 1.25：在 Workflow 允許的路徑上，step 做了規則禁止的事，或沒做規則承諾的事，是 issue；Workflow 或 gate 擋下的路徑不算；1.4、1.22、6.4 已管的承諾與 glossary 裡的規則不由它判斷。
  Forge 要做的：
  - 下一次對自己的 skill 跑 `/check-skill` 時，可能多出 1.25 的 issue；照判準決定改規則還是改 step。

- **check-skill 判準 1.13 也判 SKILL.md 連到、README 沒宣告的檔**（Task 140）：
  `scan_skill.py` 的 `readme_shape` 多了 `unlisted_links`；[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 1.13 把沒有經由已宣告的檔追蹤的判成 recommendation。
  Forge 要做的：
  - 下一次跑 `/check-skill` 時，可能多出這一條 recommendation；照判準在 README 的 header quote 與 Tracked Dependencies 宣告那個檔，或下次改到那個 skill 時再補。

- **check-skill 判準 2.4 也判 twin 的字面連結；pairing line 以檔名連回**（Task 140）：
  `scan_skill.py` 多了 `twin_literal_group_links`，列出 skill directory 下每個 `-tw.md` twin 中把 `skill-groups/...` 寫死的連結；[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 2.4 把它們判成 recommendation。
  [SKILL-tmp-tw.md](templates/SKILL-tmp-tw.md) 與 common 的 SKILL-tw.md 的 pairing line 都改成 `[SKILL.md](SKILL.md)`。
  Forge 要做的：
  - 自己的 skill 若有 twin 的 pairing line 寫成 `](skill-groups/...)`，改成以檔名連回；下一次跑 `/check-skill` 時，其他這種連結會以 recommendation 報出來。

- **check-skill 判準 1.3：只有一個 step 用的工具列在 CONFIGURATION 是 recommendation**（Task 184）：
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 1.3 加一句：那個 step 以路徑指名它；Step 0 檢查檔在不在，不算用到。
  Forge 要做的：
  - 下一次對自己的 skill 跑 `/check-skill` 時，可能多出這一條 recommendation；照判準決定要不要把工具搬進用它的 step。

- **check-skill 加判準 1.24 Step titles：step 的標題要說出它的主要動作**（Task 184）：
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 §1 加了 1.24：標題說了 step 沒做的事，或 step 的主要動作（寫的檔、commit、問使用者）標題沒說，都是 recommendation；只檢查或記錄產出的 script、有條件才做的修正、使用者的工作與另一個 skill 的工作不算；Step 0 不在此列。
  Forge 要做的：
  - 下一次對自己的 skill 跑 `/check-skill` 時，會多出 1.24 的 recommendation；照判準決定改不改標題。

### 2026-12-10

- **explain-findings 能問問題：finding 加選項，review_server.js 存回答，Step 4 讀回答；AGENTS-tmp.md 的 Questions 提到它**（Task 232）：
  [render_findings.md](skills/explain-findings/scripts/render_findings.md)：findings.yaml 的 finding 可加 `options`（第一個是建議），`where` 與 `fix` 改成選填，`n` 不可重複；有選項的頁面多了選項、補充欄、全部選建議與「存下目前的選擇」按鈕；不能存時請使用者在 chat 說出選擇；`--answers` 讀 `answers.json`。
  新的 [review_server.js](skills/explain-findings/scripts/review_server.js) 在 port 8793 服務 `checkpoints/explain-findings`，寫 `answers.json`，`/src` 顯示原文檔並標出行。
  [explain-findings/SKILL.md](skills/explain-findings/SKILL.md) 加了 Prompt 4（「給我 review page」）、Prompt 5（`run step 4`）與 Step 4 - Read the answers。
  有選項的 finding 必須有 `explain`：較長的白話解釋，頁面上收在「白話解釋」按鈕下，可用 `####` 小標題、表格、清單與 code block。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Questions 加一句：使用者要 review page 時，用 explain-findings 問，每題給選項。
  Forge 要做的：
  - 跑 `gen_config.py`，讓 AGENTS.md 有新的那一句。
  - 要存回答，電腦要有 Node.js；沒有時使用者在 chat 說出選擇。
  - port 8793 已被別的程式用時，用 explain-findings 問問題前先停掉它。

- **task 的「6. 知識」每個 topic 一個 `####` section，check_tasks.py 加規則 31**（Task 227）：
  [task-rules.md](rules/task-rules.md) 與中文版的「`6. 知識`」一節：`適合寫成新 topic` 每個新 topic 寫一個 `#### <Title>`，不再寫 `- 題名：` 那一項；`適合併進現有 topic` 每個現有 topic 也寫一個 `#### <Title>`，第一項是 `- 併進 [[<Title>]]`。
  section 裡依主題分組，用 sub item，最後一組是 `- 來源：`；操作的程序寫成編號的 steps，指令放在 code block，結果與注意是 block 下面的 sub item；寫進 topic 之後，第一項改成 `- ✅ 已寫進 [[<Title>]]` 或 `- ✅ 已併進 [[<Title>]]`。
  [check_tasks.md](scripts/check_tasks.md) 的規則 31：尚未開始、進行中或等待中的 task，這兩個 section 在第一個 `####` 之前有項目，或 `## 6. 知識` 在三個 `###` 之前有項目，就 FAIL；完成與取消的 task 不檢查。
  Forge 要做的：
  - 跑 check_tasks.py：規則 31 列出要搬的 task，把它們的「6. 知識」照 task-rules.md 搬成新格式，以自己的 task 編號 commit。
  - 沒搬之前，hook 的規則 10 會擋下改到 task 的 commit。

### 2026-12-06

- **imp-dodo-ctl：前置過時也擋下**（Task 225）：
  前置通過今天的檢查之後，DodoCtl 沿本 app 設定的 `requires` 往上查；鏈上較上游的任務在要求它的任務之後 pass，`POST /api/run` 回 `409`，原因寫出那一環（[DodoCtl-RSDC](skills/imp-dodo-ctl/references/DodoCtl-RSDC.md) 2.12）。
  例如 `crawl_1` 重跑之後，`signals` 要等 `crawl_2` 與 `crawl_3` 也重跑。
  Forge 要做的：
  - 有 dodo 控制頁的 Forge 執行 `build_app.py`，再重啟 AppDock；設定不必改。

### 2026-12-05

- **check-skill 的 criterion 4.8 先比定義的種類，再比字句，並逐對判斷**（Task 207）：
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 criterion 4.8 補了兩句：部分對整體、檔案對目錄、一個對一組是不同種類，不是同一個東西換句話說；`others` 有多個定義時，每一對各自判斷。
  原因是同一份 facts，一次 run 把「設計文件的四個部分」與「一份設計文件」當成換句話說而漏判，另一次才判出。
  Forge 要做的：
  - 下一次對 skill 跑 `/check-skill` 時，4.8 可能多報這種名稱；把定義改成與其他 skill 同一種東西，或改名。

- **另一個 skill 或文件的 step 放在引號之間，check-skill 就不把它當成 forward reference**（Task 207）：
  [skill-writing.md](rules/skill-writing.md) 與中文版的規則從 script 擴大到 step：寫出另一個 skill 或文件的 step 時，寫成 `"Step 5"`，例如 `as "Step 5" of **c4/SKILL.md** tells`。
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `forward_references` 與 [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的 rule 9 略過引號之間的 Step N，也略過這個 skill 沒有那個編號的 Step N；略過的放進 `other_document_steps`，附上 `reason`。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 criterion 1.7 補了說明：`no_such_step` 的一筆若沒有寫出別的文件，就是寫錯的 step 編號。
  Forge 要做的：
  - 自己的 skill 若在 step 裡寫了另一個 skill 或文件的 Step N，而且名稱不在它前面，改成放在引號之間。

- **check-skill 的 `unused_terms` 不再把 frontmatter 與 Prompt Examples 算成用法**（Task 207）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 算 glossary 與 `# CONFIGURATION` 的 term 有沒有用到時，只看 body；description 與 `# Prompt Examples` 裡的用法不記進 `used` 與 `variants`。
  所以只在 description 或使用者 prompt 出現的 term 會列進 `unused_terms`，例如 reduce-md 的 **candidate source**。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 criterion 4.5 補了一句說明。
  Forge 要做的：
  - 下一次對 skill 跑 `/check-skill` 時，4.5 可能多報這種 term；在 body 用上它，或拿掉它的定義。

- **check-skill 的新準則 5.9 找出單引號包住、裡面有雙引號的指令參數**（Task 207）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 多了 `commands.quoted_arguments`：`SKILL.md` 與 skill 的 Markdown reference（twin 除外）裡，code span 或 fence 中的指令，每一個像 `--json confirmed='["a", "b"]'` 的參數。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版加上 5.9 Argument quoting：這是 issue，因為 Windows PowerShell 5.1 會去掉內層雙引號；修法是把值放進檔案，例如 save_step.py 的 `key=@<file>`；`'[]'` 這種沒有雙引號的值不算。
  Forge 要做的：
  - 下一次對 skill 跑 `/check-skill` 時，5.9 可能報出這種參數；照 finding 改成從檔案讀值。

- **save_step.py 的 `--json` 與 `--append` 可從檔案讀 JSON**（Task 207）：
  [save_step.py](scripts/save_step.py) 的值可以寫成 `key=@<file>`，從檔案讀 JSON；檔案放在該次執行的 Working Dir，名稱是 `step_<N>-<key>.json`，路徑從目前目錄算起，和 `--summary` 一樣。
  原因是 Windows PowerShell 5.1 把參數交給 Python 時會去掉內層雙引號，所以 `--json confirmed='["a", "b"]'` 在 bash 可以、在 PowerShell 5.1 會失敗。
  [save_step.md](scripts/save_step.md) 與中文版的 rule 8、rule 9 與例子都改了；`true`、`3`、`[]` 這種沒有文字的值仍可直接寫。
  Forge 要做的：
  - 自己的 skill 若在 `--json` 或 `--append` 的參數裡用單引號包住含雙引號的 JSON，改成先寫檔、再給 `key=@<file>`。

- **check-skill 找出用了 Run Number、圖上卻沒有從 Step 0 畫實線過來的 step**（Task 207）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `dataflow` 多了 `run_number_reads_not_drawn`：Step 0 之後的 step，自己那一節在 save_step.py 的存檔之外寫了 `{yymmdd}.{N}` 或 `--run`，Dataflow 卻沒有實線從 Step 0 寫出的資料連到它，就列出它與那幾行。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 criterion 6.3 多一句：讀這個 fact，沒有從 Step 0 讀值的地方畫來的箭頭就是 issue。
  Forge 要做的：
  - 下一次對 skill 跑 `/check-skill` 時，criterion 6.3 可能多報出少畫的箭頭；照 finding 加上實線，或在 review 中略過。

- **check-skill 也找出 `# CONFIGURATION` 的 term 被直接寫成路徑的地方**（Task 207）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 對 `terms_defined_in_configuration` 的每一項，取定義開頭反引號裡的路徑或檔名作 `literals`，再把 glossary、`CONFIGURATION` 與 frontmatter 之外直接寫出它的每一行記成 `literal_uses`，例如 **Checkpoints** 與 `checkpoints\`。
  開頭是指令或副檔名（例如 `rg`、`.md`）的不算；名稱本身是檔名的（例如 **save_step.py**）也不算；更長的名稱或底下的子路徑（例如 `clean-checkpoints\`、`checkpoints\demo\`）不算一次用法。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 criterion 4.1 多一句：這些用法照 glossary 的字面名稱來判斷。
  Forge 要做的：
  - 下一次對 skill 跑 `/check-skill` 時，criterion 4.1 可能多報出把路徑寫死、沒用 term 的地方；照 finding 改成 term，或在 review 中略過。

### 2026-12-04

- **check-skill 只跑部分 criterion 時，dashboard 不再蓋掉完整 check 的結果**（Task 211）：
  [update_dashboard.py](skills/check-skill/scripts/update_dashboard.py) 遇到縮小範圍的 `--result`，持有完整結果的那一格保留它，縮小的結果以附註接在後面，例如 `❌ 5 · 1 (4.8: ✅ 0 · 0 2026-12-04)`；之後的完整 check 拿掉附註。
  一列的 Checked 只跟完整 check 走；只有縮小 check 的 run 不為沒有列的 skill 加一列。
  Forge 要做的：
  - 下一次 `/check-skill` 改寫 `dashboard/skills.md` 時，圖例會多一句；之前被縮小 check 蓋掉的格子不會自己恢復，要再跑一次完整的 check。

- **新 skill 預設沒有 `run step N`；保留的 skill 要在 Step 0 寫清楚怎麼接續**（Task 221）：
  [SKILL-tmp.md](templates/SKILL-tmp.md) 與中文版拿掉 `run step N` 的 term、MUST FOLLOW 的規則與 `run step 0` 的例子，改成「This skill has no `run step N` selector — each run does all the steps.」；自然語言的例子從 Prompt 3 變成 Prompt 2。
  [gen-skill](skills/gen-skill/SKILL.md) 的 Step 1 在新 skill 有 step file 時問要不要 `run step N`，預設不要；要的話，Step 3 照新的 [run-step-n.md](skills/gen-skill/references/run-step-n.md) 加上 term、規則、例子，以及 Step 0 的接續做法：不拿新的 Run Number，用這個 skill 最後一個 run，Step N 第一次存檔帶 `--run`、`--prompt` 與 `--model`。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 criterion 4 多兩句：保留 `run step N` 的 skill，Step 0 沒寫怎麼接續，是 issue。
  Forge 要做的：
  - 已經有 `run step N` 的 skill 不必立刻改；下次對它跑 `/check-skill` 時 criterion 4 會報出來，再決定照 run-step-n.md 補上接續做法，或拿掉 `run step N`。
  - 記錄 SKILL-tmp.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **README-tmp.md 的 Dataflow 圖例不再說每個 step 把時間加進 run record**（Task 221）：
  [README-tmp.md](templates/README-tmp.md) 與中文版的圖例原本寫「Each step also adds its time and its AI model to the run record」，但 [save_step.md](scripts/save_step.md) 說 run record 不記每個 step 的時間；改成「The skill also writes the run record, and the diagram does not show this record.」。
  照抄這句的 build-bundle、explain-findings、ask-note 與 reduce-md 的 README 跟著改。
  Forge 要做的：
  - Forge 的 skill 的 README 若照範本寫了這句，改成新的句子；有中文版的，用 chinese skill 改。
  - 記錄 README-tmp.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **check-skill 修正 3 個 checker 誤判；script 寫別的文件的 step 時加雙引號**（Task 216）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `step_saves` 只認三種存檔的行：加粗的 **save_step.py** 或 **step saver**、帶 `--new-run` 或 `--step` 的 save_step.py 指令，與「- Save `step_N.yaml` with save_step.py」；只描述 save_step.py、在 Step 0 給它路徑、只帶 `--next-k` 的行不再算存檔。
  `named_data_files` 不列沒有 step 提到的 skill group 的檔、twin 與 `step_{N}.yaml`；step 裡沒有的 `{X}` 代表任何名稱。
  `script_step_references` 不列雙引號緊貼的 `"Step N"`；[skill-writing.md](rules/skill-writing.md) 與中文版多一條規則：script 寫出另一個 skill 或文件的 step 時，把它放在雙引號之間；[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的 1.4、1.15 與 1.19 跟著說明。
  [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的 rule 6 與 rule 15 的訊息，被檢查的 skill 的 Step 0 改寫成 `"Step 0"`。
  [data-types.md](references/data-types.md) 與中文版多一條例外：一次 run 只讀取前一次 run 寫的 record 時，它是這次 run 的 external input；criterion 6.5 跟著說明，圖例沒寫是哪個 step 寫的、這次 run 怎麼找到那次 run，是 recommendation。
  criterion 1.4 多一句：一個 step 要執行自己寫 run record，例如 `result: stopped`，而不用 save_step.py，是 issue。
  `paths_after_configuration` 與 `names_after_configuration` 同一行完全相同的筆只列一次。
  Forge 要做的：
  - Forge 的 script 若寫了另一個 skill 或文件的 `Step N`，下次對它跑 `/check-skill` 時 1.19 會報出來；照報告加上雙引號。
  - Forge 的 skill 若讀上一次 run 留下的檔，把它畫成 external input，並在圖例寫出是哪個 step 寫的、這次 run 怎麼找到那次 run。
  - Forge 的 skill 若叫執行自己寫 run record，改成 save_step.py 加 `--stopped` 或 `--last`。
  - 記錄 skill-writing.md、checking-criteria.md 或 data-types.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **新 skill explain-findings：把問題清單整理成附原文的 HTML**（Task 220）：
  [explain-findings](skills/explain-findings/SKILL.md) 讀一份問題清單，例如 task 檔、一次 run 的檔案，或 prompt 裡的清單，為每件事寫白話說明、在哪裡與修法，並選出它所說的行。
  [render_findings.py](skills/explain-findings/scripts/render_findings.py) 從目前的檔案或 git 的舊版讀出這些行，寫出 `findings.html`：Markdown 有格式、程式碼有顏色、每行有行號、問題行是黃底；Step 3 再逐行確認黃底行。
  它寫在 `checkpoints/explain-findings/{yymmdd}.{N}/`，沒有 MD report，也沒有 twin；`findings.yaml` 的格式見 [render_findings.md](skills/explain-findings/scripts/render_findings.md)。
  Forge 要做的：
  - 不必做什麼；要用時以 `/explain-findings <task 檔或清單>` 執行。
  - `dashboard/skills.md` 由 check-skill 寫的 Forge，下次對 common 跑 `/check-skill` 時會多一列 explain-findings。

- **imp-dodo-ctl：前置 task 與執行紀錄**（Task 219）：
  DodoCtl 把從頁面點的整個 task 記在 app dir 的 `.doit-db/records.json`，經巢狀 `doit` 呼叫到達的設定中檔案的 task 也記。
  app config 多兩個可省略的 key：`doDoFiles` 項目的 `requires`（task → 前置清單）與 `peerApps`（其他 DodoCtl 的目錄，它們的紀錄也算）。
  前置沒有紀錄、正在跑、上次失敗、被中斷、或今天沒有 pass 時，`POST /api/run` 回 `409`，頁面顯示 `Blocked` 與 Run anyway（[DodoCtl-RSDC](skills/imp-dodo-ctl/references/DodoCtl-RSDC.md) 2.12）。
  Forge 要做的：
  - 有 dodo 控制頁的 Forge 執行 `build_app.py`，再重啟 AppDock；不加 `requires` 時，行為不變。
  - 要檢查順序的 Forge 在 `config.shared.yaml` 的 `dodoCtl.config` 加 `requires`，前置在別的控制頁時再加 `peerApps`，然後執行 `gen_config.py` 與 `build_app.py`。

- **新 skill imp-dodo-ctl：通用的 dodo 控制頁**（Task 218）：
  [imp-dodo-ctl](skills/imp-dodo-ctl/SKILL.md) 由 InvestForge 的 imp-inv-ctl 搬來，app 叫 DodoCtl；每個 Forge 以自己的名稱組裝一份。
  skill config 不在 skill 裡，而是 Forge 的 `config.shared.yaml` 的 `dodoCtl` 區塊（`appDir` 與 `config`），`gen_config.py` 把它放進 `config.yaml`，[build_app.py](skills/imp-dodo-ctl/build_app.py) 讀它。
  app config 多一個 key `title`，頁面的標題與 server 的啟動訊息用它，`GET /api/app` 給它；頁面又認 `?file=`：設定中的 `path` 才換檔，否則是第一個檔。
  Forge 要做的：
  - 要有 dodo 控制頁的 Forge，在 `config.shared.yaml` 加 `dodoCtl`，執行 `gen_config.py` 與 `build_app.py`，在 app dir 放 `node_modules/`，再以 `register_apps.py` 掛到自己的 dock。
  - 用過 imp-inv-ctl 的 Forge（InvestForge）把它的 skill config 搬進 `dodoCtl`，拿掉 `.claude/skills/imp-inv-ctl`。

- **`# CONFIGURATION` 指向單一檔案的名字改用檔名**（Task 217）：
  [SKILL-tmp.md](templates/SKILL-tmp.md) 與中文版的 `{TOOL_1}` 行改成 `` - **{TOOL_1_FILE}** — `{TOOL_1_PATH}`. ``，**Step saver** 改成 **save_step.py**，正文的 **step saver** 也改成 **save_step.py**。
  gen-skill Step 3 寫 `# CONFIGURATION` 時，名字用工具的檔名，例如 **DFD.md**，glossary 裡代表一個 script 或資料檔的 term 也用檔名，例如 **gate.py**；另一個 skill 的 `SKILL.md` 帶 skill 目錄，例如 **chinese/SKILL.md**；給多個檔或目錄的行，例如 Working Dir，保留自己的名字。
  gen-skill 與 check-skill 自己的 `# CONFIGURATION`、正文、README 與中文版跟著改；gen-skill 的 Step 2 改名為「Step 2 - Copy SKILL-tmp.md」，check-skill 的 Step 5 改名為「Step 5 - Update skills.md」。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版：1.3 把同一個檔的其他名字，例如 **DFD notation**，列為 recommendation；4.1 把檔名當成 term 本身；4.8 不比較名字是檔名的行。
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `cross_skill_terms` 不再列名字是檔名的 `# CONFIGURATION` 行；[test_scan_skill.py](skills/check-skill/scripts/test_scan_skill.py) 多 4 個案例。
  Forge 要做的：
  - 對 Forge 的 skill 跑 `/check-skill` 時，1.3 可能多報 `# CONFIGURATION` 裡沒用檔名的名字，以及 glossary 裡代表一個 script 或資料檔、卻沒用檔名的 term，例如 **Gate**；照報告把名字與正文改成檔名。
  - 記錄 SKILL-tmp.md、checking-criteria.md 或 check-skill、gen-skill 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

### 2026-12-03

- **check-skill 修正 8 個 checker 缺陷：criterion 1.4 也查每個 step 的存檔與 `--last`**（Task 214）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `template_shape` 多兩個 fact：`step_saves` 列出每個 step 寫出 step saver 的行，與它是否給了 `--last` 或 `--stopped`；`named_data_files` 列出 `# MUST FOLLOW` 與 `# CONFIGURATION` 在反引號裡給的每個檔名，與段落中寫出它的 step，`{K}` 與 `K` 算同一個名稱。
  `scripts_named_but_missing` 不再列 `__` 開頭的名稱與另一個 skill 的 `scripts/` 裡的 script；`scripts_on_disk_not_named` 不再列 `test_*.py`；`run_by_steps` 也算段落中寫出 glossary 粗體 term 的 step，那個 term 的定義以 script 開頭。
  [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的 rule 13 比較前拿掉 `{` 與 `}`，step 的 `reverse-{K}-x.txt` 與 README tree 的 `reverse-K-x.txt` 不再給 `[WARN]`。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版：1.4 沒有存檔的 step、結束一次執行的路徑最後一個 step 沒有 `--last`，都是 issue；1.15 也讀 `named_data_files`；1.16 不報沒有 step 執行的 test script；1.19 認得 glossary term；5.7 也讀 README 的「When the Skill Is Changed」，在系統暫存目錄的測試執行，或不在 `AGENTS.md` 的「Test Apps」所說地方的測試 app，是 recommendation；6.6 不報 Workflow 把每次執行導向一個 step 時、從不在同一次執行裡跑的兩個 step。
  新增 [test_scan_skill.py](skills/check-skill/scripts/test_scan_skill.py)；check-skill 的 SKILL.md、README.md、lint_skill.md 與中文版跟著改。
  Forge 要做的：
  - 對 Forge 的 skill 跑 `/check-skill` 時，1.4 可能多報少了存檔或 `--last` 的 step，5.7 可能多報 README 裡在系統暫存目錄的測試執行；照報告決定改不改。
  - Forge 自己讀 facts 檔的 script，若照 key 列出 `template_shape`，會多看到 `step_saves` 與 `named_data_files`。
  - 記錄 checking-criteria.md、lint_skill.md 或 check-skill 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **step saver 擋下存進別人那次 run 的 Step 0**（Task 214）：
  [save_step.py](scripts/save_step.py) 的 rule 11：`--step 0` 不帶 `--prompt` 時，run record 必須是 `result: stopped`，且 `stopped_at` 是 `step_0` 或 `step_1`，否則 FAIL，exit 2，什麼都不寫。
  rule 12：run record 是 `completed`，存檔又沒帶 `--prompt` 或 `--last` 時，印出 `[WARN]`，照樣寫入，run 會變成 `stopped`。
  [save_step.md](scripts/save_step.md) 與中文版加上這兩條規則；check-skill 的 Step 6 與中文版明寫 `--last`。
  Forge 要做的：
  - Forge 的 skill 在 Step 0 之外再存 `--step 0`，或以 `run step N` 接續舊的 run 時，確認那次存檔帶 `--prompt` 與 `--model`；否則它會 FAIL。
  - Forge 的 skill 在最後一個 step 之後還有 step，例如套用使用者選的條目，確認它的存檔帶 `--last`；否則它會給 `[WARN]`，run record 變成 `stopped`。

- **一個名稱只能是一個 skill 或一個 chore**（Task 204）：
  [locate.py](scripts/locate.py) 找到兩個同名的 skill、同名的 skill 與 chore，或兩個同名的 chore，就以 rule 6 FAIL，exit 2，列出每一個；不再印 `also` 行，也一定查 `agencies` 的 chore。
  Forge 的 skill 與 `common` 的 skill 同名，也算。
  [locate.md](scripts/locate.md) 與中文版、gen-skill Step 7 與中文版跟著改；AGENTS-tmp.md 刪掉「A request that gives the name of a skill is not a chore.」。
  Forge 要做的：
  - 跑 `gen_config.py`，讓 AGENTS.md 跟上。
  - 對 Forge 的每個 skill 與 chore 跑 `locate.py <name>`；FAIL 的，把 Forge 自己的 skill 或 chore 改名，再改連到它的檔案。

### 2026-12-02

- **reduce-md 不再刪掉一條規則的所有出處，也不刪 keep 的子項**（Task 209）：
  [make_review.py](skills/reduce-md/scripts/make_review.py) 找出出處鏈：一行 cut-restated 或 cut-enforced 的出處在目標檔裡也被刪，且出處的出處也沒留下時，規則就從檔裡消失；預設的勾不留下這種行，review page 即時標紅，`selections` 列出它們。
  [apply_cuts.py](skills/reduce-md/scripts/apply_cuts.py) 遇到這種刪除就拒絕，什麼都不改；刪掉編號清單的一項之後，把留下的項目重新編號。
  底下有 `keep-*` 行的清單項第一行不能再勾，`selections` 說出每個略過的勾的原因。
  reduce-md 的 SKILL.md、README.md 與中文版跟著改。
  Forge 要做的：
  - 用舊版 reduce-md 刪過檔案的 Forge，對每一次 run 跑 `make_review.py selections --run <run>`；它對當時的勾列出 `refused`（帶走 keep 行的勾）與 `rule lost` 的行，把其中該留的規則從那次 commit 之前的檔放回。

- **check-skill 的 criterion 4.8 找出跨 skill 的撞名**（Task 139）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 在 facts 檔的 `terminology.cross_skill_terms` 列出被檢查的 skill 與 `skillGroups` 下另一個 skill 都定義的名稱，讀 glossary 兩節與 `# CONFIGURATION`，跳過 SKILL-tmp.md 定義的名稱與只給路徑的行。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的 check 4 加第 8 項：同一個東西的兩個定義互相矛盾，或一個名稱指不同種類的東西，是 recommendation；各 skill 自己的同類東西，例如 **Gate**，以及意思一致的換句話說，例如 **structurizr**，不報。
  check-skill 的 SKILL.md、README.md 與中文版跟著改。
  Forge 要做的：
  - 對 Forge 的 skill 跑 `/check-skill` 時，check 4 也會比對 Forge 的 skill group 與 `common` 的 skill；看到 4.8 的 recommendation，決定改名或寫成一樣的定義。
  - 記錄 checking-criteria.md 或 check-skill 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **gen-rsdc-app 修正 check-skill run 261202.1 的 finding**（Task 206）：
  [gen-rsdc-app/SKILL.md](skills/gen-rsdc-app/SKILL.md) 與中文版宣告只在 macOS 與 Linux 執行，Step 0 在 Windows 上停下，因為 Step 1 執行的 c4 skill 不在 Windows 執行。
  Step 0 改用 `check_rsdc.py --standard --template` 檢查 design template 與它的 twin 跟上 RSDC standard，不再用 `depends_on.py check`，因此 STE 檔的改動不再讓它停下。
  Step 0 也從一句話的 prompt 找出各項，並說每個指令都在 workspace 根目錄執行；README 與中文版照著改。
  glossary 與 Step 3 刪掉重抄 MUST FOLLOW、step、RSDC standard 與 design template 的規則句，Step 2 照 c4 skill 的 Step 5 重新 export view，不再抄它的做法。
  description 說它會提議 commit 這一對、會改 C4 model 的名稱；`step_3.yaml` 存每項 finding 的三欄；README 的 Dataflow 把進入 record 的箭頭畫成藍色，並畫出 Step 3 讀指紋的 STE 來源檔。
  再查一次之後，glossary 不再說輸入在 prompt 的第幾行，Step 2 只做 c4 skill Step 5 的移除與 export，不寫 c4 那次執行的 step file 與 run record。
  第三次查之後，app name 照 imp-app 從 app dir 推導，prompt 第三行的名稱不同就停下；prompt 沒指名 output dir 時用 `{app dir}\docs\`；Step 2 在 `step_1.yaml` 的 view 沒有檔案時停下。
  第四次查之後，glossary 的 RSDC 改成一份四章的設計文件，與 check-rsdc 和 gen-rsdc-skill 一致；output dir 的預設值只寫在 Step 0。
  Forge 要做的：
  - Forge 在 Windows 上用 gen-rsdc-app 的，改在 macOS 或 Linux 上執行。
  - 直接執行 gen-rsdc-app 的，prompt 第三行寫 app dir 最後一段去掉 `-app` 的名稱，否則 Step 0 會停。

- **clean-checkpoints 修正 check-skill run 261201.3 的既有 finding**（Task 202）：
  [clean-checkpoints/SKILL.md](skills/clean-checkpoints/SKILL.md) 照 template 補 `run step 0` 與其他 `run step N` 的兩句，Step 1 與 Step 3 的指令改用斜線，Step 3 說 `recycle` 以 `2` 結束時怎麼辦。
  它改說只有 `list` 只用標準函式庫，並用已定義的 Step file、Workspace configuration 與 Checkpoints；[clean_checkpoints.py](skills/clean-checkpoints/scripts/clean_checkpoints.py) 的說明同樣改。
  [test_clean_checkpoints.py](skills/clean-checkpoints/scripts/test_clean_checkpoints.py) 以 try/finally 刪暫存目錄，test 中途出錯也刪。
  check-skill run 261202.3 之後，Step 0 照 template 在沒有 `.venv` 時停下，不再改用 `python`；`step_2.yaml` 的 `confirmed` 以 `--json` 交給 step saver；README 的 Dataflow 從 `step_0.yaml` 到 Step 1、Step 2 與 Step 3 都是實線。
  Forge 要做的：
  - 不用改設定；Forge 自己的 skill 若照舊的 `SKILL.md` 寫了反斜線的指令，改成斜線。
  - 沒有 `.venv` 的 Forge 照 forge-setup.md 的第 3 步建立，否則 Step 0 會停。

- **gen-rsdc-skill 只在 macOS 與 Linux 執行，Step 6 改成指向 c4 的規則**（Task 201）：
  [gen-rsdc-skill](skills/gen-rsdc-skill/SKILL.md) 與中文版的 MUST FOLLOW 加一條：本 skill 只在 macOS 與 Linux 執行，因為 Step 5 的 c4 skill 不在 Windows 執行；Step 0 在 Windows 上停止，Step 12 不再給 `Stop-Process`。
  Step 6 不再自己寫 c4 怎麼命名、更新時保留什麼與 export 的指令，改成指向 `c4-modeling-rules.md` 的「Updating a Workspace File」與 c4 的 Step 5；Step 12 加上 Gate 以 1 結束時怎麼做；CONFIGURATION 刪掉重複與沒用到的兩行，structurizr 移進 DEDICATED TERMINOLOGY；description 改成引用 Requirements and Specification。
  Forge 要做的：
  - 在 Windows 上不要跑 gen-rsdc-skill。
  - 記錄 gen-rsdc-skill 的 `SKILL.md` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **`save_step.py` 在 run record 記下停下的原因；`open_viewer.py` 不再印出不存在的 PID**（Task 199 的 Step 4）：
  [save_step.py](scripts/save_step.py)：`--stopped` 的原因也寫進 run record 的 `stopped_reason`，沒有 step file 的 skill 也保留；之後的存檔移除它。
  [save_step.md](scripts/save_step.md) 與中文版加這個欄位。
  [open_viewer.py](skills/c4/scripts/open_viewer.py)：自己啟動的 server 已經停下、而別的 server 在那個 port 回應時，以 `1` 結束；新的 `test_open_viewer.py` 檢查它。
  [clean_checkpoints.py](skills/clean-checkpoints/scripts/clean_checkpoints.py) 拿掉不會成立的分支，test 加不含副檔名名稱的 case；[scan_source.py](skills/compile-skill/scripts/scan_source.py) 的說明加一句：試跑的副本也放在 `skills/<name>/` 下。
  Forge 要做的：
  - 記錄 `save_step.md` 或 `scan_source.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - Forge 自己讀 run record 的 script 若只認得原本的欄位，加上 `stopped_reason`。

- **check-skill 也找 CONFIGURATION 裡沒用到的 term，不再列 `test_*`；dashboard 一行寫一句**（Task 199 的 Step 3）：
  [scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `unused_terms` 也列出 `# CONFIGURATION` 定義了、glossary 之外沒有別的行使用的 term；寫了 Step N 的 script 不再列 `test_*` 檔。
  [update_dashboard.py](skills/check-skill/scripts/update_dashboard.py) 把 `dashboard/skills.md` 的圖例一行寫一句，hook 的 md-style 不再擋下它。
  [check-skill/SKILL.md](skills/check-skill/SKILL.md) 與中文版改說它不產出 MD report，step file 也在 Working Dir 裡；[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版的準則 5 說 `unused_terms` 也列出 CONFIGURATION 的 term。
  Forge 要做的：
  - 不用改；下次 `/check-skill` 可能在準則 5 多報 CONFIGURATION 裡沒用到的 term，照報告決定留不留。

- **`depends_on.py` 在 vault 之外以 `config.yaml` 的目錄找 `[[Name]]`；gen-rsdc-skill 說引用不放進 inline code**（Task 199 的 Step 2）：
  [depends_on.py](scripts/depends_on.py)：一個檔的上層沒有 `.obsidian` 與 `.git` 時，例如 scratchpad 裡的副本，給了 `--config` 就在 `config.yaml` 所在的目錄找 `[[Name]]`，再找各 skill group；不必再加 `--root`。
  [gen-rsdc-skill/SKILL.md](skills/gen-rsdc-skill/SKILL.md) 與中文版的 Step 10 加一句：每個引用寫在正文裡，不放進 inline code，因為 Dependency Checker 把 inline code 裡的引用當範例。
  Forge 要做的：
  - 記錄 `depends_on.py` 或 `gen-rsdc-skill/SKILL.md` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **`check_rsdc.py` 少給四種誤報**（Task 199 的 Step 1）：
  [check_rsdc.py](scripts/check_rsdc.py) 規則 3 不讀寫出 `{skillGroups.common}/scripts` 的 script 的 inline code，例如 `save_step.py --new-run`；規則 12 不數 twin 裡和 template 的 twin 一字不差的句子。
  規則 41 不要求 keeper 寫在括號中的 external input（規則的副本）有同名的 C4 元素；規則 29 的訊息把 `Role Name` 改成 `Component Name`。
  [check_rsdc.md](scripts/check_rsdc.md) 與中文版跟著改，`test_check_rsdc.py` 加 5 個 case。
  Forge 要做的：
  - 記錄 `check_rsdc.py` 或 `check_rsdc.md` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - Forge 自己的 script 或測試若比對規則 29 的訊息原文，改成新的訊息。

- **`commit_own.py` 能做 repository 的第一個 commit；`Task-1-tmp.md` 加白話說明**（Task 205）：
  [commit_own.py](scripts/commit_own.py) 在沒有 commit 的 repository 裡只收 `--file`：`--edits` 以規則 3 停下，commit 之前出現 HEAD 時以規則 5 停下；[commit_own.md](scripts/commit_own.md) 與中文版的規則 3、規則 5 各加一句。
  [forge-setup.md](references/forge-setup.md) 與中文版的 step 9，以及 `setup_forge.py` 印出的 step 9，改成用 `commit_own.py` commit，每個檔用 `--file`。
  [Task-1-tmp.md](templates/forge/Task-1-tmp.md) 的 `## 1. 背景` 以 `### 白話說明` 結束，新的 Forge 一建好，`check_tasks.py` 規則 30 就是 PASS。
  Forge 要做的：
  - 已經建好的 Forge 不用改；它的 Task 1 若還沒完成，而且 `1. 背景` 沒有白話說明，照 `Task-1-tmp.md` 補上。
  - 記錄 `commit_own.md` 或 forge-setup.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **chinese 的 Step 1 碰到舊式 placeholder 就停下；gen-rsdc-app 補齊 Step 4 與 README；規則 43 的訊息列出三種寫法**（Task 175 的 Step 12）：
  [chinese/SKILL.md](skills/chinese/SKILL.md) 與中文版：Step 1 的清單警告有 `___X___` 這種舊式 placeholder 時，source file 有缺陷，skill 在 Step 2 之前停下，回報每一個與轉換的指令，由使用者或呼叫它的 skill 去跑，因為 source file 唯讀。
  [gen-rsdc-app/SKILL.md](skills/gen-rsdc-app/SKILL.md) 與中文版：system 改名時只在 workspace 名稱與含舊名的 view 標題裡把舊名換成新名；`englishFixes` 在這一步最後存 `step_4.yaml` 時以一個 `--json` 值一次寫，不先用 `--append`；README pair 的 Dataflow、Overview 與圖例補上 Step 4 重跑檢查時讀的檔。
  [check_rsdc.py](scripts/check_rsdc.py) 規則 43 的訊息改成 `each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage"`，判斷不變。
  Forge 要做的：
  - 記錄 `chinese/SKILL.md` 或 `check_rsdc.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - Forge 自己的 script 或測試若比對規則 43 的訊息原文，改成新的訊息。

### 2026-12-01

- **兩份 RSDC template 改寫法；`check_rsdc.py` 的規則 43 照標題找 CLI 或 HTTP API，也讀 skill 的寫法**（Task 175 的 Step 10）：
  [RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md)、[RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與中文版：「give it as a defect in 4.6」改成寫在 Defects 那一節，並說明這裡不要引用它；`- **{X}** {Y}` 改成兩行，`{Y}` 在下一行；skill template 的 2.9 與 3.3 說明 stage 太多時，下一行寫 `These stages are …`。
  [check_rsdc.py](scripts/check_rsdc.py) 的規則 43 檢查第 2 章標題為 CLI 或 HTTP API 的那一節（都沒有時是 2.9），除了 `— runs X`，也檢查 `— it calculates the results of X` 與 `These stages are X`；訊息改成 `each "runs" of the CLI or the HTTP API names a stage of the Dataflow`。
  SkillsGestalt 現有的 5 份 RSDC 都通過規則 43；現有的 RSDC 不照新 template 改。
  Forge 要做的：
  - Forge 自己的 skill RSDC 跑 `check_rsdc.py` 時，規則 43 會檢查它的 CLI；FAIL 列出不是 stage 的名稱，改成 Dataflow 的 stage 名稱。
  - 記錄兩份 template 或 `check_rsdc.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記；照舊 template 寫的 RSDC 不用改寫。

- **AGENTS 從 226 行縮到 177 行：刪掉 rule doc 已寫的行與只說 hook 會跑的行**（Task 203）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 照 Spike 261201.1 刪掉「Rule N of the hooks …」的行，以及 `skill-writing.md`、`README-tmp.md`、`task-rules.md`、`chore-rules.md`、`spike-rules.md`、chinese skill 已經寫了的行；Replies 與 Questions 合併重複的句子。
  規則沒有改：被刪的行，它的規則仍在 AGENTS 要你 follow 的檔，或 hook 擋下時的訊息裡。
  Forge 要做的：
  - 跑 `gen_config.py`，重寫 `AGENTS.md`。
  - Forge 的 `AGENTS.shared.md` 若有重複 rule doc 或只說 hook 會跑的行，可以照同樣的方法刪。

- **gen-rsdc-app、gen-rsdc-skill 與 clean-checkpoints 補齊 Task 175 的改動；`embed_views.py` 從 workspace root 讀相對路徑**（Task 175 的 Step 9）：
  [embed_views.py](scripts/embed_views.py) 的 `--doc` 與 `--views` 是相對路徑時，從 workspace root 讀，和 `check_rsdc.py` 一樣；新的 `--workspace` 指定 root，那裡沒有含 `skillGroups` 的 `config.yaml` 時以 2 結束。
  gen-rsdc-app 的 Step 4 修英文半邊之後重跑的檢查寫進 Working Dir 的 `englishFix-{K}/`，handoff file 取 `englishFixes` 最後一項的 verdict；software system 改名時，Step 2 也改 workspace 名稱與 view 標題。
  gen-rsdc-skill 的 Step 7 也照 Step 6 定下的名稱命名 store；`run step 5` 之後要先 `run step 6`。
  兩個 skill 都寫明 `embed_views.py` 以 2 結束時修正路徑再跑；clean-checkpoints 的 description 寫明 `checkpoints\` 底下直接放的檔案也是 item。
  Forge 要做的：
  - 記錄 `embed_views.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **`check_rsdc.py` 的規則 43：2.9 每個 `— runs X` 寫的是 Dataflow 的 stage**（Task 175 的 Step 7）：
  [check_rsdc.py](scripts/check_rsdc.py) 讀 2.9 每一行的 `— runs X`，`X` 要是 2.4 列出的 stage 或 `no stage`，否則 FAIL；stage 名稱可以加引號，可以用 `,`、`and`、`or` 連起來，小寫開頭的一段是條件，不檢查；加 `--tw` 時不檢查。
  [check_rsdc.md](scripts/check_rsdc.md) 與中文版寫了這條規則，`test_check_rsdc.py` 加 8 個 case。
  SkillsGestalt、InvestFeed 與 InvestForge 現有的 RSDC 都通過規則 43。
  Forge 要做的：
  - Forge 自己的 RSDC 跑 `check_rsdc.py` 時，規則 43 的 FAIL 列出不是 stage 的名稱：把它改成 Dataflow 的 stage 名稱，或改 Dataflow。
  - 記錄 `check_rsdc.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **AGENTS 加了 `## Questions`：改內容前先問使用者至少 5 個問題，loop 前一次問完**（Task 198）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 在 `## Replies` 之後加了 `## Questions`：改 repository 裡的檔（skill、task、chore 等）之前先問至少 5 個問題，spike、讀檔、回答問題與 commit 不算。
  script 產生的檔、twin、hook 擋下後的修正算在問過的改動裡，chore 的 step 照 chore 做，都不另外問。
  使用者說「做」只是同意做，不是同意怎麼做；使用者對一個要求指定別的題數只用在那個要求，明說不用問才不問。
  loop 或一次做好幾個 step 時，開始前合計至少問 5 題，包括每步要不要 commit，執行中只為沒問到、沒有明顯預設的新決定停下來問；subagent 不能問，由啟動它的 session 先問完，遇到新的決定就停下來寫進報告。
  這條規則原本只在 SkillsGestalt 這台電腦的 memory。
  Forge 要做的：
  - 跑 `gen_config.py`，重寫 `AGENTS.md`。
  - Forge 的 memory 或 `AGENTS.shared.md` 若有相同的規則，拿掉，以免兩處不一致。

- **AppDock 取代 imp-home 的 hub：Forge 在 `config.shared.yaml` 寫 `docks:` 與 `apps:`，以 `register_apps.py` 註冊**（Task 177）：
  AppDock 是 SkillsGestalt 的 `apps/AppDock/`，一個程式開好幾個 dock；每個 dock 是一個 port 的按鈕頁，有 `appDir` 的 app 以它的 `createApp()` 掛在 `href` 的路徑下。
  AppDock 的 control port 是 8780，它不知道有哪些 Forge：每個 Forge 送出自己的 dock 與 app，註冊存在 AppDock 的 `registry.local.json`，AppDock 重啟後自己掛回來。
  新的 [register_apps.py](scripts/register_apps.py) 讀 Forge 的 `config.yaml` 的 `docks:` 與 `apps:`，把 `appDir` 換成絕對路徑，一次送出；同一個 `appDir` 在兩個 dock、同一個 dock 兩個 app 同一個 mount 路徑、同名 dock 的 port 不同、兩個 dock 同一個 port 時，AppDock 回 409，script 照原文印出；規則在 [register_apps.md](scripts/register_apps.md) 與中文版。
  imp-home 移到了 `skill-groups/archived/`（Task 177 的 Step 4），不再複製 seed 給新的 hub；Forge 的 common 也不再有它。
  Forge 要做的：
  - 在 `config.shared.yaml` 寫 `docks:`（每個 dock 一個 `title` 與 `port`）與 `apps:`（每個 app 一個 `dock`、`label`、`href`，可加 `appDir` 與 `note`；`appDir` 從 Forge 的根目錄算起），再跑 `gen_config.py`。
    寫法照 register_apps.md 開頭的例子；原本 hub 的 `app.config.json` 的 `links` 可以照搬，`mount.appDir` 改成 app 的 `appDir`。
  - 在這台電腦的 SkillsGestalt 啟動 AppDock：`node apps/AppDock/server.js`，Windows 上是 `apps/AppDock/start.cmd`。
  - 停掉 Forge 自己的 hub（由 imp-home 的 seed 建出的那一份），讓出它的 port；再在 Forge 的根目錄跑 `python skill-groups/common/scripts/register_apps.py`，dock 用同一個 port 時，原本的網址不變。
  - 確認 `http://127.0.0.1:8780/` 列出 Forge 的每個 dock，每個 mount 都開得起來；之後 Forge 自己的 hub 可以刪掉或封存。
  - `docks:` 或 `apps:` 改了，就再跑一次 `register_apps.py`；不再用的 Forge 跑 `register_apps.py --remove`。

- **Forge 也有 `.gitattributes`：文字檔在 git 裡與工作區都是 LF**（Task 187 的 Step 5）：
  [gitattributes-tmp](templates/forge/gitattributes-tmp) 和 SkillsGestalt 的 `.gitattributes` 相同：`* text=auto eol=lf`，`.cmd`、`.bat`、`.ps1` 與 `skill-groups/external/**` 是 `-text`。
  [setup_forge.py](scripts/setup_forge.py) 的 step 2 照它寫 `.gitattributes`，和 `.gitignore` 一樣只補缺少的行，`--check` 列出缺少的行；新的 `test_setup_forge.py` 測這一部分。
  [forge-setup.md](references/forge-setup.md) 與中文版的 step 2 與 step 9 寫了它。
  [install-forge-tmp.md](templates/forge/chores/install-forge-tmp.md) 的第 2 步補一句：有了 `.gitattributes`，`core.autocrlf=false` 仍留著；驗證多一項 `git check-attr`（Task 187 的 Step 6）。
  Forge 要做的：
  - 跑 `setup_forge.py <Forge 的根目錄>`，它補上 `.gitattributes`；或照 `gitattributes-tmp` 手動加上。
  - 跑 `git ls-files --eol`，找出 `i/crlf` 而屬性不是 `-text` 的檔，它們要改成 LF。
  - `commit_own.py` 不套用 `.gitattributes`，所以不要用 `git add --renormalize`：先在工作區把這些檔的 CRLF 換成 LF，確認以 `git diff --ignore-cr-at-eol` 比對沒有差別，再以 `commit_own.py` 把它們與 `.gitattributes` 一起 commit。
  - 一個檔在 skill 的目錄裡，而那個 skill 沒有 `README.md` 時，hook 的規則 12 會擋下 commit：讓它照原樣，在 `.gitattributes` 給它的目錄 `-text`。
- **script 寫文字檔一律給 `newline='\n'`，lint 的新規則 16 檢查 skill 的 script**（Task 187 的 Step 4）：
  common 的 `scripts/` 與 9 個 skill 的 script，共 39 處 `write_text()` 與文字模式的 `open()` 加上 `newline='\n'`，在 Windows 上也寫出 LF；測試 script 不改。
  [skill-writing.md](rules/skill-writing.md) 與中文版加一條：Python script 寫文字檔時給 `newline='\n'`。
  [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的規則 16 以 `ast` 找沒有 `newline=` 的 `write_text()` 與文字模式的 `open()`，給 WARN；`test_*.py` 與 `self.write_text()` 這類 script 自己的方法不算；[lint_skill.md](skills/check-skill/scripts/lint_skill.md) 與中文版寫了這條規則。
  Forge 要做的：
  - Forge 自己的 skill 的 script，lint 的規則 16 會列出沒給 `newline=` 的地方：每處加上 `newline='\n'`。
  - Forge 自己寫的其他 script 也照 skill-writing.md 改，lint 不檢查它們。
  - 記錄 skill-writing.md 或 lint_skill.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **archive/ 的 tag 不再改指：同一天再發佈或再 pull，依序加 `-1`、`-2`**（Task 92）：
  [publish_snapshot.py](scripts/publish_snapshot.py) 的 `publish` 把舊的歷史存進當天第一個沒用過的 tag：`archive/<work>-<yymmdd>`，再來是 `-1`、`-2`；不再用 `git tag -f` 改指當天的 tag。
  新的子指令 `archive --suffix pull` 以同樣的方式存 `archive/<work>-<yymmdd>-pull`、`-pull-1`、`-pull-2`，並印出名稱；新的 [test_publish_snapshot.py](scripts/test_publish_snapshot.py) 測這些名稱。
  Forge 要做的：
  - pull-forge 的 step 5 改成 `python <common>/scripts/publish_snapshot.py archive --suffix pull --message "The history of <work> before pull-forge"`，不再手打 `git tag -a -f`。
  - publish-forge 的說明改成：同一天再發佈就是 `-1`、`-2`，已有的 tag 不改指；Forge 照 [publish-forge-tmp.md](templates/forge/chores/publish-forge-tmp.md) 與 [pull-forge-tmp.md](templates/forge/chores/pull-forge-tmp.md) 改自己的 chore。
  - 已有的 tag 不動。

- **hook 拿掉規則 9：檔案的換行從 CRLF 變成 LF 時，不再給 WARN**（Task 187 的 Step 2）：
  [hooks.py](hooks/hooks.py) 拿掉 `rule9()` 與只有它用的 `ending()`；[hooks.md](hooks/hooks.md) 與中文版拿掉第 9 節，技術用字拿掉 `line ending` 與 `line endings`；`test_hooks.py` 拿掉規則 9 的兩個 case。
  規則的編號不變，9 和 17 一樣留空號。
  Task 187 接著在根目錄加 `.gitattributes`，讓 git 裡的文字檔一律是 LF，CRLF 進不了 git，規則 9 要防的事不會再發生；只有 `.cmd`、`.bat` 與 `.ps1` 照原樣留 CRLF。
  Forge 要做的：
  - 沒有要改的檔；之後一個 CRLF 的檔被改成 LF 時，commit 不再有 WARN。
  - Task 187 的 Step 5 會給 Forge 同樣的 `.gitattributes`，到時再照那一筆加上並 renormalize。
  - 記錄 `hooks.md` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **AGENTS 說明兩件要推論的事：chore 的步驟可以不經過 `commit_own.py` 寫 git，寫新的 skill 前也要讀 `skill-writing.md`**（Task 183）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 在「Do not stage or commit with `git add`, `git commit` or a script of your own」之後加兩句：chore 的步驟不是自己的 script，所以發佈與 pull 的 chore 照它們給的指令與 script 寫 git。
  「Before you change a skill」改成「Before you write or change a skill」。
  Forge 要做的：
  - 跑 `gen_config.py`，重寫 `AGENTS.md`。

- **Forge 用 `noteDir` 指定 daily note 的目錄，write-note、write-note-new-files 與 ask-note 都從它找**（Task 195）：
  `config.yaml` 可以有新的 key `noteDir`，路徑從 workspace 的根目錄算起，例如 `noteDir: report/write-note`；沒設時是 `{llmWikiDir}/write-note`，和以前一樣。
  [write-note](skills/write-note/SKILL.md) 與 [write-note-new-files](skills/write-note-new-files/SKILL.md) 把 daily note 寫到 `{noteDir}/note-{yyMMdd}-{day}.md`；[ask-note](skills/ask-note/SKILL.md) 的 prompt 沒給目錄時讀 `{noteDir}`。
  write-note 的 [gate.py](skills/write-note/scripts/gate.py) 讀 `noteDir`：規則 1 的 `[PASS]` 行印出 notes directory，規則 2 先在 notes directory 找 referenced note，再找 wiki。
  daily note 不在 `{llmWikiDir}` 時，它連到別的 Markdown 檔的連結（`>Note:`、`Note:`、New Notes 一節的 `Note:`）改用 `obsidian_link.py` 算出的 `obsidian://` 連結，因為相對路徑、vault 根目錄的路徑與 `[[basename]]` 都不能跨 vault；在 `{llmWikiDir}` 時，連結照舊。
  [gate.md](skills/write-note/scripts/gate.md) 與中文版、兩個 skill 與 ask-note 的 `README.md`、`test_gate.py`（多 3 個 case），以及 [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 的註解範例一起改了。
  Forge 要做的：
  - 想讓 daily note 放在 `{llmWikiDir}/write-note` 以外的 Forge，在 `config.shared.yaml` 設 `noteDir`，例如 `noteDir: report/write-note`，再跑 `gen_config.py`；已有的 daily note 自己搬過去。
    Forge 自己讀 daily note 的 skill（例如 report-date-note、report-week-note）也改成從 `noteDir` 讀。
  - 沒設 `noteDir` 的 Forge 不必做什麼。

- **hook 的規則 4 只檢查這次 commit 的 change tree，從 index 讀檔**（Task 194）：
  [check_change_tree.py](scripts/check_change_tree.py) 新的規則 6：規則 2 與 3 只為 commit 改到的 skill（改了它的 `README.md` 或它目錄裡的別的檔）的 change tree 寫出 FAIL；一個 tree 寫出的檔被 commit 刪掉時，規則 3 也照樣 FAIL。
  沒有 `--files` 時（commit-msg 的 hook 就是這樣跑），script 從 index 讀 repository 的每個檔，`--commit` 時從那個 commit 讀，不讀 working tree；repository 外的檔，例如 Forge 的 `common`，照舊從磁碟讀。
  以前它讀整個 working tree 的每個 `README.md`：幾個 session 共用一個 checkout 時，一個 session 寫了 README、還沒 commit 它列出的 `README-tw.md`，其他 session 的 commit 都被規則 3 擋下。
  [check_change_tree.md](scripts/check_change_tree.md)、[hooks.md](hooks/hooks.md) 與中文版，`test_check_change_tree.py`（多 5 個 case）與 `test_hooks.py`（多 2 個 case）一起改了。
  Forge 要做的：
  - 不必做什麼；共用 checkout 的 session 不必再一直重試 commit，等別人先 commit。
  - 記錄 check_change_tree.md 或 hooks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

### 2026-11-30

- **Forge 用 `archiveDirs` 宣告封存的資料夾，hook 的規則 13、14、15 不檢查那裡的檔**（Task 193）：
  `config.yaml` 可以有新的清單 `archiveDirs`，路徑從 workspace 的根目錄算起，例如 `archiveDirs: [.github/dedi-arc]`。
  [hooks.py](hooks/hooks.py) 的規則 13（twin 要有 chinese 的 run）與規則 15（twin 的逐行比對）略過那些目錄裡的檔；規則 14 以 `--skip` 把它們交給 [check_md_style.py](scripts/check_md_style.py)，它就不檢查那些檔。
  原本的 `skill-groups/external/`、`skill-groups/archived/` 例外照舊。
  [hooks.md](hooks/hooks.md)、[md-style.md](rules/md-style.md) 與它們的中文版，以及 [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 的註解範例一起改了。
  Forge 要做的：
  - 有封存資料夾（裡面的 skill 不在 `skillGroups`、不會執行）的 Forge，在 `config.shared.yaml` 加上 `archiveDirs`，例如 `archiveDirs: [.github/dedi-arc]`，再跑 `gen_config.py`。
    之後搬進封存或改到那裡的 `.md`、`-tw.md` 的 commit，不必再寫 `No chinese run:`，也不會被規則 14、15 擋下。
  - 沒有封存資料夾的 Forge 不必做什麼。

- **task 的第五種狀態：⏸ 等待中，用在只等別人的 task**（Task 190）：
  [task-rules.md](rules/task-rules.md) 與中文版加了狀態「等待中」，圖示 ⏸：工作停下來，要等別人或別的東西（例如某人的回覆、硬體、別的版本），而這個 task 自己沒有能做的事時才用；還有能做的事就是進行中。
  Status 項寫成 `等待中——等 <who>：<what>`，例如 `等待中——等 PM：新版韌體何時支援這個功能`。
  摘要表的表 1 不列 ⏸ 的 task，表 2 列 ⬜、🔄 與 ⏸ 的 task；父 task 有一個未完成的 sub task 是進行中時是進行中，未完成的 sub task 全是等待中、自己也沒有能做的事時才是等待中。
  `4. 要做的` 裡在等別人的 step 也可以用 ⏸。
  [check_tasks.py](scripts/check_tasks.py)：規則 8 認得「等待中 ⏸」；規則 9 要求圖例寫出五種圖示，少了 `⏸ 等待中` 就 FAIL；規則 18 把 ⏸ 列進表 2、不列進表 1；規則 26 要求等待中的 Status 項是 `等 <who>：<what>`；規則 30 也檢查等待中的 task 有沒有白話說明。
  [check_tasks.md](scripts/check_tasks.md) 與中文版、[Task-tmp.md](templates/Task-tmp.md)、`templates/forge/task-summary-tmp.md` 的圖例，以及 clean-checkpoints 的 open task（⏸ 的 task 的 checkpoint 也保留）一起改了。
  Forge 要做的：
  - 把摘要表 `## 4. 圖例` 的圖例改成 `Status：⬜ 尚未開始　🔄 進行中　⏸ 等待中　✅ 完成　⊘ 取消。`；沒改之前，check_tasks 的規則 9 報 FAIL，hook 的規則 10 也會擋下改到 task 的 commit。
  - 摘要表開頭說明表 2 的那一句若寫了「（⬜ 與 🔄）」，改成「（⬜、🔄 與 ⏸）」。
  - 找出只在等別人的 task，把 Status 改成 `等待中——等 <who>：<what>`，表 3 與表 2 的圖示改成 ⏸，並從表 1 拿掉；它的父 task 照上面的規則改。
    例如一個 Forge 有 4 個 task 在等一位同事回覆：新版韌體何時支援一個功能。
  - 記錄 task-rules.md 或 check_tasks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **每個未完成的 task 都有白話說明**（Task 188）：
  [task-rules.md](rules/task-rules.md) 與中文版的 `1. 背景` 一節加一條：`1. 背景` 的最後一節是 `### 白話說明`，寫給不懂這個領域的讀者，最後一行以 `一句話：` 開頭；開 task 時寫，`2. 結論` 改變時也改它。
  [Task-tmp.md](templates/Task-tmp.md) 的 `1. 背景` 多了這一節與 `{PLAIN_EXPLANATION}`、`{ONE_SENTENCE}`，所以 `new_task.py` 開的 task 沒填時，check_tasks 的規則 25 報 FAIL。
  [check_tasks.py](scripts/check_tasks.py) 新的規則 30：狀態是尚未開始或進行中的 task，沒有這一節、這一節是空的，或最後一行不以 `一句話：` 開頭，就 FAIL；完成與取消的 task 不檢查。
  [check_tasks.md](scripts/check_tasks.md) 與中文版寫了這條規則。
  Forge 要做的：
  - 跑 `check_tasks.py`，規則 30 列出的每個 task，在 `1. 背景` 的最後補上 `### 白話說明`；補完之前，hook 的規則 10 會擋下改到 task 的 commit。
  - 原本有白話說明規則的 Forge：拿掉 `AGENTS.shared.md` 的「Tasks of This Agency」裡白話說明那一條，現在由 task-rules.md 規定；已有的 21 個白話說明不必改，其中 9 個是未完成的 task，規則 30 都通過；還要補 8 個（Task 7、8、25、29、31、33、36、37）。
  - 記錄 task-rules.md 或 check_tasks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **SKILL 與 README 兩份 template 變短，skill 刪掉同樣的句子；reduce-md 標出 template line**（Task 186）：
  [SKILL-tmp.md](templates/SKILL-tmp.md) 從 245 行刪到 173 行：給寫 skill 的人的說明、`ADO_PAT` 那段、各段的引言、共用 term 的第二句、CONFIGURATION 的輸入那一組與 Run record 那一行，以及 rule doc 已講的句子；CONFIGURATION 改成三組：兩個以上 step 用的工具（新的 `{TOOL_1}` 那一行）、Working Dir、最後的輸出。
  [README-tmp.md](templates/README-tmp.md) 從 221 行刪到 194 行：開頭與各段的引言、DFD.md 已講的 Dataflow 與圖例說明、`depends_on.py` 已講的 header quote 說明；Tracked Dependencies 的最後一句改成兩句。
  [gen-skill](skills/gen-skill/SKILL.md) 的 Step 3 照新的 SKILL-tmp.md 改：只用一個 step 的檔寫在那個 step。
  [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的規則 15 改成每個 skill 的 `# Workflow` 要有一行執行 step saver；check-skill 判準 1.3 改成新的 CONFIGURATION 順序。
  common 的 20 個 skill 的 SKILL.md、README.md 與 twin 都刪掉了這些句子，共用 term 的定義與 template 一字不差。
  [reduce-md](skills/reduce-md/SKILL.md) 的 Step 1 找出 skill 的 SKILL.md 與 README.md 中 template 也有的行，review page 不讓勾，要先改 template。
  commit：`b3de04b3`、`392449c8`、`59d99ab9`、`92ba6ad0`、`b1deeec8`、`32844876`；Step 2 的 commit 在 `archive/m1-261130-pull`。
  Forge 要做的：
  - Forge 自己的 skill 仍有舊 template 的句子：用 reduce-md 跑它的 SKILL.md 或 README.md，template line 會標出來；刪法照 Task 186 的 Step 5 與 Step 6，共用 term 改成 template 的字。
  - check-skill 會因 TERMINOLOGY 與 template 的字不同而報 recommendation，lint 的規則 15 會擋 Workflow 沒有執行 step saver 的 skill。
  - 記錄 SKILL-tmp.md、README-tmp.md、gen-skill、lint_skill.md 或 checking-criteria.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **hook 的規則 1 讀 `tasksDir`：task 在 vault 的 Forge 也能用 `task N: ` commit**（Task 189）：
  [hooks.py](hooks/hooks.py) 的規則 1 不再把 task 檔寫死成 `tasks/Task N.md`，改讀 `config.yaml` 的 `tasksDir`。
  `tasksDir` 在 repository 裡時，照舊要求 task 檔在 index 裡；在 repository 外時，例如在 Obsidian vault 裡，只要求 `<tasksDir>/Task N.md` 存在，FAIL 的訊息是 `<path> does not exist`。
  [hooks.md](hooks/hooks.md) 與中文版寫了這個例外；`test_hooks.py` 多 2 個 case。
  Forge 要做的：
  - 不用做事；`tasksDir` 在 vault 的 Forge 現在可以用 `task N: ` commit，不再被規則 1 擋下。
  - 記錄 hooks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

### 2026-11-29

- **新的 `locate.py` 以名稱找 skill 與 chore；AGENTS.md 拿掉 skill 表**（Task 181）：
  [locate.py](scripts/locate.py) 與 rule doc [locate.md](scripts/locate.md) 及中文版：依 `skillGroups` 的順序找 `skills/<name>/SKILL.md`，再找本 workspace 的 `chores/<name>.md`，再找 `agencies` 裡不是私有、而且本 workspace 的 chore 摘要表有文字列的 chore；同名時 skill 優先；印一行或 `--json`，找不到時以 1 結束；`test_locate.py` 有 15 個 case。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Skills 一節拿掉 skill 表，改成跑 `locate.py`，Chores 一節也指向它；開頭「加減 skill 後跑 `gen_config.py`」那一行拿掉；`gen_agents_md.py` 不再產生 `{skillGroupRoots}`。
  hook 的規則 6 改名為 AGENTS.md Is Not Stale，加減 `SKILL.md` 不再觸發它。
  [gen-skill](skills/gen-skill/SKILL.md) 的 Step 7 改成跑 `locate.py` 確認新 skill；imp-app 複製 playwright-cli 之後不必再跑 `gen_config.py`。
  Forge 要做的：
  - 跑 `gen_config.py`，重新產生 AGENTS.md，它的 Skills 一節改成跑 `locate.py`。
  - Forge 的 `AGENTS.shared.md` 若提到 skill 表，改成指向 `locate.py`。
  - 加或刪 Forge 自己的 skill 時，不必再重產 AGENTS.md。
  - 記錄 gen-skill 的 SKILL.md、hooks.md 或 checking-criteria.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **asd-ste 的 Step 7 只重記本 workspace 的依賴方**（Task 62.7）：
  [asd-ste](skills/asd-ste/SKILL.md) 的 SKILL pair：Step 7 以 STE 版取代原檔之後，`draft.py dependents` 只給 `--root .` 與本 workspace 的 `skillGroups` 根目錄，不再問還有哪些 workspace 用這個 skill group。
  原檔在 common 裡時，Step 7 叫人在 commit 加一筆 CHANGES.md，請每個 Forge 讀過改動，在自己的依賴方重記它。
  SkillsGestalt 的 chore rerecord-ste-custom 的第 1 步也只給 `--root .`。
  Forge 要做的：
  - 跑 asd-ste 的 Step 7 時，只重記自己的依賴方；Gestalt 的檔被取代時，照這裡的條目，以 follow-gestalt 重記。
  - 記錄 asd-ste 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **AGENTS-tmp 刪掉別處已說的行**（Task 180）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 刪掉開頭的三行（給 agent 的指示、script 做出這個檔、`CLAUDE.md` 只有 `@AGENTS.md`），template 的路徑移到「To change a rule for each agency」一句；刪掉「The command first makes the `config.yaml`…」與「Do not change the `config.yaml`…」兩行，它們已在 `config.yaml` 的第一行與 File Names 一節；刪掉 Skills 一節的「The `SKILL.md` of a skill does not refer to its `README.md`…」，它在 `skill-writing.md` 與 `lint_skill.py` 的 rule 8；「Do not run the checks of the hooks before a commit」改成點名 `hooks.py`。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，重寫 `AGENTS.md`；不跑時，hook 的規則 6 說 `AGENTS.md` 已經 stale。
  - 記錄 AGENTS-tmp.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **`check_change_tree.py` 也認得帶括號說明的根**（Task 158.19）：
  [check_change_tree.py](scripts/check_change_tree.py) 認根之前先去掉路徑後面的括號說明，與 ⇄ 那一行一樣；[check_change_tree.md](scripts/check_change_tree.md) 與中文版的規則 4 寫出這一點，`test_check_change_tree.py` 多兩個案例。
  asd-ste 與 compile-skill 的 7 個這種根底下有 8 行 ⇄，以前不查，現在 commit 改到根而沒改它的 ⇄ 時會報 WARN。
  Forge 要做的：
  - Forge 自己的 skill 的 README 若有帶括號說明的根，commit 時開始會報 WARN；根的路徑不在 repository 裡時，規則 3 報 FAIL，照訊息改路徑。
  - 記錄 check_change_tree.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **不在 commit 前試跑 hook 的檢查，一律用 `commit_own.py`；它不 commit 別的 session 在中途 stage 的檔**（Task 158.18）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的「Work Branch and Commits」加幾句：commit 前不跑 hook 的檢查，不用 `git add`、`git commit` 或自己的 script，被擋時 index 是空的、改完再跑 `commit_own.py`；AGENTS 給的檢查指令讀 working tree，可能報出別的 session 的改動，hook 只查 stage 的檔。
  [commit_own.py](scripts/commit_own.py) 在 `git commit` 前再取一次 staged 的路徑，有不是自己的就停在規則 5；[commit_own.md](scripts/commit_own.md) 與中文版寫出這一點，`test_hooks.py` 多一個案例。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，讓 `AGENTS.md` 有這幾句。
  - 記錄 AGENTS-tmp.md 或 commit_own.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **spike 的後續問題接在同一個 spike 後面**：
  [spike-rules.md](rules/spike-rules.md) 與中文版的 Numbers 一節加三句：同一個主題的下一個問題，接在同一個 spike 的後面；先用一行粗體寫出問題，再寫答案；不同主題的問題，開一個新的 spike。
  Forge 要做的：
  - 寫 spike 時照這個做法。
  - 記錄 spike-rules.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **script 已查的規則在 md 只留一行，指向它的檢查**（Task 158.17）：
  盤點表表 12 的 34 列：[AGENTS-tmp.md](templates/AGENTS-tmp.md)、task-rules、chore-rules、run-data-rules、skill-writing 與中文版，以及 9 個 skill 的 SKILL pair，各加一行指向查它的 hook 規則或 rule doc 的規則，和 rule doc 重複的原因刪掉。
  rule doc 沒有的原因搬進 Cause：[hooks.md](hooks/hooks.md) 規則 8、[check_rsdc.md](scripts/check_rsdc.md) 規則 1、3、7、15、[lint_skill.md](skills/check-skill/scripts/lint_skill.md) 規則 7，與 imp-app、imp-home 的 `gate.md` 規則 1；檢查本身沒有改。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，讓 `AGENTS.md` 有新的說法。
  - 記錄這些檔的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **spike 也可以回答問題**：
  [spike-rules.md](rules/spike-rules.md) 與中文版的開頭加一句：spike 也可以回答一個問題；Numbers 一節加一句：回答問題的 spike 先寫答案。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Spikes 一節也加一句，形式改成「試作或問題需要的形式」。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，重寫 `AGENTS.md`；不跑時，hook 的規則 6 說 `AGENTS.md` 過期。
  - 記錄 spike-rules.md 或 AGENTS-tmp.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **spike 拿掉四個欄位，`check_spikes.py` 與 hook 的規則 17 刪掉**（Task 179）：
  `check_spikes.py`、`check_spikes.md` 與中文版、`test_check_spikes.py` 刪掉；[hooks.md](hooks/hooks.md) 與中文版、`hooks.py` 拿掉規則 17，規則 1 照舊認得 `spike {yymmdd}.{N}: ` 開頭的 commit。
  [new_spike.py](scripts/new_spike.py) 只取號、寫標題，不寫四個欄位，也不再有 `--try`；`new_spike.md` 與中文版、`test_new_spike.py` 跟著改。
  [spike-rules.md](rules/spike-rules.md) 與中文版拿掉「The Section of a Spike」與「Check」兩節：spike 寫在標題下面，形式由試作決定；[AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Spikes 一節只給 `new_spike.py` 的指令。
  Forge 要做的：
  - 呼叫 `check_spikes.py` 的地方拿掉；commit spike 檔時，hook 不再檢查它的內容。
  - 呼叫 `new_spike.py --try` 的地方拿掉 `--try`；spike 的內容寫在標題下面。
  - 跑 `gen_config.py`，重寫 `AGENTS.md`。

- **AGENTS-tmp 與各 skill 改說法：檢查與 hook 先講，rule doc 改規則時才讀；Obey run-data-rules 拆成 step saver 一行**（Task 158 的 Step 7）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Markdown 一段改成一行一句、hook 的規則 14 查；task、chore、spike 三段先寫產生檔的 script、檢查與 hook 的規則，再 follow 那份 rules 給檢查沒查的規則；指名 `hooks.md` 的句子改成 `pre-commit` 與 `commit-msg` hook 跑 `hooks.py`，task-rules、chore-rules、spike-rules 與中文版也是。
  18 個 skill 與 [SKILL-tmp.md](templates/SKILL-tmp.md) 的 MUST FOLLOW：「Obey run-data-rules.md for the Run Number, …」拆成「The **step saver** … as save_step.md tells」與「Obey run-data-rules.md for the Working Dir of a run」；沒有 Working Dir 的 skill 只留 step saver 那一行。
  [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 的規則 14 也看指名 `save_step.md` 的那一行，規則 15 改成看 CONFIGURATION 有沒有 **Run record**；`lint_skill.md` 與中文版跟著改。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，讓 `AGENTS.md` 有新的說法。
  - Forge 自己的 skill，MUST FOLLOW 有「Obey run-data-rules.md for the Run Number …」時照上面拆開；`lint_skill.py` 的規則 15 現在看 CONFIGURATION 的 **Run record**，沒叫 `save_step.py` 的 skill 會 FAIL。
  - 記錄 AGENTS-tmp.md、task-rules.md、chore-rules.md、spike-rules.md、lint_skill.md 或 SKILL-tmp.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **新增 spike：先試作、立刻看 feedback 的短動作，每天一個檔，編號 `{yymmdd}.{N}`**（Task 178）：
  [spike-rules.md](rules/spike-rules.md) 與中文版：spike 不必屬於 task，可以用 skill，也可以不用；每天一個檔 `spikes/{yymmdd}.md`，每次一節 `## {yymmdd}.{N} - <標題>`，四個欄位「試什麼」、「結果」、「結論」、「用到」；在 scratchpad 或複本上試，結果對了才由 task 的 Step 改真的檔。
  [new_spike.py](scripts/new_spike.py) 取號（先 fetch `origin`，取當天最大的號加 1，以 lock file 讓一次只有一個 session 寫）並加上那一節；[check_spikes.py](scripts/check_spikes.py) 查 6 條規則；兩支都有 rule doc、中文版與 test。
  [hooks.md](hooks/hooks.md) 與中文版、`hooks.py`：規則 1 接受主旨 `spike {yymmdd}.{N}: `，那一節要在 staged 的檔裡，commit 只能含 `spikesDir` 的檔；新的規則 17 在 commit 改到 `spikesDir` 時跑 `check_spikes.py --index`。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 加 Spikes 一節，Replies 的結尾清單也列 spike；`gen_agents_md.py` 認得 `{spikesDir}`，預設 `spikes`；[config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 加一行註解。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，讓 `AGENTS.md` 有 Spikes 一節；不跑時，hook 的規則 6 說 `AGENTS.md` 過期。
  - 不必先建 `spikes/`：第一次跑 `new_spike.py` 時它會建。
  - 想把 spike 放在別處時，在 `config.local.yaml` 或 `config.shared.yaml` 設 `spikesDir`。
- **hook 的規則 16 跑改到的 common script 的 test；rule doc 的開頭一致；imp-app 的 test runner 改名**（Task 158.13）：
  [hooks.py](hooks/hooks.py) 的 pre-commit 加規則 16：commit 改到 `scripts/X.py`、`X.md` 或 `X-tw.md` 時跑 `scripts/test_X.py`，改到 `hooks/` 或 `commit_own` 時跑 `hooks/test_hooks.py`，test 給出 FAIL 就擋；[hooks.md](hooks/hooks.md) 與中文版寫出它。
  10 份 rule doc 與 [glossary.md](references/glossary.md) 拿掉「或執行 check-skill skill 時」才讀；`run_tests.md` 規則 3 的原因指名 hook 的規則 12；`scripts/replace_task_boxes.py` 刪掉。
  imp-app 的 `scripts/run_tests.py` 改名成 [run_app_tests.py](skills/imp-app/scripts/run_app_tests.py)，SKILL pair 與 README pair 跟著改。
  Forge 要做的：
  - 不用改檔；hook 用的是 SkillsGestalt 的 `hooks.py`，規則 16 只在 `common` 在 repository 裡時跑。
  - 記錄 glossary.md、hooks.md 或這 10 份 rule doc 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **step saver 有 `--append` 與 `--next-k`；imp-app 的 lifecycle record 由 `lifecycle.py` 寫**（Task 158.16）：
  [save_step.py](scripts/save_step.py) 的 `--append key=value` 保留已有的 step file，把 JSON 值加在那個 key 的 list 最後，同一個 key 可給多次；`--next-k <pattern>` 與 `--run` 一起給、不給 `--step`，印出 Working Dir 裡下一個 `{K}`，不寫檔；[save_step.md](scripts/save_step.md) 與中文版加規則 9 與 10。
  imp-app 新增 [lifecycle.py](skills/imp-app/scripts/lifecycle.py) 與 rule doc `lifecycle.md`：每個 command 以它在 `.imp-app.json` 加一筆並設定 phase；imp-app 的 SKILL pair 不再用 `--no-step-file`，會增長的 step file 用 `--append`，agent 自己數的 `{K}` 改用 `--next-k`；README pair 跟著改。
  Forge 要做的：
  - 不用改檔；Forge 用的是 SkillsGestalt 的 `common`，下一次跑 imp-app 就照新的 SKILL.md。
  - 舊的 `.imp-app.json` 與 step file 照舊能讀：`lifecycle.py` 只在 `history` 後面加，不改其他 key。
- **AGENTS-tmp.md 的 twins 一節指向 hook 的規則；chinese 的 MUST FOLLOW 指向 Step 3 的檢查**（Task 158.8）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的「繁體中文 twins」一節多兩句：hook 的規則 13 要 twin 有 chinese 的 run，規則 12 比對 skill 的 twin，規則 15 比對其他 twin，英文檔改了而 twin 沒改時給 warning。
  [chinese](skills/chinese/SKILL.md) 的 SKILL pair：frontmatter、斷行、標點與空白四條規則縮短說明，寫出 Step 3 的 `check_parity.py` 擋下或報出哪些錯。
  Forge 要做的：
  - 跑 `gen_config.py`，重新產生 AGENTS.md。
  - 記錄 chinese 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **`check_tasks.py` 與 `check_chores.py` 也查中文 template 的 keep-English 譯法**（Task 158.8）：
  `common` skill group 在 workspace 裡時，[check_tasks.py](scripts/check_tasks.py) 的規則 17 也查 `templates/Task-tmp.md`、`templates/forge/Task-1-tmp.md` 與 `templates/forge/task-summary-tmp.md`，[check_chores.py](scripts/check_chores.py) 的規則 19 也查 `templates/forge/chore-summary-tmp.md` 與 `templates/forge/chores/` 的三個 template；Flagged 的譯法是 FAIL，跟 task 檔與 chore 檔一樣。
  這樣 template 裡的譯法在 SkillsGestalt 就會被擋下，不會等到 Forge 複製之後才擋，如 Task 176 的 `pull-forge-tmp.md`。
  [check_tasks.md](scripts/check_tasks.md)、[check_chores.md](scripts/check_chores.md) 與中文版寫出這一點，`test_check_tasks.py` 多 3 個 case。
  Forge 要做的：
  - 不用做事；Forge 的 `common` 不在它的 workspace 裡，這兩條規則不查 template。
  - 記錄 check_tasks.md 或 check_chores.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **commit-msg 的規則 15：skill 以外的英文檔與 twin 一起改；規則 12 的 parity 帶 `--keep`**（Task 158.8）：
  [hooks.py](hooks/hooks.py) 的規則 15 只看不在 skill 目錄裡的 Markdown：暫存的 `X.md` 在 index 裡有 `X-tw.md`、而 twin 沒有暫存，是 WARN，commit message 的 `No twin change: <twin> - <cause>` 行豁免；暫存的 twin 跑 `check_parity.py --keep`，結束碼 1 是 FAIL；只改檔頭引用區的 twin 不檢查。
  [hooks.md](hooks/hooks.md) 與中文版寫出規則 15，`test_hooks.py` 有 50 個 case。
  [run_skill_checks.py](scripts/run_skill_checks.py) 的規則 2 對 skill 目錄裡的 twin 帶 `--keep`，`check_parity.py` 有 `[WARN]` 時給 WARN；[run_skill_checks.md](scripts/run_skill_checks.md) 與中文版寫出這一點。
  Forge 要做的：
  - 不用做事；hook 用的是 SkillsGestalt 的 `hooks.py`。
  - commit 改到 skill 以外有 twin 的英文檔時，同一個 commit 經 chinese skill 改 twin；不必改 twin 時加 `No twin change:` 行。
  - 規則 12 會開始報 keep-English 與沒加粗的 glossary term 的 WARN：讀過，需要時經 chinese skill 改。
  - 記錄 hooks.md 或 run_skill_checks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **imp-app 不寫 MD report，每個 app 的歷史改成 `docs/History.md`**（Task 162）：
  [imp-app](skills/imp-app/SKILL.md) 的 SKILL pair 拿掉 MD report 與 `reportDir`；**prompt log** 改成 `{appDir}\docs\History.md`，除了 `start` 之外每個 command 追加一筆，標題是 `## {n} {command} - run {yymmdd}.{N}, {yyyy-mm-dd}`。
  `test` 與 `deploy` 也寫一筆；「test、start 與 deploy 不改 app dir」改成「不改 code file 與 app document」；第一筆之前的文字當文字讀；skill 不 commit 它，結尾提醒使用者。
  [resolve_session.py](skills/imp-app/scripts/resolve_session.py) 不再印 `mdReport`，也沒有 `--report-dir`；README pair 的表、DFD 與相依樹跟著改；[gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 的例子路徑改成 `History.md`。
  Forge 要做的：
  - 每個 app 的 `docs/Prompts.md` 手動改名成 `docs/History.md`，在原本的內容之上加一行 `## Before History.md`，舊內容不轉換格式；imp-app 不自己搬。
  - `report/imp-app/` 裡舊的 MD report 不再更新，可以留著，也可以刪掉。
  - 傳 `--report-dir` 給 `resolve_session.py` 的地方，拿掉它。
  - 記錄 imp-app 或 gen-rsdc-app 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **`check_rsdc.py` 的規則 9 對 inline code 也改成單向計數**（Task 158.8）：
  [check_rsdc.py](scripts/check_rsdc.py) 的 `--tw`：twin 的一節少了英文那一節的某個 inline code，或多出英文沒有的 inline code，才是 FAIL；同一個 inline code 寫得比英文多次不再是 FAIL，跟 chinese 的 `check_parity.py` 一樣。
  章節引用仍要兩邊相同。
  [check_rsdc.md](scripts/check_rsdc.md) 與中文版的規則 9 寫出這個例外，`test_check_rsdc.py` 多兩個 case。
  Forge 要做的：
  - 不用做事；RSDC pair 只會少報 FAIL。
  - 記錄 `check_rsdc.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **hook 的規則 14：commit 的 Markdown 檔要合 md-style**（Task 158.10）：
  新的 [check_md_style.py](scripts/check_md_style.py) 與 `test_check_md_style.py`；[md-style.md](rules/md-style.md) 與中文版加「Checks of check_md_style.py」一節，7 條：clean mode 的 `reformat_md.py` 不改這份檔、`*` 清單、heading 的 `**` 與 `1\.`、匯出檔的 citation marker（FAIL），不必要的跳脫、不在 fenced block 的 directory tree（WARN），沒有 frontmatter 的 twin 句子一對一（FAIL）。
  [hooks.md](hooks/hooks.md) 與中文版、`hooks.py` 的 pre-commit 加規則 14：commit 新增或修改 Markdown 檔時跑 `check_md_style.py --index`；`skill-groups/external/` 與 `archived/` 不查。
  `reformat_md.py` 不再把 `**X**：` 開頭的欄位行接到上一行；`check_tasks.py` 的規則 21 接受「當天摘要」子項目的續行；SkillsGestalt 的 89 份 Markdown 已 reformat。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 在「follow md-style.md」後加一句，說規則 14 查它。
  Forge 要做的：
  - 跑 `python <common>/scripts/gen_config.py`，讓 `AGENTS.md` 有這一句。
  - 跑 `python <common>/scripts/check_md_style.py --all`；有 FAIL 的檔，以 `python <common>/skills/reformat-md/scripts/reformat_md.py --mode clean <檔>`（一對檔加 `--twin`）改好再 commit，不然改到它的 commit 被規則 14 擋下。
  - 記錄 md-style.md、hooks.md、AGENTS-tmp.md、`check_tasks.md` 或 reformat-md 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **chinese 的 `check_parity.py` 多三項檢查，inline-code span 改成單向計數**（Task 158.8）：
  [check_parity.py](skills/chinese/scripts/check_parity.py)：有 frontmatter 的 twin，`description` 不寫成 `description: >-` 就是 FAIL，template 的 placeholder 除外；表格列以外，半形的 `,`、`;`、`:`、`?`、`!` 緊貼中文字，以及同一段落在兩個中文字之間斷行，都是 WARN；inline-code span 改成單向計數：twin 次數少於來源檔，或來源檔沒有的 span 才是 FAIL，中文重複一個名稱不再算錯。
  新的 `test_check_parity.py` 有 13 個 case，`run_skill_checks.py chinese` 會跑它；[chinese](skills/chinese/SKILL.md) 的 SKILL pair 寫出這幾項，README pair 以它取代手動測試。
  Forge 要做的：
  - Forge 自己的 twin 跑一次 `check_parity.py`：`description` 不是 `>-` 的 SKILL twin 會從 PASS 變成 FAIL，經 chinese skill 改成 folded block；新的 WARN 照 chinese 的 MUST FOLLOW 改。
  - 記錄 chinese 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **task-rules.md 拿掉 `check_tasks.py` 已擋的格式規則，只留一行指向 rule doc**（Task 158.12）：
  [task-rules.md](rules/task-rules.md) 與中文版：子 task 的檔名與標題、摘要檔的節與表的格式、七個章、`[ ]` 的寫法、當天摘要的格式、表的粗體行與 commit 主旨的格式，各改成一行指向 [check_tasks.md](scripts/check_tasks.md) 的規則編號；agent 要做的動作，例如維護三張表、換圖示、重寫過完的一天，各留一句。
  從 317 行、約 5,621 token 縮到 274 行、約 4,690 token。
  Forge 要做的：
  - 記錄 task-rules.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **run data 的形狀搬進 save_step.md；run-data-rules.md 與 skill-writing.md 拿掉程式已擋的細節**（Task 158.12）：
  [save_step.md](scripts/save_step.md) 與中文版加「The Shape of the Run Data」一節：Run Number 的格式、step file 的名稱與內容、run record 的路徑與欄位、時間格式、`stopped_at` 怎麼寫；八條規則改放在「The Rules」一節，編號不變。
  [run-data-rules.md](rules/run-data-rules.md) 與中文版：這些形狀各改成一句指向 save_step.md；script 的暫存目錄與 root 改成一句指向 [lint_skill.md](skills/check-skill/scripts/lint_skill.md) 的規則 3、4；Working Dir 的選擇指向規則 2；「Working Dir 不在就建立」拿掉，step saver 會建立。
  約 3,284 token 縮到約 2,626 token。
  [skill-writing.md](rules/skill-writing.md) 與中文版：不用 LLM 與單一 agent 的工具名，各指向 lint_skill.md 的規則 10、11。
  Forge 要做的：
  - 記錄 run-data-rules.md、skill-writing.md 或 save_step.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記；引用 run record 欄位的地方，改指 save_step.md。

### 2026-11-28

- **hook 的規則 13：改到 twin 的 commit 要有 chinese 的 run**（Task 158.15）：
  [hooks.md](hooks/hooks.md) 與中文版、`hooks.py` 的 commit-msg 加規則 13：commit 裡新增或修改的每份 `-tw.md`，要有一次 `completed` 的 chinese run 的 prompt 指名它的 source file，而且這次 run 不早於 twin 的最後一次 commit；commit message 的 `No chinese run: <twin 的路徑> - <原因>` 讓那份 twin 通過。
  [gen-skill](skills/gen-skill/SKILL.md) 的「絕不手寫 TW twins」縮成一行，指向這條規則。
  Forge 要做的：
  - Forge 自己的 twin：以 chinese skill 改它，或在 commit message 為每份 twin 寫一行 `No chinese run: <路徑> - <原因>`，例如一次性 script 改了許多 twin 時；不然 commit 被擋下。
  - chinese 的 run record 在 git 忽略的 `database/skill-runs/chinese/`，所以規則只認這台電腦上的 run。
  - 記錄 hooks.md 或 gen-skill 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **共用的 step saver `save_step.py` 取號、寫 step file 與 run record，`lint_skill.py` 的 rule 15 要 skill 跑它**（Task 158.9）：
  asd-ste 的 `save_step.py` 搬到 [scripts/save_step.py](scripts/save_step.py)，有 rule doc [save_step.md](scripts/save_step.md) 與中文版、`test_save_step.py`：`--skill` 指名 skill，`--new-run` 取號並寫出 run record，`--run --step` 存 step；Working Dir 照 skill 的 `SKILL.md` 決定，沒有 Working Dir 的 skill 只更新 run record；`--in-run` 給在別的 skill 的 run 裡執行的 skill 用；不合 8 條規則就 `[FAIL] rule N`，以 2 結束。
  common 的 19 個 skill 的 Step 0 以它取號，每個 step 以它更新 run record；imp-app 的 `resolve_session.py` 以它取號，imp-app 以 `--no-step-file` 跑它。
  [run-data-rules.md](rules/run-data-rules.md)、[SKILL-tmp.md](templates/SKILL-tmp.md) 與中文版寫明 step saver；[lint_skill.md](skills/check-skill/scripts/lint_skill.md) 加 rule 15：Obey run-data-rules.md 的 skill，`SKILL.md` 要指名 `save_step.py`。
  Forge 要做的：
  - Forge 自己的 skill：Step 0 以 `python <common>/scripts/save_step.py --skill <skill> --new-run --prompt ... --model ...` 取號，每個 step 以 `--run --step` 更新 run record；沒做時 `lint_skill.py` 的 rule 15 報 FAIL，hook 的規則 12 擋下改到它的 commit。
  - 用過 asd-ste 的 `scripts/save_step.py` 的地方，改用 `common/scripts/save_step.py`，並加上 `--skill asd-ste`。
  - 記錄 run-data-rules.md、SKILL-tmp.md、`lint_skill.md` 或改過的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **新的 `embed_views.py` 把 C4 的 view 原樣放進 RSDC；gen-rsdc-skill 與 gen-rsdc-app 用它**（Task 175）：
  [embed_views.py](scripts/embed_views.py) 把文件中 mermaid block 裡的每一行 `{VIEW:<key>}` 換成 `views/structurizr-<key>.mmd` 的內容，不改一個字；某個 placeholder 沒有 view 檔或不在 mermaid block 裡時，什麼都不寫，以 1 結束；`test_embed_views.py` 有 7 個 case。
  [gen-rsdc-skill](skills/gen-rsdc-skill/SKILL.md) 的 Step 7 與 [gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 的 Step 3 與中文版：寫 RSDC 時每個 mermaid block 只寫 `{VIEW:<key>}`，寫好之後跑 `embed_views.py`，不再手抄 view；兩個 skill 的 README pair 在相依樹、Files Each Step Uses 與檔頭引用區記下它。
  Gen-rsdc-skill 的 Step 4 與 Step 6 也改了：component 取自 C4 model，一個可以執行幾個 stage；Step 6 也把 `workspace` 與 view 的標題改成 system name。
  gen-rsdc-app 的 Step 2 多問 software system 的名稱，Step 4 寫 `englishFixes`。
  Forge 要做的：
  - 不用做事；下次跑這兩個 skill 時就用新的做法。
  - 記錄這兩個 skill 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **兩份 RSDC template 補上試跑時不清楚的四處**（Task 175）：
  [RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 與中文版：template 的連結緊接在 `> [[data-types]]` 之下、兩個 STE 連結之上，完成時也刪掉 `> Version:` 那一行，跟 app template 一樣；2.1 加 `{PERSON}` 一列；2.1 與 2.9 寫明程式用自己的位置時照實寫，並寫成 4.6 的 defect；2.6 寫明程式碼補上預設值時不加 Default 欄，預設值寫在 2.7，並寫成 4.6 的 defect。
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與中文版：2.1 加 `{PERSON}` 一列；2.6 加同樣的預設值說明。
  Forge 要做的：
  - 從這兩份 template 寫的 RSDC，`depends_on.py check` 會報 template 的 CHANGED：下一次跑 gen-rsdc-skill 或 gen-rsdc-app 時照新的 template 補上，再重記。
- **clean-checkpoints 沒有 `tasksDir` 與 `taskSummary` 時用預設的位置**（Task 175）：
  [clean_checkpoints.py](skills/clean-checkpoints/scripts/clean_checkpoints.py) 在 `config.yaml` 沒有這兩個 key 時，改用 `tasks` 與 `dashboard/task-summary.md`，跟 task-rules.md 與 `hooks.py` 一樣；以前它這時不看開著的 task，所以開著的 task 提到的 item 也會列成 clean item。
  [clean-checkpoints](skills/clean-checkpoints/SKILL.md) 的 SKILL.md 寫明這兩個預設，也寫明檔案的 item 也比對不含副檔名的名稱，這是程式本來就做的。
  Forge 要做的：
  - 不用做事；沒設這兩個 key 的 Forge，下次跑 clean-checkpoints 時會保留開著的 task 提到的 item。
  - 記錄 clean-checkpoints 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **hook 的規則 12 跳過沒有值的 skill group**（Task 158.5）：`skillGroups` 有一個沒有值的 skill group 時，例如照 [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 寫的空的 `external:`，[hooks.py](hooks/hooks.py) 的規則 12 以 `TypeError` 結束，每個 commit 都被擋下；現在跳過它。
  [hooks.md](hooks/hooks.md) 與中文版的例外多一項，`test_hooks.py` 多一個 case。
  Forge 要做的：被擋下的 commit 再 commit 一次；記錄 hooks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **`check_rsdc.py` 多了三條有編號的規則，gen-rsdc-app、imp-app、check-rsdc 與 imp-home 用上它們**（Task 158.7）：
  [check_rsdc.py](scripts/check_rsdc.py) 與新的 rule doc [check_rsdc.md](scripts/check_rsdc.md) 及中文版：規則 1 `--forbid NAME`，可以給很多次，app 的 design pair 英文與 twin 有其中一個名稱就 FAIL，fence 與路徑裡的不算，別的 RSDC 只給 WARN；規則 2 `--record-hash` 與 `--verify-hash`，單獨執行，記下與比對 RSDC 和 twin 的 SHA-256；規則 3 有 `--skill` 時，SKILL.md 的程式檔名與 `--flag` 不在 RSDC 第 2 章就 WARN。
  其他約 110 項檢查還沒有編號。
  新的 `test_check_rsdc.py` 有 10 個例子。
  [gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 與 [imp-app](skills/imp-app/SKILL.md) 的兩次呼叫加上 `--forbid` 名單；[check-rsdc](skills/check-rsdc/SKILL.md) 在 Step 1 記下 hash、Step 4 結束前比對；[imp-home](skills/imp-home/SKILL.md) 的 update 改完 target 的文件後，對 Home-RSDC pair 跑 `--tw --keep`，對 Wireframe pair 跑 `check_parity.py`；四個 skill 的 README 與中文版跟著改。
  Forge 要做的：
  - Forge 自己寫 app RSDC 的 skill，可以照樣給 `check_rsdc.py` 加 `--forbid` 名單：寫它的 skill、呼叫它的 skill 與工具；不要放 `c4`，「C4 model」是一般的詞。
  - 記錄 check_rsdc.py、c4/SKILL.md 或 gen-rsdc-app/SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **run record 不再記每個 step 的時間，`prompt` 改成清單 `prompts`**（Task 169）：
  [run-data-rules.md](rules/run-data-rules.md) 與中文版：run record 的欄位是 `skill`、`run`、`prompts`、`result`、`stopped_at` 與 `end`；`prompts` 每個 command 一項，有 `prompt`、`model` 與 `begin`，重新開始一次執行的 `run step N` 加一項；每個 step 結束時更新 run record，也就是重新寫出 `stopped_at`，最後一個 step 寫 `result: completed` 與 `end`；`steps` 清單與每個 step 的 `time` 拿掉，有 `prompt` 與 `steps` 的舊檔照原樣留著。
  [SKILL-tmp.md](templates/SKILL-tmp.md) 與中文版、common 的 19 個 skill 與 12 份中文版：「Add this step to the run record」改成「Update the run record」，Run record 的定義改成記下 prompt、AI model、時間與結果；README 與中文版跟著改。
  asd-ste 的 `save_step.py` 不再收 `--title` 與 `--begin`，`--new-run` 要 `--model`，`--run` 帶 `--prompt` 與 `--model` 時加一項 `prompts`；imp-app 的 `resolve_session.py` 寫 `prompts: []`；`lint_skill.py` 的 rule 14 也擋 MUST FOLLOW 裡的 `` `prompts` `` 與 `time.begin`、`time.end`、`time.taken`。
  Forge 要做的：
  - Forge 自己的 skill：「Add this step to the run record」改成「Update the run record」，拿掉讀每個 step 時間的指示；寫 run record 的 script 照新的欄位寫。
  - Forge 的 skill 的 MUST FOLLOW 若抄了每個 step 的時間或 `prompts`，`lint_skill.py` 的 rule 14 會報 FAIL：刪掉，只留 Obey 行。
  - 舊的 run record 不用轉。
  - 記錄 run-data-rules.md、SKILL-tmp.md、`lint_skill.md` 或改過的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **hook 的規則 1 接受 `agencies` 裡的 chore；pull-forge 的 template 改寫 step**（Task 176）：
  [hooks.py](hooks/hooks.py) 的規則 1：`chore <name>: ` 的 `chores/<name>.md` 不在 index 裡時，如果 `config.yaml` 的 `agencies` 恰好有一個 agency 有這個檔、檔裡沒有 `**Private**：` 行，而且 index 裡的 chore 摘要表有一列以文字寫出 `<name>`，就放行；[hooks.md](hooks/hooks.md) 與中文版寫明這個例外，`test_hooks.py` 多了 4 個 case。
  [pull-forge-tmp.md](templates/forge/chores/pull-forge-tmp.md) 第 27 與 42 行的「步驟」改成 step，`check_chores.py` 的規則 19 不再擋下從它複製的 chore。
  Forge 要做的：
  - 做 follow-gestalt、keep-english 等 SkillsGestalt 的 chore 之後，以 `chore <name>: ` commit；hook 用的是 SkillsGestalt 的 `hooks.py`，不用另外做事。
  - 已從 template 複製 pull-forge 的 Forge，把自己 `chores/pull-forge.md` 的這兩處「步驟」改成 step，否則 `check_chores.py` 的規則 19 是 FAIL。
  - 記錄 hooks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **README 開頭多一章 `# Overview`，check-skill 的判準 1.23 檢查它**（Task 157）：
  [README-tmp.md](templates/README-tmp.md) 與中文版在三段說明之後、`# When the Skill Runs` 之前加 `# Overview`：一段短文說 skill 做什麼、何時用；一張 Step、Does、Reads、Writes 四欄的表，每個 step 一列，名稱與 SKILL.md 的標題相同；skill 目錄裡 step 使用的 script、reference 與 asset 的清單；最後一句指向 Step Purposes 與 Files Each Step Uses。
  [gen-skill](skills/gen-skill/SKILL.md) 的 Step 5 與中文版照它寫新 skill 的 Overview；common 的 19 份 README 與 12 份 twin 都已補上。
  [check-skill](skills/check-skill/SKILL.md) 的 `scan_skill.py` 多了 `readme_shape.overview` 這個 fact；[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 與中文版加了判準 1.23：表漏 step、名稱不符或順序錯是 issue，清單漏檔或列了不存在的檔是 recommendation；缺 `# Overview` 由判準 1.2 報 issue。
  Forge 要做的：
  - Forge 自己的每個 skill 的 README 與 twin 補上 `# Overview`，寫法照 README-tmp.md；沒有的話 check-skill 會報判準 1.2 的 issue。
  - 記錄 README-tmp.md、gen-skill 的 SKILL.md 或 checking-criteria.md 的檔，`depends_on.py check` 會報 CHANGED：讀過、補好 Overview 後以 `depends_on.py record` 重記。
- **check-skill 多了 `lint_skill.py`，`run_skill_checks.py` 加規則 7 跑它**（Task 158.2）：
  新的 [lint_skill.py](skills/check-skill/scripts/lint_skill.py) 與 rule doc [lint_skill.md](skills/check-skill/scripts/lint_skill.md) 及中文版，13 條規則：一個 Working Dir 或沒有、不用系統暫存目錄、不從自己的檔找 workspace root、刪掉自己的暫存目錄、`SKILL.md` 沒有寫死的 report 路徑與 scratchpad、有 README 與它的 twin、不用 LLM、不寫只有一個 agent 才有的 tool、commit 前先問使用者報 FAIL；往後引用與 README 沒寫到的寫檔報 WARN。
  `--all` 不檢查 `external`。
  [run_skill_checks.md](scripts/run_skill_checks.md) 與中文版加了規則 7：對每個 skill 跑 `lint_skill.py`，它的每個 FAIL 都是 FAIL，WARN 合成一行；所以 hook 的規則 12 在 commit 改到 skill 時也跑它。
  check-skill 的 Step 2 把 `lint_skill.py` 的輸出存成 **lint file**，Step 3 照 [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 從它取得 finding；criteria 1.7、1.11、1.12、1.14、1.15、1.18、2.2、5.6、5.7 與 5.8 各加一行指向 lint，1.14 缺 README twin 從 recommendation 改成 issue，新的 1.22 是 commit 前要有 gate。
  Forge 要做的：
  - Forge 自己 repo 裡的 skill：`lint_skill.py` 報 FAIL 時，commit 會被擋下，照訊息的 `lint_skill.md rule N` 修好；先跑 `python <common>/skills/check-skill/scripts/lint_skill.py --all` 看有沒有要修的。
  - 記錄 checking-criteria.md、run_skill_checks.md 或 hooks.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **MUST FOLLOW 不再重述 run-data-rules.md，`lint_skill.py` 的規則 14 擋重述**（Task 158.2）：
  asd-ste、ask-note、check-rsdc、check-wiki-doc、compile-skill、gen-skill、write-note 與 write-note-new-files 的 `SKILL.md` 與中文版，刪掉 Obey run-data-rules.md 那一行之後重述的 `result: stopped`、`stopped_at`、`result: completed` 與系統時鐘；skill 自己特有的規則留著。
  [gen-skill](skills/gen-skill/SKILL.md) 與中文版寫明新 skill 不加這種條文；[lint_skill.md](skills/check-skill/scripts/lint_skill.md) 與中文版加了規則 14：`# MUST FOLLOW` 有 run-data-rules.md 的 Obey 行，又寫這些字就 FAIL，step 的內文不算。
  Forge 要做的：
  - Forge 自己的 skill 若在 MUST FOLLOW 重述這些規則，`lint_skill.py` 會報 FAIL，hook 的規則 12 也會擋下改到它的 commit：刪掉重述，只留 Obey 行。
  - 記錄這 8 份 `SKILL.md` 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
- **「改 skill 之前先讀 README」只留在 AGENTS-tmp.md，並指向兩個檢查**（Task 158.2）：
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Skills 一節寫明：`check_change_tree.py` 檢查一起要改的檔，hook 的規則 4 在每次 commit 執行它；改完跑 `run_skill_checks.py <skill>`，hook 的規則 12 在改到 skill 的 commit 也執行它；其他檢查，例如 `/check-skill`，自己做。
  [skill-writing.md](rules/skill-writing.md) 與中文版刪掉同一條規則的第一條，做法沒變。
  Forge 要做的：
  - 跑 `gen_config.py`，重新產生 AGENTS.md。
  - 記錄 skill-writing.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。

- **RSDC 不是 STE 時，`check_rsdc.py` 給 `[FAIL]`**（Task 141）：
  [check_rsdc.py](scripts/check_rsdc.py) 的 `STE_FAILS` 改成 `True`：`--rsdc` 的 STE 檢查沒通過時，從 `[WARN]` 變成 `[FAIL]`，`check_rsdc.py` 以 1 結束。
  [RSDC-Standard.md](references/RSDC-Standard.md) 與中文版的 261121 一節、[check-rsdc](skills/check-rsdc/SKILL.md) 的 SKILL.md 與中文版跟著改；SkillsGestalt 的 3 份 RSDC 已是 STE，MermaidView-RSDC 已刪掉。
  [gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 與 [gen-rsdc-skill](skills/gen-rsdc-skill/SKILL.md) 的 STE 一步改成：STE 檢查必須通過，只有用字警告可以附原因留下；`steLeft` 只記用字警告。
  [imp-app](skills/imp-app/SKILL.md) 的 doc 多一句：STE 檢查的 `[FAIL]` 也讓 RSDC Checker 失敗。
  Forge 要做的：
  - 自己的 RSDC 跑 check-rsdc 或 `check_rsdc.py --rsdc` 時，若它不是 STE，現在是 `[FAIL]`：以 asd-ste 把它改成 STE，或在 `check_rsdc.py` 把 `STE_FAILS` 暫時改回 `False`。
  - 記錄 RSDC-Standard.md、兩份 template、`check_rsdc.py` 或 gen-rsdc-app 的 SKILL.md 的檔，`depends_on.py check` 會報 CHANGED：讀過之後以 `depends_on.py record` 重記。

- **hook 多了 pre-commit 的規則 12：commit 改到 skill 的檔，就跑那個 skill 的檢查**（Task 158.5）：
  新的 [run_skill_checks.py](scripts/run_skill_checks.py) 與 rule doc [run_skill_checks.md](scripts/run_skill_checks.md) 及中文版，6 條規則：skill 在 skill group 裡、每個 `X-tw.md` 與 `X.md` 通過 `check_parity.py`、README 的 header quote 沒有改動、skill 的 test 通過、README 的 ` ```checks ` 區塊每個指令 exit 0、`check_change_tree.py` 沒有漏改的檔。
  `--index` 檢查 commit 裡的檔，`--skip` 跳過指定的規則。
  [hooks.md](hooks/hooks.md) 與中文版加了規則 12：commit 改到 repo 裡某個 skill group 的 skill 時，hook 執行 `run_skill_checks.py --index --skip 3,6`，FAIL 就擋下 commit；規則 3 與 6 由 hook 的規則 8 與 4 做。
  新的 [run_tests.py](scripts/run_tests.py) 與 rule doc [run_tests.md](scripts/run_tests.md) 及中文版：跑 skill group 裡每個 `test_*.py` 與 `test_*.js`（用 `node`）。
  rule doc 與 skill 的 script 有了 test script，放在被測的 script 旁邊；imp-home 的 `setup_target.py` 移到 `scripts/`。
  [README-tmp.md](templates/README-tmp.md) 與中文版的「After a change」清單，`check_parity.py` 與 `depends_on.py check` 兩條縮成一行「`run_skill_checks.py {SKILL_NAME}`：沒有 `[FAIL]` 行，讀過每個 `[WARN]`」；common 的 19 份 README 與 twin 也照改，跑 test 的那幾條併進這一行，asd-ste 與 compile-skill 一行就能跑的指令搬進 ` ```checks ` 區塊。
  Forge 要做的：
  - Forge 自己的 skill group 若在它的 repo 裡，改到那裡的 skill 時，twin 沒過 `check_parity.py`、skill 的 test 失敗，或 checks 區塊的指令失敗，commit 會被擋下：照訊息的 `run_skill_checks.md rule N` 修好再 commit。
  - 改完 skill 可以先跑 `python <common>/scripts/run_skill_checks.py <skill>`，不用等 commit。
  - Forge 的 `common` 不在它的 repo 裡，規則 12 不檢查 `common` 的 skill。
  - 記錄 README-tmp.md 的 README，`depends_on.py check` 會報 CHANGED：讀過之後，照樣把清單的標準幾條縮成那一行，再用 `depends_on.py record <README> --target <header quote 裡 README-tmp.md 那條連結的路徑>` 重記；只能由程式跑的指令可以寫進 checks 區塊。

### 2026-11-27

- **gen-rsdc-app、gen-rsdc-skill 與 imp-app 的 doc 用 STE 寫英文 RSDC**（Task 161.4）：
  三個 skill 多一個 term **STE rules**，指 asd-ste 的 [ste-rules.md](skills/asd-ste/references/ste-rules.md)；MUST FOLLOW 規定英文 RSDC 用 STE 寫，原樣照抄 template 的行不動、連同它的用字警告，填了 placeholder 的行照 STE 寫、一行一句；`Technical words:` 行只列這份文件用到的字。
  [gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 的 Step 3、[gen-rsdc-skill](skills/gen-rsdc-skill/SKILL.md) 的 Step 9 與 [imp-app](skills/imp-app/SKILL.md) 的 doc 讀 `check_rsdc.py` 的 STE 結果 `ste/<RSDC 名稱>.txt`：關掉 `[FAIL]`，未核准的字換成核准字或改寫句子，再跑到通過，留下的連同原因記成 `steLeft`；imp-app 的 doc 只修它寫的句子。
  gen-rsdc-app 與 gen-rsdc-skill 也用 `depends_on.py record` 記下 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，每個連結一條指令；gen-rsdc-skill 的 Step 7 照 template 所說刪掉 `>` 的行，不再刪掉 STE 連結與 header note。
  Forge 要做的：
  - 記錄 gen-rsdc-app/SKILL.md、gen-rsdc-skill/SKILL.md、imp-app/SKILL.md 或 RSDC-Standard.md 的 README，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - 下一次 gen-rsdc-app、gen-rsdc-skill 或 imp-app 的 doc 寫出的英文 RSDC 是 STE；舊的 RSDC 在 `check_rsdc.py` 仍只是 STE 的 `[WARN]`，不擋 run。
  - Forge 自己寫 RSDC 的 skill 可以照同樣的方式加上 STE rules。

- **`check_tasks.py` 有了 rule doc，多了 7 條規則，keep-English 改成 FAIL**（Task 158.4）：
  [check_tasks.md](scripts/check_tasks.md) 與中文版寫出 29 條規則，每條有原因、例外、對錯例子與訊息；[check_tasks.py](scripts/check_tasks.py) 每行輸出印 `rule N`。
  新的規則：23 新 task 的號碼要大於 HEAD 與 `origin/main` 的最大號、24 `空號：` 行下面要有一句說明、25 不可留下 `Task-tmp.md` 的 placeholder、26 Status 的 `——` 之後要寫進度、27 `3. 規劃` 不可有括號裡的 date stamp，第 3 層以下的標題不可有日期、28 表格前要有 `**表 N：<name>**`，從 1 連號、不縮排、29 `6. 知識` 有 ✅ 的項目要有 link。
  規則 17 的 keep-English 從 WARN 改成 FAIL；只有規則 18 還會報 WARN。
  規則 25 認 `Task-tmp.md` 裡每一個 `{...}`，所以留下的 `{YYYY-MM-DD}` 與 `{尚未開始|進行中|完成|取消}` 也報 FAIL。
  新的 [new_task.py](scripts/new_task.py) 與 rule doc [new_task.md](scripts/new_task.md)：先 fetch origin，取 `tasks/`、`origin/main` 與 `空號：` 行的最大號加 1（`--parent N` 取 N.M），從 `Task-tmp.md` 做出檔，填好號碼、標題、狀態、日期與 `--why` 的原因，路徑已經有檔就停下。
  [check_chores.py](scripts/check_chores.py) 也有了 rule doc [check_chores.md](scripts/check_chores.md) 與中文版，20 條規則，每行輸出印 `rule N`；新的規則 19 對 chore 檔裡 keep-English 的 Flagged 譯法報 FAIL，規則 20 對 `-tw.md` 的 chore 檔報 FAIL。
  [task-rules.md](rules/task-rules.md) 與 [chore-rules.md](rules/chore-rules.md) 及中文版寫明這兩種 FAIL。
  [hooks.md](hooks/hooks.md) 與中文版加了 pre-commit 的規則 10 與 11：commit 改到 task 檔或 task 摘要時，hook 執行 `check_tasks.py --index`；改到 `chores/` 或 chore 摘要時，執行 `check_chores.py --index`，FAIL 就擋下 commit。
  `--index` 讓兩支 script 從 git 的 index 讀檔，別的 session 沒 stage 的改動不算；路徑照 `config.yaml` 的 `tasksDir`、`taskSummary` 與 `choreSummary`。
  Forge 要做的：跑一次 `check_tasks.py`，照每行的 `rule N` 與 rule doc 修好 `tasks/` 裡被擋下的檔，也跑一次 `check_chores.py`，把 chore 檔裡的譯法改回英文，例如補表格的名稱行、重編表號、拿掉 date stamp；改了別的 task 檔，就在那個檔的日誌記一筆。
  - 記錄 task-rules.md 或 chore-rules.md 的檔，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - [task-rules.md](rules/task-rules.md) 的 Numbers、摘要表的格式、Template、表格、日期與 Check 一節，以及 [chore-rules.md](rules/chore-rules.md) 的 Check 一節縮短了，改成指向 `check_tasks.md`、`check_chores.md`、`new_task.py` 與 hook 的規則 10、11；做法沒變。
    之後開新 task 用 `new_task.py`。

- **imp-app、gen-rsdc-app、chinese 與 check-skill 補上 run 261127.1 記下的不清楚之處**（Task 174）：
  [imp-app](skills/imp-app/SKILL.md) 的 vibe 在所有 requirement 做完後用 `run_tests.py` 跑一次 unit test，寫出 `unit-tests-{K}.json`，step file 記成 `unitTestsFile`；一個 test 都沒跑到也算沒做完。
  app 的 `README.txt` 寫出 runner 的跑法：`python -m unittest discover -s tests -t .` 與逐檔的 `node --test tests/<檔>`，並說明 deploy 不送 `tests\`。
  [code_hashes.py](skills/imp-app/scripts/code_hashes.py) 的 `--record` 只在每個 code file 都已 commit 時記下 commit，否則記 null 並寫 `commitNote`；這時 doc 的 `--diff` 不寫 diff，要整份讀每個改過的檔。
  新的 `test_code_hashes.py` 有 7 個 case。
  [gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 的 Step 4 在 chinese skill 結束後跑 `check_rsdc.py --tw --keep`，存成 `rsdc-check-tw.txt`；只有執行中的頁面能證明的 claim，除非 requirements record 引了有人在頁面上看到的內容，否則算 not verified。
  gen-rsdc-app 與 imp-app 的 doc 都透過 chinese skill 關掉 twin 的 `[FAIL]`，不手改 twin：英文的錯改英文，翻譯的錯刪掉 twin 再跑一次。
  [chinese](skills/chinese/SKILL.md) 的共用行照抄 template 的 twin，即使它翻掉了來源檔的 glossary term；這種用法的 `[WARN]` 不算不相符。
  gen-rsdc-skill 的 SKILL-tw.md 有 3 行「組件」改回 component。
  [check-skill](skills/check-skill/SKILL.md) 的 `scan_skill.py`：`assets/config.yaml` 也算 skill 自己的 config；受檢 skill 的 `assets/*-tmp.md` 標題算章名；句首的 Two 到 Ten 不算名稱的一部分。
  Forge 要做的：
  - 記錄 chinese/SKILL.md、gen-rsdc-app/SKILL.md 或 gen_config.py 的 README，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - imp-app 的 app：下一次 vibe 會多寫 `unit-tests-{K}.json`；`README.txt` 寫舊指令的，下一次 vibe 或 update 時改成新的跑法；reverse 或 doc 前先 commit 程式碼，lifecycle record 才記得下 commit。
  - gen-rsdc-app 寫的 RSDC twin，下一次 run 會被 `--tw` 檢查，`[FAIL]` 照上面的方式關掉。
  - 有 `assets/config.yaml` 或 `assets/*-tmp.md` 的 Forge skill，再跑一次 check-skill，原本的誤報會消失。

- **git hook 檢查每個 commit，`commit_own.py` 只 commit 自己的改動**（Task 158.6）：
  [hooks/](hooks/hooks.md) 有 `commit-msg` 與 `pre-commit` 兩個 hook，9 條規則寫在 [hooks.md](hooks/hooks.md) 與中文版：commit 的開頭要是 `task N: `、`task N.M: ` 或 `chore <name>: `，而且那個檔在 index 裡；不可有 `Co-Authored-By`；要在 `workBranch` 上、不在 `main`；加或刪 skill 之後 `AGENTS.md` 不可 stale；staged 的檔不可有看不見的字元（`U+3000` 除外）；這幾條擋下 commit。
  改了 `common/` 而沒改本檔、header quote 是 CHANGED、行尾改了，只報 WARN；commit message 寫 `No Forge change: <cause>` 就不報第一種。
  `commit-msg` 也執行 [check_change_tree.py](scripts/check_change_tree.py)（Task 158.1）。
  [gen_config.py](scripts/gen_config.py) 最後把 `core.hooksPath` 設成 common 的 `hooks/`，`--check` 時沒設就 FAIL。
  [commit_own.py](scripts/commit_own.py) 與它的 rule doc [commit_own.md](scripts/commit_own.md)：`--file` 給整個檔，`--edits` 給 HEAD 上的替換；index 不是空的、不在 `workBranch`、替換找不到一次就停下。
  [scan_invisible.py](scripts/scan_invisible.py) 找看不見的字元。
  [task-rules.md](rules/task-rules.md) 與 [chore-rules.md](rules/chore-rules.md) 及中文版的 Commits 一節縮成「用 `commit_own.py` commit」與「hook 檢查每個 commit」；[AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Co-Authored-By 兩行改成同樣的說法。
  Forge 要做的：跑一次 `gen_config.py`，裝上 hook，並重新產生 `AGENTS.md`；之後 commit 的開頭都要寫 task 或 chore，Forge 的 `tasks/` 與 `chores/` 要有那個檔；workspace 根目錄要有含 PyYAML 的 `.venv`，否則 hook 擋下 commit；`AGENTS.shared.md` 可以照本 agency 加一句 `No Forge change:` 的說明。

- **imp-app、c4、gen-rsdc-app、chinese 與 RSDC template 補上 run 261126.2 找到的 16 個不清楚之處**（Task 173）：
  [imp-app](skills/imp-app/SKILL.md) 的 Prompts.md 一個 command 一筆，`step_1.yaml` 與 `step_3.yaml` 的 `requirement` 改成 `requirements` 清單；`history` 的 `at` 用 `date '+%Y-%m-%dT%H:%M:%S%z'` 的格式；ownership check 的 claim 是別的 skill 的 `config.yaml` 裡的 `appDir`。
  imp-app 的 vibe 存 `vibe-{K}-probes.txt` 與 `vibe-{K}-server.log`，reverse 存 `reverse-{K}-{what}.yaml` 與 `reverse-{K}-server.log`，doc 的放進 `doc-{K}/`；拋棄式副本複製整個 app dir，只排除 `__pycache__\`；reverse 與 doc 提醒使用者把 pair 和 code 一起 commit。
  [Wireframe-tmp.md](skills/imp-app/assets/Wireframe-tmp.md) 寫明瀏覽器自己發的 request（例如 `/favicon.ico`）不是頁面的缺陷，顯示錯的值以外的缺陷只留在 Wireframe。
  [c4-modeling-rules.md](skills/c4/references/c4-modeling-rules.md) 的 action 多一個條件：server 呼叫或啟動另一個 container；[c4](skills/c4/SKILL.md) 在 C4 Dir 不存在時就建，併成同一個的 action 不寫進 `no_flow`。
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與中文版：Optional 的節沒有內容時保留標題、只寫 `The app has none.`，章號不往前補；2.6 的正文寫明缺 field 時給訊息、不補值；`> [[RSDC-App-tmp]]` 緊接在 `> [[data-types]]` 之下、兩個 STE 連結之上。
  驗證 run 之後再補：imp-app 的 step file 寫出 reverse 與 doc 存的 snapshot 與 server log、一條 requirement 一項；[c4](skills/c4/SKILL.md) 的 `step_1.yaml` 加 `merged`；Wireframe 沒有缺陷時第 6 章只寫 `The page has no defect.`；RSDC twin 的 `The app has none.` 寫成「app 沒有這一項。」。
  [chinese](skills/chinese/SKILL.md) 判 FULL 時只從 source 重建 twin；[run-data-rules.md](rules/run-data-rules.md) 加一條：沒有 Working Dir 的 skill 在別的 skill 的 run 中運作時，把要保留的檔放進那個 run 的 Working Dir。
  Forge 要做的：
  - 記錄 run-data-rules.md、chinese/SKILL.md、c4/SKILL.md 或 gen-rsdc-app/SKILL.md 的 README，`depends_on.py check` 會報 CHANGED，讀過、確認仍成立後重記。
  - 填好的 RSDC 記錄 `[[RSDC-App-tmp]]` 的會變成 CHANGED：下一次 doc 或 gen-rsdc-app 時，補回省略的 Optional 節並把章號改回 template 的，把 2.6 的兩句寫進正文，再重記。
  - 已有的 C4 model，server 只啟動 kernel 的 action，下一次 `/c4` 會多出 dynamic view。
  - imp-app 的 unit test 從 app config 讀 port，不寫死；Forge 的 app 裡寫死 port 的測試，在 update 的拋棄式副本上會失敗，下一次 update 時改掉。
  - [tw-keep-english.md](references/tw-keep-english.md) 與中文版加上 component、guard 與 kernel（版本仍是 261127）；做 keep-english chore，中文版裡的「組件」「守衛」「內核」改回英文。

- **gen-imp-app 搬到 `skill-groups/archived`**（Task 163）：gen-imp-app 不再是 `common` 的 skill，不能執行；`skill-groups/archived/` 不發佈。
  它為每個 app 產生 owner skill 的做法，已由 [imp-app](skills/imp-app/SKILL.md) 涵蓋；兩個 workspace 都沒有它的 run record，而 `wikiDir` 改名之後，它在 Step 0 就停。
  [gen-rsdc-app](skills/gen-rsdc-app/README.md) 的 README.md 與中文版不再把它列成使用 gen-rsdc-app 的 skill；Skills Dashboard 刪掉它的一列。
  Forge 要做的：
  - 執行 `gen_config.py` 更新 `AGENTS.md` 的 skill 表。
  - 已產生的 owner skill（例如 InvestForge 的 `imp-inv-ctl`、`imp-inv-database`、`imp-inv-tech-rank`）照常可用：它們不用 gen-imp-app，也不用它的 `check_owner_skill.py`。
  - 要為新的 app 寫程式，改用 imp-app；仍要用 gen-imp-app 的 Forge，把它的目錄從 `skill-groups/archived/skills/` 搬回自己的 skill group，先照 Task 165.2 改成 `{reportDir}` 與 `obsidian_link.py`，再以 check-skill 檢查。

- **glossary 多兩個 term：rule doc 與 rule script；tw-keep-english.md 換成 261127 版**（Task 158）：[glossary.md](references/glossary.md) 與中文版在 chore 之後加上 **rule doc**（列出一組規則的 Markdown 檔，每條有編號、原因、例外與對錯例子；agent 只在改規則或 skill，或跑 check-skill 時讀）與 **rule script**（依 rule doc 的規則檢查或產生檔案的 script，錯誤訊息寫出規則編號、行號與修法）。
  [tw-keep-english.md](references/tw-keep-english.md) 與中文版加上這兩列，Flagged 是「規則檔、規則文件」與「規則腳本、規則程式」；兩份的 Technical words 也加上這兩個 term。
  這邊的稽核找到 4 份中文版、6 行用「規則檔」；`check_tasks.py` 在 25 份 task 檔找到 83 處。
  Forge 要做的：做 keep-english chore；中文版與 task 檔裡指 rule doc 的「規則檔」，改成 rule doc；自己記錄 glossary.md 或 tw-keep-english.md 的檔會變成 CHANGED，讀過、確認仍成立後重記。

- **知識庫的 skill 寫進共用的 LLM wiki：沒設 `llmWikiDir` 就拒跑，每一節寫 `Forge: <名稱>`，連結由 `obsidian_link.py` 算**（Task 165.3）：
  `llmWikiDir` 是許多 Forge 共用的一個 Obsidian vault，例如 iCloud 的 `LlmWiki`；同一天的每日筆記、同一個標題的 topic 就合併，不分 Forge 的子目錄。
  [write-note](skills/write-note/SKILL.md)、[write-note-new-files](skills/write-note-new-files/SKILL.md) 與 [write-topic](skills/write-topic/SKILL.md) 每一節的第一行寫 `Forge: <workspace 的資料夾名稱>`；write-note-new-files 每個 Forge 一天一個 New Notes 節；write-topic 請使用者把圖檔存成 `<Forge>-<名稱>`，同名不覆寫。
  [ask-note](skills/ask-note/SKILL.md) 與 [check-wiki-doc](skills/check-wiki-doc/SKILL.md) 讀整個共用 vault；write-topic 與 ask-note 的連結改用 `obsidian_link.py`，common 不再有 `vaultName`；五個 skill 在沒有 `llmWikiDir` 時都拒跑。
  [glossary.md](references/glossary.md) 的 wiki 改成多個 agency 共用的一個 vault。
  Forge 要做的：
  - `config.local.yaml` 的 `llmWikiDir` 設成共用的 vault；沒有這個 vault 的電腦，在 iCloud 的 Obsidian Documents 建 `LlmWiki/`，從 [templates/forge/obsidian/](templates/forge/obsidian/) 複製 `.obsidian/`，在 Obsidian 開一次；再跑 `gen_config.py`。
  - 舊的知識庫資料（例如 InvLlmWiki 的 write-topic、plan、raw、config，LineForge 的 `wiki/`）要不要搬進共用 vault，由 Forge 自己決定；搬的話，同名的 topic 要合併，圖檔改名為 `<Forge>-<名稱>`。
  - Forge 自己的 skill 寫知識庫的，也照這三條規則：寫進 `{llmWikiDir}`、每一節寫 `Forge: <名稱>`、連結用 `obsidian_link.py`。
  - 記錄 SKILL-tmp.md 或 check-wiki-doc/SKILL.md 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。

- **`wikiDir` 拆開：MD report 寫進 workspace 的 `reportDir`，`wikiDir` 改名為 `llmWikiDir`；Obsidian 連結由 `obsidian_link.py` 算**（Task 165.1、Task 165.2）：
  新的 [obsidian_link.py](scripts/obsidian_link.py) 從檔往上找含有 `.obsidian` 的目錄當 vault，印出 `obsidian://` 連結；[run-data-rules.md](rules/run-data-rules.md) 寫明每個 workspace 的根目錄是 vault，git 保留 `.obsidian/`、只忽略 `workspace.json`。
  `config.shared.yaml` 與 [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 多了 `reportDir: report`（從 workspace 根目錄起算，進 git），`wikiDir` 改名為 `llmWikiDir`。
  [SKILL-tmp.md](templates/SKILL-tmp.md)、imp-app、imp-home、gen-rsdc-skill、gen-skill 與 [report-md-rules.md](rules/report-md-rules.md) 把 MD report 寫進 `{reportDir}\<skill>\`，連結改用 `obsidian_link.py`，不再有 `vaultName`；report 裡的連結只寫相對路徑。
  check-skill 的 Skills Dashboard 改在 workspace 的 `dashboard/skills.md`，每列的連結改成從 `dashboard/` 起算的相對路徑；check 3 檢查 `reportDir` 與 `llmWikiDir`。
  知識庫的 skill（ask-note、write-note、write-note-new-files、write-topic、check-wiki-doc）、`setup_forge.py`（`--wiki-dir` 改為 `--llm-wiki-dir`）、forge-setup.md 與 task-rules.md 只改名。
  gen-imp-app 不改，由 Task 163 移到 archived。
  Forge 要做的：
  - `config.local.yaml` 的 `wikiDir:` 改成 `llmWikiDir:`；`config.shared.yaml` 照 config-forge-tmp.yaml 加 `reportDir: report`，`wikiDir: "{wikiDir}"` 改成 `llmWikiDir: "{llmWikiDir}"`，再跑 `gen_config.py`。
  - common 的 skill（imp-app、imp-home、gen-imp-app、gen-rsdc-skill）留在 `wikiDir` 裡的舊 MD report，搬進 workspace 的 `report/<skill>/` 並 commit；裡面的 `file://` 與絕對路徑改成相對路徑。
  - `wikiDir` 裡的 `dashboard/skills.md` 搬進 workspace 的 `dashboard/skills.md` 並 commit；每列的 `vscode://file/<絕對路徑>` 連結改成從 `dashboard/` 起算的相對路徑。
  - Forge 自己的 skill 寫 MD report 的，改寫進 `{reportDir}\<skill>\`，連結用 `obsidian_link.py`；只讀寫知識庫的，`{wikiDir}` 改成 `{llmWikiDir}`。
    InvestForge 的 12 個 skill（check-*、report-*、imp-inv-*、select-stocks）屬於這一項。
  - 根目錄沒有 `.obsidian/` 或沒在 Obsidian 開過的，照 forge-setup.md 的 step 8 補上並開一次；`obsidian_link.py` 會對沒開過的 vault 給警告。
  - 記錄 SKILL-tmp.md、run-data-rules.md、report-md-rules.md、`depends_on.py`、task-rules.md 或 tw-keep-english.md 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。

### 2026-11-26

- **imp-app run 261126.1 的不清楚之處寫清楚：imp-app、RSDC-App-tmp、Wireframe-tmp、c4 與 chinese**（Task 167）：
  [imp-app](skills/imp-app/SKILL.md) 的 reverse 只寫 `Wireframe.md`，再以 chinese skill 寫 `Wireframe-tw.md`，parity 輸出存 `reverse-{K}-parity-wireframe.txt`；掃描頁面前以 `playwright-cli resize 1280 720` 固定視窗再讀回；update 照每一項 verification obligation 的 *Proven by* 重新證明，副本只改 app config 的 `port`；`history` 的欄位、`step_1.yaml` 的 `agreed` 寫明；[code_hashes.py](skills/imp-app/scripts/code_hashes.py) 在 git 一個改過的 code file 都沒有追蹤時不寫空的 `code-diff-{K}.txt`，`diffNote` 說明原因。
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與中文版多三處寫完就刪的 `>` 說明：`> Version:` 行也刪、一個 component 有多個檔時怎麼寫、handler 不讀 `mountedAt` 時怎麼寫；[Wireframe-tmp.md](skills/imp-app/assets/Wireframe-tmp.md) 說頁面沒有表格時第 2 章怎麼寫。
  [c4](skills/c4/SKILL.md) 的 Step 5 以 `find` 刪舊的 `.mmd`，[c4-modeling-rules.md](skills/c4/references/c4-modeling-rules.md) 說兩個 control 併成一張 dynamic view 時怎麼命名；[chinese](skills/chinese/SKILL.md) 的 Step 4 在 git 忽略 source file 時也跳過 commit。
  Forge 要做的：
  - 記錄 chinese/SKILL.md、c4/SKILL.md 或 RSDC-App-tmp.md 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。
  - 自己的 RSDC 若記錄了 RSDC-App-tmp.md，會報 CHANGED；template 只多了寫完就刪的說明，讀過之後重記。

- **check-skill 的 check 1 多兩條 criterion：1.20 Steps and the scripts they run、1.21 Formats that a later check requires**（Task 171）：[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 比對 step 說 script 檢查、印出、exit 與寫出的，跟 script 實際做的；以及後面 step 的 script 要求的格式，寫檔的 step 有沒有交代。
  [chinese](skills/chinese/SKILL.md) 照新條修了兩處：Step 3 的 shared line 只在 source 沒有 frontmatter 時檢查；Step 2 說章節引用也逐字照搬。
  Forge 要做的：
  - 對自己的 skill 重跑 `/check-skill`，1.20 或 1.21 報出的 entry 照選擇修。
  - 記錄 chinese/SKILL.md 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。

- **chinese 的三個 script 以 workspace root 解讀相對路徑；`# MUST FOLLOW` 改以一行 Obey 遵守 keep-English list**（Task 170）：[scan_md.py](skills/chinese/scripts/scan_md.py)、[check_parity.py](skills/chinese/scripts/check_parity.py) 與 [diff_md.py](skills/chinese/scripts/diff_md.py) 的相對路徑，改成相對於從目前目錄往上第一個有含 `skillGroups` 的 `config.yaml` 的目錄，如 [run-data-rules.md](rules/run-data-rules.md) 所說；絕對路徑照舊；在 macOS 與 Linux 上，路徑裡的 `\` 也當作分隔符號。
  [chinese](skills/chinese/SKILL.md) 的 `# MUST FOLLOW` 不再自己寫一份清單的規則，改成一行 Obey [tw-keep-english.md](references/tw-keep-english.md)；**TW twin** 的定義加上「單獨的 twin 一律指 TW twin」；Step 2 改指向清單的「Adding a term」一節；重述 run-data-rules.md 的 `result: stopped` 那一行拿掉；README 的 Dataflow 多三個藍色箭頭。
  Forge 要做的：
  - 從 workspace root 執行這三個 script 的，結果不變，不必改；從別的目錄以相對路徑執行的，路徑改成相對於 workspace root。
  - 記錄 chinese/SKILL.md 或 `diff_md.py` 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。

- **`check_parity.py` 比對中文版的 `技術用字：` 行與英文版的 `Technical words:` 行**（Task 168）：[check_parity.py](skills/chinese/scripts/check_parity.py) 新增一項 FAIL：兩邊 fence 外的第一行，字、順序與大小寫都要相同，中文版以 `、` 分隔、以 `。` 結尾；只有一邊有這一行也是 FAIL。
  [chinese](skills/chinese/SKILL.md) 的 Step 2 加上「照抄技術用字」，Step 3 的清單加上第 12 項；記錄 chinese/SKILL.md 的 README 會報 CHANGED。
  Forge 要做的：
  - 對每一份有 `技術用字：` 行的中文版跑 `check_parity.py`；FAIL 的，照英文版的 `Technical words:` 行改中文版那一行。
  - 記錄 chinese/SKILL.md 的 README，`depends_on.py check` 會報 CHANGED，讀過之後重記。

- **ste-custom.md 多 66 個專案核准字，各 STE 檔的 Technical words 拿掉已核准的字，不再單獨寫 model**（Task 161.6）：[ste-custom.md](skills/asd-ste/references/ste-custom.md) 與中文版收了 3 份以上 STE 檔列為 technical word 的 63 個字，例如 skill、template、commit、session、repository、chore、Forge、git，以及 C4 model 與 AI model；standard 也核准為名詞，fence 有 fenced 這個形式。
  單獨的 model 一律寫成 C4 model 或 AI model：[README-tmp.md](templates/README-tmp.md) 與 [SKILL-tmp.md](templates/SKILL-tmp.md) 的 Run record 定義與 Dataflow 那一句改成「the time and the AI model of each step」「adds its time and its AI model」，common 的 skill 照抄的句子與中文版跟著改。
  21 份 STE 檔的 `Technical words:` 行拿掉字典或 ste-custom.md 已核准的字與沒用到的字，中文版的 `技術用字：` 行跟著改；[task-rules.md](rules/task-rules.md) 一句 21 個字的指示句拆成兩句。
  Forge 要做的：
  - 記錄 ste-custom.md 的 STE 檔會報 CHANGED；照 ste-custom.md 的說明以 `draft.py recheck` 重新檢查並重記。
    `Technical words:` 行列了這些新核准字的，可以拿掉；`check_ste.py` 以「approves anyway」的 INFO 列出它們。
  - 記錄 RSDC-Standard.md、data-types.md、DFD.md、md-style.md、run-data-rules.md、skill-writing.md、task-rules.md、兩份 RSDC template 或 README-tmp.md、SKILL-tmp.md 的檔，`depends_on.py check` 會報 CHANGED；這些檔只改了 `Technical words:` 行、model 的寫法與 task-rules.md 那一句，讀過之後重記。
  - 自己的 skill 若照抄了 Run record 的定義，可以把 model 改成 AI model；STE 檔若單獨寫 model，又沒有把 model 列為 technical word，`check_ste.py` 會報它不在字典裡。

- **兩份 RSDC template 改成 STE，ste-custom.md 多 99 個專案核准字**（Task 161.3）：[RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 與中文版由 asd-ste run 261121.1 的 STE 版取代，[RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 與中文版由 run 261126.1 的取代；header quote 宣告 `[[ASD-STE100_ISSUE9.pdf]]` 與 `[[ste-custom]]`，header note 有 STE 的說明與 `Technical words:` 行，填好的 RSDC 保留這兩行；3.3 的粗體標題改成 `**Node serves and spawns, and Python decides.**`。
  [ste-custom.md](skills/asd-ste/references/ste-custom.md) 多了 RSDC 常用的 99 個字，例如 app、file、path、table、user、command、token、workspace，以及 call、load、mount、print、serve 等動詞。
  [check_rsdc.py](scripts/check_rsdc.py) 不把 template 的 STE header note 當作要刪的說明，也不要求 RSDC 保留兩個 STE 連結。
  Forge 要做的：
  - 自己的 RSDC 若記錄了兩份 template 之一，`depends_on.py check` 會報 CHANGED；RSDC 改成 STE 之後再重記。
    在那之前，`check_rsdc.py` 對它的中文版會多一個共用句子的 `[WARN]`。
  - 記錄 ste-custom.md 的 STE 檔會報 CHANGED；照 ste-custom.md 的說明以 `draft.py recheck` 重新檢查並重記。
    `Technical words:` 行列了這些新核准字的，可以拿掉。

- **`depends_on.py` 找不到 vault 時，改以 `--config` 的 skillGroups 找 `[[Name]]`**（Task 159）：以前一份文件往上都沒有 `.obsidian` 或 `.git` 時，[depends_on.py](scripts/depends_on.py) 的 `check` 與 `record` 直接報錯要求 `--root`，給了 `--config` 也不用。
  現在它跳過 vault，到 `--config` 的每一個 skillGroups 根目錄找；兩邊都找不到時，`record` 報錯並說明要給 `--config` 或 `--root`，`check` 把那一項記成 MISSING 後繼續；給了 `--root` 時照舊只在那裡找。
  在 vault 或 git 裡的文件結果不變：本 repo 91 份有記錄的 md 改前改後的 `check` 相同，只有記錄 `depends_on.py` 本身的 15 份 README 報 CHANGED，已重記。
  Forge 要做的：記錄 `depends_on.py` 的檔，`depends_on.py check` 會報 CHANGED，讀過改動後重記；原本要加 `--root` 才能記的情形，現在給 `--config` 就夠。

- **imp-app 的 doc 看正在跑的頁面、用 chinese skill 寫兩個 twin，update 用 test runner 對副本跑 unit test**（Task 159）：[imp-app](skills/imp-app/SKILL.md) 有三處改了做法。
  doc 的改動落在 wireframe pair 時，Step 7 照 Step 2 的掃描啟動 app、用 playwright-cli 看頁面，看完停掉 server；所以 Step 0 在 macOS 與 Linux 上的 doc 也檢查 playwright-cli，缺了就停下。
  doc 改過的 design pair 與 wireframe pair 的繁體中文半邊，都由 chinese skill 翻譯並以 parity check 證明；imp-app 婉拒它提議的 commit，所以 twin 沒 commit 之前，下一次 doc 會整份重翻。
  update 的 Step 3 以 `run_tests.py --app-dir <副本>` 對拋棄式副本跑全部的 unit test，不再只跑改過的檔的；探測的請求與回答存成 `update-{K}-probes.txt`，副本的伺服器輸出存成 `update-{K}-server.log`，`step_3.yaml` 多了 `unitTests` 與 `probeFiles`。
  Forge 要做的：沒有要改的檔；跑 doc 的電腦要裝好 playwright-cli，否則 doc 會在 Step 0 停下。

### 2026-11-25

- **有 remote 的 Forge 以自己的 install-forge、publish-forge、pull-forge 發佈快照**（Task 166）：[setup_forge.py](scripts/setup_forge.py) 加 `--remote` 與 `--remote-branch`，新 Forge 有 remote 時，它加 remote `origin`、設 `branch.<work>.pushRemote no_push`、在 `config.shared.yaml` 寫 `publish:`、寫出 `publish-keywords.local.txt`，並把 [templates/forge/chores/](templates/forge/chores/) 的三份 template 複製成 Forge 自己的 private chore。
  [publish_snapshot.py](scripts/publish_snapshot.py) 的 `publish:` 多兩個值：`singleBranch`（install-forge 只 clone 遠端分支）與 `bundle`（publish-forge、pull-forge 之後備份 repository 的檔）；`check` 印出它們。
  [chore-rules.md](rules/chore-rules.md) 改成只要求一個 workspace 看得到的 chore 不同名，所以每個 Forge 都可以有自己的 `publish-forge`。
  SkillsGestalt 的 clone-gestalt 改名為 install-gestalt。
  新的 Forge 的 `AGENTS.md` 與 `CLAUDE.md` 不進 git，[forge-setup.md](references/forge-setup.md) 第 9 步不再 commit 它們。
  Forge 要做的，只限有 remote 的 Forge：
  - 照 [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 最後的註解，在 `config.shared.yaml` 寫 `publish:` 與 `identity:`；根目錄寫 `publish-keywords.local.txt`，`.gitignore` 加上它。
  - `git config branch.<work>.pushRemote no_push`。
  - 把三份 template 複製成 `chores/install-forge.md`、`publish-forge.md` 與 `pull-forge.md`，換掉 `{FORGE}` 與 `{DATE}`，在 chore 摘要表各加一列；已經有自己同名 chore 的 Forge，留著自己的，只對照 template 補上缺的 step。
  - `AGENTS.md` 與 `CLAUDE.md` 不進 git：它們有這台電腦的路徑，例如 `gestaltRoot` 是絕對路徑時的家目錄，publish-forge 的 home 掃描會擋下。
    照新的 `gitignore-tmp` 在 `.gitignore` 加 `/AGENTS.md` 與 `/CLAUDE.md`，再 `git rm --cached AGENTS.md CLAUDE.md` 並 commit；檔案留在磁碟上，每台由 `gen_config.py` 產生。
  - 遠端已有 work branch 的歷史時，第一次發佈照 publish-forge 的「第一次發佈」加 `--orphan`；force push 之前先給使用者看要換掉的歷史。
  - 自己的檔若記錄了 chore-rules.md 或 forge-setup.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

### 2026-11-24

- **每則回覆的結尾寫「對應 task」，從 SkillsGestalt 的規則搬進共用模板**：[AGENTS-tmp.md](templates/AGENTS-tmp.md) 多了一節「Replies」，緊接在 `{AGENTS-shared-top}` 之後：在 chat 裡的每則回覆與 subagent 的報告結尾，先畫一條水平線，再寫 `> 📌 **對應 task**：` 與每個 task 一行 `> - Task N - <title>（<work>）`；只提到、沒動的寫「只提到，未動」，放在最後；與 task 無關時寫 `> 📌 **對應 task**：無`；這條規則不用在 commit message 與檔案。
  這一節原本只在 SkillsGestalt 的 `AGENTS.shared.md`，現在從那裡拿掉；模板的 Technical words 多了 chat、horizontal rule、reply、report、subagent、task、title、word。
  Forge 要做的：在 Forge 的根目錄跑 `gen_config.py`，重新產生 `AGENTS.md`；之後每則回覆的結尾照這一節寫。

### 2026-11-22

- **用 `setup_forge.py` 建立 Forge，Forge 的根目錄是 Obsidian vault**（Task 164）：新的 [setup_forge.py](scripts/setup_forge.py) 做 [forge-setup.md](references/forge-setup.md) 裡不需要判斷的 step：建目錄與 `git init`、`config.shared.yaml` 與 `config.local.yaml`、`.gitignore` 的行、`.venv` 與套件、`.claude/settings.json`、`gen_config.py`、Task 1 與兩張摘要表、`.obsidian/`、`.vscode/settings.json` 與 `<Forge>.code-workspace`。
  它不覆蓋已有的檔，最後跑每一步的檢查，列出還要人做的第 4 步（`AGENTS.shared.md`）與第 9 步（commit）；`--check` 什麼都不寫，只列出缺什麼。
  它用的檔在新的 [templates/forge/](templates/forge/)：`obsidian/` 有 InvestForge 的設定、GitHub Theme（MIT）與 Unhide（AGPL-3.0），各附授權；Task 1、task-summary 與 chore-summary 三段文字從 forge-setup.md 搬到這裡，forge-setup.md 改成連過去。
  forge-setup.md 與中文版改成先跑 script；多了第 8 步「把根目錄做成 Obsidian vault，並寫 VS Code 的檔」，commit 改成第 9 步，`.gitignore` 的行改成照 `gitignore-tmp`。
  Forge 要做的：在 SkillsGestalt 的根目錄跑 `python skill-groups/common/scripts/setup_forge.py <Forge 的根目錄> --check`，看缺什麼；要補時去掉 `--check` 再跑，它只補缺的檔與 `.gitignore` 的行，不改已有的；`.obsidian/` 依新的做法進 git，只排除 `.obsidian/workspace.json`，已經在 `.gitignore` 排除整個 `.obsidian/` 的 Forge，自己決定要不要改。

### 2026-11-21

- **RSDC Standard 261121：英文的 RSDC 以 STE 寫**（Task 161.2）：[RSDC-Standard.md](references/RSDC-Standard.md) 的 Core Writing Principle 多一條「Write the RSDC in STE」：英文的 RSDC 以 STE 寫，header quote 宣告 STE 規格與 `[[ste-custom]]`，header note 有一行 `Technical words:`；Terminology 與 Artifact Types 的 term 不必列進那一行；TW twin 不是 STE。
  [check_rsdc.py](scripts/check_rsdc.py) 的 `--rsdc` 對 RSDC 執行 asd-ste 的 `check_ste.py --ste`，帶出它的 verdict、`[FAIL]` 行與字的警告數，給 `--work-dir` 時完整輸出寫進 `ste/<RSDC name>.txt`；目前 RSDC 不是 STE 只是 `[WARN]`，之後會改成 `[FAIL]`。
  [check_ste.py](skills/asd-ste/scripts/check_ste.py) 把 RSDC 在 2.1 Terminology 與 2.2 Artifact Types 定義的粗體 term 當作 technical word（Task 161.1）。
  check-rsdc 多了第 8 項 check「STE」，`make_review.py` 與 `review_server.js` 接受 8 項；兩份 RSDC template 記錄標準的版本 261121。
  Forge 要做的：
  - 記錄 RSDC-Standard.md 或兩份 template 的檔，`depends_on.py check` 會報 CHANGED；讀過改動後重記，自己的 RSDC 要改成 STE 才算符合新規則。
  - 自己的 RSDC 跑 check-rsdc 或 `check_rsdc.py --rsdc` 時，會多一個 STE 的 `[WARN]`；把 RSDC 改成 STE，之後這一項改成 `[FAIL]` 時才不會擋下。
  - 以 check-rsdc 的舊 run 重建 review page 時，`entries.json` 要有 8 項 check。

### 2026-11-20

- **imp-app 的 update 在落點會改變 C4 model 結構時，先在 Working Dir 擬一份 dsl 草稿**（Task 136）：[imp-app](skills/imp-app/SKILL.md) 的 Step 3 決定落點之後，若需求會新增、拿掉或拆開一個 component，或把 relationship 搬到另一個 component，就把 `docs/c4/workspace.dsl` 複製成 Working Dir 的 `dsl-draft-{K}/workspace.dsl`，只改這一輪會改的部分，再改程式碼。
  草稿只是文字，不畫 view、不啟動任何東西，在 Windows 上也寫；它不取代 `docs/c4/workspace.dsl`，也不進 `--c4` 比對，C4 model 仍由 doc 從程式碼重畫；`step_3.yaml` 的每一筆 update 多了 `dslDraft`，MD report 的 Update 摘要寫出草稿與它改了什麼，update 不停下來等使用者。
  [README.md](skills/imp-app/README.md) 的 Dataflow 加上 `C4 --> S3` 與 `S3 --> DRAFT`，Files Each Step Uses 的 Step 3 多兩行。
  check-skill run 261120.21 之後又改了：草稿的 `{K}` 自己編號，比已有的最大 `dsl-draft-{K}` 多 1，不再借用拋棄式副本的；`step_0.yaml` 多存解析出來的 `{python}`，接續的 `run step N` 執行 script 時讀得到它。
  Forge 要做的：沒有要改的檔；Forge 的 app 在結構改變的 update 之後，Working Dir 會多一個 `dsl-draft-{K}/`。

- **表 2 保留完成或取消的 task 兩天**（Task 155）：[task-rules.md](rules/task-rules.md) 規定，task 完成或取消時，從表 1 拿掉它的列，在表 2 把它的列移到它的子表最後；它的日誌最後一天與下一天過了之後，改摘要表時拿掉這一列。
  那個主題的子表不在時重新建；尚未完成的 task 的 sub task 仍然放在那個 task 的正下方。
  [check_tasks.py](scripts/check_tasks.py) 的第 18 項接受子表最後的 ✅ 與 ⊘ 列，順序照表 3；超過兩天的列只給 WARN，不給 FAIL。
  Forge 要做的：沒有要改的檔，現在的摘要表照樣 PASS；之後完成或取消一個 task 時，照新的規則把它的列留在表 2 兩天；自己的檔若記錄了 task-rules.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

### 2026-11-19

- **task 檔的清單改用 ⬜、🔄、✅ 與 ⊘，不用 `[ ]` 與 `[x]`**（Task 154）：Obsidian 把清單開頭的 `[ ]`、`[x]` 畫成方框，完成的項目還畫上刪除線。
  [task-rules.md](rules/task-rules.md) 與中文版規定「4. 要做的」每項寫成 `- ⬜ Step N - <work>`，做到一半 🔄、完成 ✅、取消 ⊘ 並寫原因；「3. 規劃」的「要收集的資料」與「要問使用者的問題」也用這四個圖示。
  [Task-tmp.md](templates/Task-tmp.md) 的三處清單改成 `- ⬜`；[check_tasks.py](scripts/check_tasks.py) 新增第 22 項檢查，task 檔有清單項目以 `[ ]` 或 `[x]` 開頭就 FAIL，fenced block、inline code 與行中的不算。
  新的 [replace_task_boxes.py](scripts/replace_task_boxes.py) 把清單開頭的 `[x]` 換成 ✅、`[ ]` 換成 ⬜，其餘不動，最後列出完成或取消的 task 裡剩下的 ⬜。
  Forge 要做的：跑 `replace_task_boxes.py --tasks-dir <自己的 tasks>`，換掉自己 task 檔的方框，否則 `check_tasks.py` 會 FAIL；它列出的 ⬜，不會再做的改成 ⊘ 並寫原因；不是清單方框、只是寫法相同的項目（例如 asd-ste 的 review status `[ ]` 待審），先改成 inline code 再跑；自己的檔若記錄了 task-rules.md 或 Task-tmp.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

- **`check_tasks.py` 與 `check_chores.py` 一定要給 `--vault`**（Task 147）：兩支 script 不再自己找 vault（往上找 `.obsidian`，找不到就取摘要檔與資料夾的共同上層）；共同上層可能是 `/`，就會掃整個硬碟。
  沒給 `--vault` 時以 exit 2 結束，給的不是資料夾時也一樣。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的兩條指令加上 `--vault {vaultDir!q}`；[gen_agents_md.py](scripts/gen_agents_md.py) 從 `config.yaml` 的 `vaultDir` 填入，沒設時是 `.`；[config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 多一行註解的 `vaultDir`。
  [task-rules.md](rules/task-rules.md) 與 [chore-rules.md](rules/chore-rules.md) 的指令加上 `--vault .`，並說明為什麼要給；中文版跟著改。
  Forge 要做的：跑 `gen_config.py` 重新產生 `AGENTS.md`；task 或 chore 放在根目錄不是 workspace 根目錄的 vault 時，在 `config.shared.yaml` 設 `vaultDir`；自己寫的、執行這兩支 script 的指令都加上 `--vault`，否則會以 exit 2 結束。

- **imp-home 的 update 在程式結構改變時重新畫出 target model，並以 `--c4` 比對**（Task 136）：[imp-home](skills/imp-home/SKILL.md) 的 Step 3 改完程式之後，凡是新增或拿掉一個檔、一個 store 或一個它連到的 system，就對 target 執行 c4 skill、重新嵌圖，再以 `check_rsdc.py --c4 --work-dir` 比對 `docs/Home-RSDC.md` 與 `docs/c4/workspace.dsl`，直到沒有 `[FAIL]`；只改文字、按鈕或值時不跑，並在報告裡說明。
  CONFIGURATION 多了 **RSDC Checker**，Working Dir 多了 `c4-check\`，`step_3.yaml` 多了 `c4` 與 `rsdcCheck`；這樣的 update 也會留下 c4 skill 的 Structurizr local 在跑。
  [README.md](skills/imp-home/README.md) 的 Dataflow 加上 `S3 <--> TMODEL`，header quote 記錄 `check_rsdc.py`。
  check-skill run 261119.23 之後又改了：在 Windows 上，`gen` 與 `update` 都不跑 c4 skill 與 checker，target model 保持原樣並在報告裡說它落後於程式碼；skill config 的 `appDir` 改用 `/`，`setup_target.py` 接路徑前也把 `\` 換成 `/`，在 macOS 與 Linux 上 mount 才找得到 app；`test_hub.js` 的相對 hub 目錄改從 workspace 根目錄讀；`run step N` 照 template 接續上一次執行。
  check-skill run 261119.24 之後再改：`setup_target.py` 多了可重複的 `--mount <registry name>`，setup 把 prompt 的 `mounts:` 也寫進 app config；lifecycle record 多了 `modelLags`，Windows 上或 c4 skill 停下時（例如沒有 `structurizr`）設為 `true`，之後的 update 就重畫 model；checker 以 `[WARN]` 略過比對時不算通過；Step 0 先確認 setup tool、`test_hub.js` 與 seed 檔都在。
  check-skill run 261119.25 之後再改：沒有 lifecycle record 的目錄，update、test 與 run 都被閘門拒絕，要先跑 setup，而 setup 會重寫那個目錄的 app config、`start.cmd` 與 `README.txt`；`gen` 沒有把 `modelLags` 設為 `true` 時，把它寫成 `false`。
  2026-11-20 再改：`modelLags` 是 `true` 時，只改文字、按鈕或值的 update 也會重畫 target model，不再保持原樣。
  Forge 要做的：沒有要改的檔；Forge 的 hub 在結構改變的 update 之後，`docs/c4/` 會被重新畫出；Forge 自己的 imp-home `config.yaml` 若有以 `\` 分隔的 `appDir`，在 macOS 與 Linux 上重跑一次 setup 或 update 才會寫出正確的 mount 路徑。

- **write-note 與 write-note-new-files 不再處理 tag**（Task 149）：[write-note](skills/write-note/SKILL.md) 與 [write-note-new-files](skills/write-note-new-files/SKILL.md) 不再讀 `database/tags.yaml`，也不再寫 `Tags:` 行與 `- **Tags**:` 欄位；prompt 有 `tags:` 行時，Step 0 告訴使用者不支援 tag，其餘照常寫。
  每日筆記已有的 `Tags:` 行與 Tags 欄位留著，兩個 skill 不讀也不改；兩份 README 與 glossary 拿掉 **Tag database**；[run-data-rules.md](rules/run-data-rules.md) 與中文版 `database\` 的例子改成 `database\skill-runs\`。
  Forge 要做的：`database/tags.yaml` 不再有 skill 讀，可自行封存或刪掉；prompt 不要再給 `tags:` 行；記錄了 run-data-rules.md 的 README，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

- **check-skill 的 review page 多了「白話解釋」按鈕**（Task 151）：entries.json 的每一筆 entry 多了 `plain` 欄位，是 Step 4 寫的白話解釋，固定四段，可以用標題、表格、清單、code block；[make_review.py](skills/check-skill/scripts/make_review.py) 把它收在卡片的按鈕底下，按一下展開。
  `plain` 不算進 entry key 的 hash，補上解釋不會讓已設的選擇不見；沒有 `plain` 的舊 entries.json 照樣建得出頁面，只是沒有按鈕。
  Forge 要做的：沒有要改的檔；下一次 `/check-skill` 的 Step 4 會多寫每一筆的白話解釋。

- **task 檔的日誌，每一天結束後只留「當天摘要」與「當天成果」**：[task-rules.md](rules/task-rules.md) 規定照 Task-tmp.md 寫的 task 檔，一天結束之後重寫那一天的 section，只留 `#### 當天摘要` 與 `#### 當天成果` 兩個 topic，再拿掉那一天原本的 topic。
  「當天摘要」每個 topic 一項、項目寫 topic 的名稱，每項一到五個子項；「當天成果」先寫 `- 狀態：<status>`，照抄那一天最後一個改到 task 檔的 commit 的 Status 項，再寫成果、決定、commit 與留下的問題，那一天的表格也放在這裡，編號不變；只在本地的 commit 寫一次就好。
  寫新的一天之前，替前面還有其他 topic 的日期 section 這樣做；當天的不做；狀態改成完成或取消時，最後一天也做。
  [Task-tmp.md](templates/Task-tmp.md) 的日誌加了一行說明這件事的註解；[check_tasks.py](scripts/check_tasks.py) 新增第 21 項檢查，舊格式的檔不檢查。
  Forge 要做的：自己照 Task-tmp.md 寫的 task 檔，替每個已過去的日期 section 這樣重寫，完成或取消的 task 最後一天也是，否則 `check_tasks.py` 會 FAIL；其他章節引用日誌 topic 的地方，改成引用日誌的表格或那一天；自己的檔若記錄了 task-rules.md 或 Task-tmp.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

- **10 個 skill 照 check-skill 的 entry 修正**（Task 24）：write-topic、ask-note、check-wiki-doc、reformat-md、write-note、check-md-deps、chinese、gen-rsdc-app、gen-rsdc-skill 與 imp-home 的 SKILL.md（有中文版的一起）改好使用者決定的 29 個 entry：指令範例改用 `/`、沒有 Working Dir 的 Obey 行不再提它、連結改用 `{skillGroups.common}`、check-wiki-doc 與 write-topic 的 Step 0 補上設定、reformat-md 改用 `{python}`、description 補上漏掉的動作、gen-rsdc-app 與 gen-rsdc-skill 不再重述 c4 與 chinese skill 做什麼。
  step 的做法沒有改。
  Forge 要做的：README 記錄了 chinese、check-wiki-doc 或 gen-rsdc-app 的 SKILL.md 的，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記；以 check-skill 檢查這 10 個 skill 時，這些 entry 不再出現。

- **add-tags、add-tags-note、del-tags、write-note-tags 與 set-tag-status 搬到 `skill-groups/archived`**（Task 148）：這 5 個 skill 不再是 `common` 的 skill，不能執行；`skill-groups/archived/` 不發佈。
  [write-note](skills/write-note/README.md) 與 [write-note-new-files](skills/write-note-new-files/README.md) 的 README.md 不再把 add-tags-note、write-note-tags 列成一起改的 skill；兩個 skill 照舊讀 `database/tags.yaml`。
  Forge 要做的：執行 `gen_config.py` 更新 `AGENTS.md` 的 skill 表；仍要用其中一個 skill 的 Forge，把它的目錄從 `skill-groups/archived/skills/` 搬回自己的 skill group，再以 check-skill 檢查。

- **imp-app 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/imp-app/README.md) 照 README-tmp.md 寫，有一張照 step 新畫的 Dataflow，收下 SKILL.md 原本的 8 個 Purpose、scripted-versus-not 的粗體句、四句「No script for this step」與 Step 7 的粗體句。
  [SKILL.md](skills/imp-app/SKILL.md) 的 Workflow 開頭說 command 怎麼決定 step 的兩段留著；step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 imp-app 時，check 1 不再報缺 README.md，check 6 也有 Dataflow 可判。

- **imp-home 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/imp-home/README.md) 照 README-tmp.md 寫，有一張照 step 新畫的 Dataflow，收下 SKILL.md 原本的 5 個 Purpose 與 scripted-versus-not 的粗體句。
  [SKILL.md](skills/imp-home/SKILL.md) 也拿掉 Step 2 與 Step 3 的「No script for this step」、MUST FOLLOW 重寫的規則與 term no forward-reference；Workflow 開頭說 command 怎麼決定 step 的兩段留著；Prompt 7 示範 `run step 4`。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 imp-home 時，check 1 不再報缺 README.md。

- **gen-rsdc-skill 把目標 skill 的 Dataflow 寫進它的 README.md，`check_rsdc.py --skill` 跟著讀 README**（Task 24）：[SKILL.md](skills/gen-rsdc-skill/SKILL.md) 的 Step 10 改寫目標 skill 的 README.md 的 `## Dataflow`；目標 skill 沒有 README.md 時，照 README-tmp.md 寫一份，把 SKILL.md 裡該放在 README 的內容搬過去。
  [check_rsdc.py](scripts/check_rsdc.py) 的 `--skill` 讀 SKILL.md 旁 README.md 的 `## Dataflow`；SKILL.md 還有 `# Dataflow` 是 `[FAIL]`，沒有 README 的 Dataflow 是 `[WARN]`。
  Forge 要做的：以前由 gen-rsdc-skill 改過、SKILL.md 裡還有 `# Dataflow` 的 skill，`check_rsdc.py --skill` 會 FAIL；把 `# Dataflow` 搬到那個 skill 的 README.md 的 `## Dataflow`（沒有 README.md 就照 README-tmp.md 寫一份），或對它重跑 `/gen-rsdc-skill`；README 記錄了 `check_rsdc.py` 的，讀過改動後以 `depends_on.py record` 重記。

- **task-summary.md 分成四節，表 2 分成子表**：[task-rules.md](rules/task-rules.md) 規定摘要表的檔案依序有 `## 1. 正在進行的`（表 1）、`## 2. 尚未完成的`（表 2 的子表）、`## 3. 所有 Task`（表 3）與 `## 4. 圖例`（圖例與空號那一行），圖例緊接在 `4. 圖例` 的標題下面。
  表 2 把 task 分組，每組一張子表，前面是粗體行 `**表 2.N：<title>**`，從 2.1 編號，每張至少一列，sub task 放在它的 task 的子表裡；表 2 沒有自己的粗體行；每次在表 2 加一列，都重新檢視所有的子表。
  [check_tasks.py](scripts/check_tasks.py) 的第 18 項以 `**表 2.N：<title>**` 行找子表，第 20 項要求這四節；沒有 `##` 節的摘要表、在 `**表 2：尚未完成的 task**` 下面的單一表 2 都會 FAIL。
  [forge-setup.md](references/forge-setup.md) 第 6 步的範例跟著改。
  Forge 要做的：照這四節改自己的 `dashboard/task-summary.md`：表 1 前加 `## 1. 正在進行的`；拿掉 `**表 2：尚未完成的 task**`，把表 2 拆成子表，每張前面寫 `**表 2.N：<title>**`，放在 `## 2. 尚未完成的` 下面；表 3 前加 `## 3. 所有 Task`、圖例前加 `## 4. 圖例`；否則 `check_tasks.py` 會 FAIL；自己的檔若記錄了 task-rules.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

- **gen-rsdc-skill 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/gen-rsdc-skill/README.md) 照 README-tmp.md 寫，收下 SKILL.md 原本的 Dataflow、Steps at a Glance、13 個 Purpose 與 scripted-versus-not 的粗體句；圖補上 Step 1 讀 RSDC、Step 2 讀 data-types.md、Step 9 寫 `c4-export/`，Step 6 改成讀寫 view files。
  [SKILL.md](skills/gen-rsdc-skill/SKILL.md) 也拿掉 MUST FOLLOW 重寫的兩條規則與 term no forward-reference；它的 `> [[SkillCompiler-RSDC]]` 搬到 README.md 的 header quote，因為它引用的 §2.4 *Dataflow* 隨圖的說明搬到了那裡；Working Dir 那一行列出 `c4-export\`。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 gen-rsdc-skill 時，check 1 不再報缺 README.md。

- **gen-rsdc-app 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/gen-rsdc-app/README.md) 照 README-tmp.md 寫，收下 SKILL.md 原本的 Dataflow、Steps at a Glance、5 個 Purpose 與 scripted-versus-not 的粗體句；圖補上 Step 0 讀 data-types.md、Step 3 寫 `c4-export/`，Step 2 改成讀寫 view files。
  [SKILL.md](skills/gen-rsdc-app/SKILL.md) 也拿掉 Step 3 的「No script derives the design」、MUST FOLLOW 重寫的兩條規則與 term no forward-reference；Working Dir 那一行列出 step file 與 `c4-export\`。
  step 的做法沒有改。
  gen-imp-app 的 README.md 已重新記錄 gen-rsdc-app/SKILL.md。
  Forge 要做的：自己的 skill 的 README 若記錄了 gen-rsdc-app/SKILL.md，`depends_on.py check` 會報出 CHANGED；讀過改動後以 `depends_on.py record` 重記；以 check-skill 檢查 gen-rsdc-app 時，check 1 不再報缺 README.md。

- **chinese 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/chinese/README.md) 照 README-tmp.md 寫，收下 SKILL.md 原本的 Dataflow、Steps at a Glance、5 個 Purpose 與 scripted-versus-not 的粗體句；圖改成 Step 2 不讀 template，template 的 twin 經由 Step 1 的清冊進入 TW twin。
  [SKILL.md](skills/chinese/SKILL.md) 也拿掉 Step 2 的「No script for this step」、MUST FOLLOW 重寫的兩條規則與 term no forward-reference；`run step N` 的定義與 SKILL-tmp.md 相同；description 縮到 1021 字元，原本的 1026 字元超過 skill loader 的上限。
  step 的做法沒有改。
  記錄 chinese/SKILL.md 的 7 個 skill（asd-ste、c4、check-md-deps、check-rsdc、check-skill、compile-skill、gen-skill）的 README pair 已重新記錄它。
  Forge 要做的：自己的 skill 的 README 若記錄了 chinese/SKILL.md，`depends_on.py check` 會報出 CHANGED；讀過改動後以 `depends_on.py record` 重記；以 check-skill 檢查 chinese 時，check 1 不再報缺 README.md。

- **check-md-deps 有了 README.md 與 README-tw.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/check-md-deps/README.md) 照 README-tmp.md 寫，收下 SKILL.md 原本的 Dataflow、Steps at a Glance、4 個 Purpose 與 scripted-versus-not 的粗體句；header quote 記錄 chinese/SKILL.md、check-wiki-doc/SKILL.md、`depends_on.py` 與 `diff_md.py`，SKILL.md 標題下原本記錄 check-wiki-doc 的那一行拿掉。
  [SKILL.md](skills/check-md-deps/SKILL.md) 也拿掉 MUST FOLLOW 重寫的兩條規則與 term no forward-reference；**report format** 改指 check-wiki-doc 的 Step 4 - Report the Results，以前指的「4. 回報」已經改名；`# CONFIGURATION` 拿掉 documents depended on，Target files 只留值。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 check-md-deps 時，check 1 不再報缺 README.md。

- **check-skill 的判準 1.13 也讀 skill 其他 Markdown 檔的 header quote**（Task 145）：[scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `readme_shape` 多一個 fact `other_header_quotes`：README.md 之外，skill 目錄裡每個有 header quote 的 Markdown 檔——reference、template、twin 與 SKILL.md——各依賴的狀態，與 `depends_on.py check` 給的相同。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的判準 1.13 以判 README.md 的同樣嚴重度判它們；只有 README.md 必須有 header quote。
  common 現在有 5 個檔會報出：check-skill 的 `checking-criteria.md` 與 twin（README-tmp）、check-md-deps 的 SKILL.md 與 twin（check-wiki-doc），以及 asd-ste 的 README-tw.md（chinese 的 SKILL.md）。
  Forge 要做的：自己的 skill 的 reference 若記錄了改過的檔，下一次 `/check-skill` 會報出 recommendation；讀過改動後以 `depends_on.py record` 重記。

- **check-skill 的判準 1.11 也報 SKILL.md 裡回答 scripted-versus-not 的粗體句**（Task 145）：[scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `readme_content_in_skill_md` 多一種 `scripted rule`：glossary 與 CONFIGURATION 之外、含有 script 這個字的粗體片段，例如 **No script for this step**，條件句 **If the script exits …** 不算。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的判準 1.11 把它判為 issue：skill-writing.md 只在 README 的 Files Each Step Uses 給一次這個回答；判準 4.7 的例子改成 **Run this step on every run**。
  common 裡有 10 個 skill 的 SKILL.md 有這種句子，共 22 處。
  Forge 要做的：自己的 skill 的 step 若以粗體句說它跑不跑 script，下一次 `/check-skill` 會報出 issue；修法是確認 README 的 Files Each Step Uses 已經回答，再從 SKILL.md 刪掉那一句。

- **check-skill 的判準 1.15 也比對 Working Dir 那一行說的內容**（Task 145）：[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的判準 1.15 拿 `# CONFIGURATION` 的 Working Dir 行說目錄裡有什麼，對照 step 與它執行的 script 實際寫進去的檔；寫出卻沒人寫的檔、說錯的內容與漏列的檔都是 recommendation，例如 c4 說 `check.json` 有 structurizr 命令的輸出，輸出其實在 4 個 `.txt`。
  check 1 因此也讀整份 `SKILL.md` 與每個 step 執行的 script；`scan_skill.py` 的 `working_dir.configuration_lines` 每一項多一個 `continuation`，列出縮排在 Working Dir 那一行底下、說目錄內容的行。
  Forge 要做的：沒有要改的檔；自己的 skill 的 Working Dir 行若和 script 寫的檔不合，下一次 `/check-skill` 會報出 recommendation。

- **check-skill 新增判準 1.19：script 裡的 step 編號**（Task 145）：[scan_skill.py](skills/check-skill/scripts/scan_skill.py) 的 `template_shape` 多一個 fact `script_step_references`，列出文字中寫出 `Step N` 的每一支 script，以及在段落中寫出它的 step。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的判準 1.19 拿這個編號對照執行它的 step，不合是 recommendation，例如 c4 的 `open_viewer.py` 寫 Step 5，執行它的是 Step 6。
  Forge 要做的：沒有要改的檔；自己的 skill 若重新編號過 step，script 的 docstring 或註解留下舊編號，下一次 `/check-skill` 會報出 recommendation。

- **check-skill 的準則 1.4 要 MUST FOLLOW 有 Obey 行，準則 4.4 也判 MUST FOLLOW 重述 reference**（Task 145）：[checking-criteria.md](skills/check-skill/references/checking-criteria.md) 的判準 1.4 多問一項：規則適用於整次執行的每一份 reference——兩個以上的 step 遵循它，或它有一條規則在每個 step 都適用——在 `# MUST FOLLOW` 有沒有 SKILL-tmp.md 形式的 Obey 行，沒有是 recommendation。
  判準 4.4 也把 `# MUST FOLLOW` 中重述 reference 規則的一項判為副本，是 issue，修法是換成 Obey 行；check-skill 的 Step 3 把 `# MUST FOLLOW` 要 agent 遵循的 reference 也交給 check 4 讀。
  判準 4.4 寫明 step 遵循的 reference 有三種：step 寫出名稱的、Obey 行寫出名稱的，以及 step 交出工作的另一個 skill；step 重述那個 skill 做的事也是副本，Step 3 也把那個 skill 的 `SKILL.md` 交給 check 4。
  Forge 要做的：沒有要改的檔；自己的 skill 若在 MUST FOLLOW 抄了 reference 的規則，或整個 run 遵循的 reference 沒有 Obey 行，下一次 `/check-skill` 會報出，照報告改；記錄 checking-criteria.md 的檔會變成 CHANGED，讀過這一筆後重記。

- **`check_rsdc.py` 把 C4 model 的 export 寫進 Working Dir，不再用系統的 temp 目錄**（Task 146）：[check_rsdc.py](scripts/check_rsdc.py) 多了 `--work-dir`，檢查英文 RSDC 時，`structurizr export` 的 mermaid 與 json 寫進 `<work-dir>/c4-export/<RSDC 檔名>/mermaid/` 與 `json/`，跑完留著；同一份 RSDC 再跑時蓋掉舊的。
  沒有 `--work-dir` 時，export 寫進 workspace 根目錄的 `temp/check_rsdc-<pid>/`，檢查結束時刪掉；以前用 Python 的 `tempfile`，違反 run-data-rules.md。
  檢查的結果沒有變：Home-RSDC、ReviewPage-RSDC 與 SkillCompiler-RSDC 的輸出和改前逐字相同。
  check-rsdc 的 Step 2、gen-rsdc-app 的 Step 3、gen-rsdc-skill 的 Step 9 與 imp-app 的 Step 7 檢查英文 RSDC 時傳入自己的 Working Dir，export 留在各自 Working Dir 的 `c4-export/`。
  Forge 要做的：沒有要改的檔；自己的 skill 若以 `check_rsdc.py --rsdc` 檢查有 C4 model 的 RSDC，可以加 `--work-dir` 那次 run 的 Working Dir，讓 export 留下；記錄 `check_rsdc.py` 的檔會變成 CHANGED，讀過這個改動後重記。

- **imp-app 照 check-skill run 261118.16 修正，test 改用 external 的 playwright-cli**（Task 136.1）：[imp-app](skills/imp-app/SKILL.md) 套用了使用者選的 20 項。
  `reverse` 與 `doc` 只在 macOS 與 Linux 上跑，因為 c4 skill 只在那裡跑；在 Windows 上，Step 0 的閘門擋下它們。
  test 的 playwright-cli 改成 `skill-groups/external/skills/playwright-cli/` 的 skill，取自 npm 套件 `@playwright/cli` 0.1.7；test 的 Step 0 檢查這個 skill 在、`playwright-cli --version` 有回應，缺一樣就停下。
  update 每一輪的副本改成 Working Dir 裡的 `{app}-copy-{K}\`，不再取代前一輪的副本；reverse 寫進 MD report 的區段改名為 **Reverse**；[Wireframe-tmp.md](skills/imp-app/assets/Wireframe-tmp.md) 把掃描到的缺陷寫進 design document 的 Defects，不再寫進 Specification。
  check-skill run 261119.1 之後再改：reverse 也用 playwright-cli 掃頁面，Step 0 對 test 與 reverse 檢查它，也接受 `npx --no-install` 的本地版本；`skillGroups.external` 是空的時，只有 test 與 reverse 停下。
  check-skill run 261119.15 之後再改：Step 0 的閘門改成 phase 不是 vibe 就拒絕 vibe，所以接管時就已經有 app documents 的 app dir 不能再跑 vibe，要用 update。
  Forge 要做的：發佈到 GitHub 的快照不含 `skill-groups/external/`，要用 imp-app 的 test 與 reverse，先用 `npm install -g @playwright/cli@latest` 裝程式，再把套件的 `skills/playwright-cli/` 複製到自己的 `skill-groups/external/skills/`，並跑 `gen_config.py`；在 Windows 上不能跑 reverse 與 doc。

- **DFD 多了雙邊框，README-tmp 的 Dataflow 照 DFD.md 修正**（Task 143）：[DFD.md](references/DFD.md) 的 Shapes 多了第六種形狀：執行 RSDC 系統程式的 process 畫成雙邊框 `[["…"]]`，程式內部的讀寫由那個系統的 RSDC 的讀寫表交代。
  [checking-criteria.md](skills/check-skill/references/checking-criteria.md) 判準 6.2 改成照 DFD.md 檢查雙邊框；gen-rsdc-skill 的 SKILL.md 改成引用 DFD.md。
  [README-tmp.md](templates/README-tmp.md) 的圖例加上雙邊框，並說明 Step 0 從 prompt 取得的輸入、進到 Step 1 的輸入與 Step 1 的輸出為什麼是藍色；說明文字的缺陷改稱「有不只一個 writer 的 record」，照它寫成的 15 份 skill README 也跟著改。
  Forge 要做的：記錄 DFD.md 或 README-tmp.md 的檔會變成 CHANGED，讀過這一筆後重記；照 README-tmp 寫的 README 若有「a record that a subsequent step writes again」，改成「a record with more than one writer」。

- **task 檔改從 Task-tmp.md 做出來**（Task 143）：新的 [Task-tmp.md](templates/Task-tmp.md) 是 task 檔的 template；[task-rules.md](rules/task-rules.md) 的「The Task File」不再列格式，改成引用它。
  新格式有七章：「1. 背景」、「2. 結論」、「3. 規劃」、「4. 要做的」、「5. 驗證」、「6. 知識」、「7. 日誌」。
  「過程」併入日誌；檔頭依序是 Status、Goal、Raised、Depends on 與 Related 五項，每項一行粗體標籤，底下是 `- ` 清單：Status 只有一項「狀態——進度」，Goal 每個結果一項，一個結果有幾個部分時，每個部分寫成它底下的子項（template 的 `{GOAL_PART}`，只用一層，沒有部分就刪掉那一行），Depends on 每個 task 一項，沒有就寫 `- —`；Related 是 `| Task | Reason |` 表格，Task 寫成 `[[Task N]] - <title>`，標題照摘要表的表 3，沒有就寫 `- —`。
  「3. 規劃」先收集資料，再問使用者直到清楚要做的事；「4. 要做的」每項寫成 `- [ ] Step N - …`，每個 step 動手前必須夠具體，不夠就回到規劃；日誌照時間順序，最早的一天在前，每天底下每個 topic 一個 `####`，日期只寫在每天的標題，而且只記和 Goal 相關的工作。
  [check_tasks.py](scripts/check_tasks.py) 新舊兩種格式都接受，新格式的日誌要最早的一天在前；[forge-setup.md](references/forge-setup.md) 的 Task 1 範例也改成新格式。
  Forge 要做的：新的 task 從 Task-tmp.md 做出來；舊的 task 檔不用轉，照舊格式也仍是 PASS。
  記錄 task-rules.md 的檔會變成 CHANGED，讀過這一筆後重記。

### 2026-11-18

- **check-rsdc 拿 RSDC 的圖與讀寫表比對 C4 model**（Task 132.10）：[check_rsdc.py](scripts/check_rsdc.py) 的 `--c4` 多了兩項檢查：RSDC 嵌入的每張圖，要和 `structurizr export -f mermaid` 現在輸出的 view 相同；2.4 讀寫表的每個讀與寫，要是 `workspace.dsl` 裡 component 與該 store 或外部 system 之間的 relationship，反過來也一樣。
  找不到 structurizr 時給 WARN；表中找不到對應 element 的資料也給 WARN。
  [RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 的 3.3 多一行：只做一個 stage 一部分的程式寫成 `the first part of {STAGE}`，不必符合那個 stage 的讀寫；gen-rsdc-app 與 gen-rsdc-skill 的 context names 也包含 view `Containers` 裡的 store。
  SkillCompiler 的 model 補了兩條 relationship，讀寫表的 Workspace configuration 加上 Compile 與 Verify；[check-rsdc](skills/check-rsdc/SKILL.md) 的 Step 2 寫明這些比對。
  Forge 要做的：以 `--c4` 檢查的 RSDC，若嵌入的圖與 export 不同，或讀寫表與 relationship 不一致，會從 PASS 變成 FAIL：重新 export 並嵌入，再補齊 relationship 或表格；記錄 check_rsdc.py 或 RSDC-Skill-System-tmp.md 的檔會變成 CHANGED，讀過這一筆後重記。

- **imp-home 的 gen 把 seed 的 C4 model 複製到 target**（Task 132.5）：[imp-home](skills/imp-home/SKILL.md) 多了 **seed model**（`references\c4\workspace.dsl` 與 `views\`）與 **target model**（`{target}\docs\c4\`）兩個 term；gen 在複製四份 seed 文件之後，把 `workspace.dsl` 與 `views\` 複製到 target 的 `docs\c4\`，不複製 `workspace.json` 與 `.structurizr\`；gen 在程式結構上偏離 seed 時，對 target 跑 `/c4 {target}` 並重新嵌圖。
  Home-RSDC 的 Directory Structure 加上 `docs/c4/`；根目錄的 `.gitignore` 加上 `.structurizr/`。
  Forge 要做的：之後 gen 出的 hub 會多一個 `docs/c4/`；已經 gen 好的 hub 沒有它，要的話從 seed 複製，或對 hub 跑 `/c4`。

- **imp-app 的 update 只改程式，新的 doc 指令把改的程式寫進文件**（Task 136.1）：[imp-app](skills/imp-app/SKILL.md) 的一項改動變成一個 cycle：update 只改程式，使用者用 start 試用，不符合就再 update，說符合之後跑新的 `doc`，把上一次 doc 之後改的程式寫進兩對文件，先寫理由、代價與否決的做法，再重跑 unit test、重畫 C4 model 並以 `check_rsdc.py --c4` 比對，最後記下 code hashes。
  新的 [code_hashes.py](skills/imp-app/scripts/code_hashes.py) 把每個 code file 的 SHA-256 與 git commit 記進 `.imp-app.json`，並比對出改了哪些檔；每個 command 的 Step 0 都比對，文件落後時 start 提醒、deploy 警告；有 update 或 doc 之後拒絕 reverse；`resolve_session.py` 接受 `--command doc`；doc 也接受只改文件的需求。
  2026-11-19 修正：doc 的範例原本在一道 `check_rsdc.py` 同時傳 `--tw` 與 `--c4`，而有 `--tw` 時它只檢查這一對、不出聲地略過 C4 比對；Step 7 改成兩道，`--c4` 只配英文 RSDC，`--tw` 另配 `--keep`。
  Forge 要做的：沒有要改的檔；用 imp-app 改 app 的流程變了：update 不再寫文件，試用到符合之後要跑 `doc`，文件才會跟上；已在 update 階段的 app，第一次新的 update 會先在 `.imp-app.json` 記下 code hashes；照舊範例跑過的 doc 沒有做 C4 比對，下一次 doc 可能出現之前沒看到的 `[FAIL]`。

- **Home-RSDC、ReviewPage-RSDC 與 SkillCompiler-RSDC 改成新格式**（Task 132.5）：三份都有了 c4 畫的 C4 model，放在 RSDC 旁的 `c4/`（imp-home、asd-ste 與 compile-skill 的 `references/c4/`），並嵌入它的 view；2.3 是 System Context，Dataflow 改成讀寫表，第 2 章從 Dataflow 起往後移一號，第 3 章是 Containers、Components、Core Component Responsibilities 與 Execution Flow，之後的節也往後移；header quote 的 `[[DFD]]` 換成 `[[data-types]]`。
  Home 的 Stylesheet、ReviewPage 的 Page Script 不再是 component；SkillCompiler 的 Compiler 改成系統外的 role，Compiled Script 改成外部 system，它的三個部分寫進 2.2，Compile 與 Verify 內的順序寫進 Order Imposed by the Data。
  引用它們的節號都跟著改：imp-home 的 SKILL pair 與 `server.js`、`test_hub.js` 的註解，compile-skill 的 README pair 與兩支 script 的 docstring，gen-rsdc-skill 的 SKILL pair；asd-ste 的 README 的 check 命令加上 `--c4`；`check_rsdc.py --c4` 對三份都是 0 failure。
  Forge 要做的：自己的 skill 或文件引用這三份 RSDC 的節號時，照新的編號改，以 `cited` 記錄的檔會變成 CHANGED，讀過後重記；自己記錄 RSDC-Standard.md、data-types.md 或這兩個 template 的，不受影響。

- **摘要表分成三張表：表 1 正在進行的 task、表 2 尚未完成的 task、表 3 所有 task；`check_tasks.py` 少了表 1 或表 2 就 FAIL**（Task 142）：原來那張完整的表改稱表 3，上面依序是表 1（🔄）與表 2（⬜ 與 🔄），各自前面的粗體表名行是 `**表 1：正在進行的 task**` 與 `**表 2：尚未完成的 task**`，`check_tasks.py` 靠這兩行找到它們，表 3 的表名行是 `**表 3：所有 task**`。
  表 1 與表 2 的欄是 `| Task | Title | Status | Depends on |`，列出表 3 中那些圖示的列，順序與 Title、Status、Depends on 都和表 3 相同，所以進行中的 task 在兩張表都有一列；sub task 上面放它的 task 那一列，不論那個 task 是什麼狀態；樹線在每張表內重算；沒有 task 的表保留表名行與表頭。
  `check_tasks.py` 的第 18 項比對表 1、表 2 與表 3；[task-rules.md](rules/task-rules.md) 與中文版的 The Summary Table 一節說明三張表；clean-checkpoints 讀摘要表的方式不變。
  Forge 要做的：在自己的摘要表、原來那張表的上面加上表 1 與表 2，原來的表名改成表 3，可以照 SkillsGestalt 的 [task-summary.md](../../dashboard/task-summary.md) 寫，開頭的說明也提到三張表；之後每次改表 3 的一列，也改表 1 與表 2 的同一列，直到 `check_tasks.py` PASS。
  自己記錄 task-rules.md 的檔會變成 CHANGED，讀過 The Summary Table 一節之後重記。

- **`check_tasks.py` 對 task 檔裡 keep-English list 的 Flagged 譯法出 warning**（Task 69）：新的第 17 項檢查列出 task 檔標題、內文與表格裡的 Flagged 譯法，不看日誌、fenced block、其他標題、inline code、連結目標與談譯法本身的行；它只印 `[WARN]`，verdict 仍是 PASS。
  談譯法的 task 檔在標題下一行加 `<!-- keep-english: off -->` 就不查；單一行在清單符號之後加 `<!-- keep-english: ok -->`。
  [task-rules.md](rules/task-rules.md) 與中文版多了一條說明。
  Forge 要做的：沒有一定要做的；`check_tasks.py` 會開始列出 warning，例如 InvestForge 有 86 個。
  要清掉，就照 Task 69 的做法把譯法換成英文 term，或替談譯法的檔與行加上標記。

- **c4 可以指定 C4 Dir，只有一個 module 的 container 也畫一個 component**（Task 132.11）：[c4](skills/c4/SKILL.md) 的 prompt 在 app 的下一行可以給一個目錄，作為 C4 Dir（新的 Prompt 4，原本的 Prompt 4 改成 Prompt 5）；沒有給時照舊是 app 的 `docs/c4/` 或 skill 的 `references/c4/`；`source` 仍從 app 的根目錄起算，app 或 skill 仍看 app 目錄有沒有 SKILL.md。
  [c4-modeling-rules.md](skills/c4/references/c4-modeling-rules.md) 改成「A container that holds only one module has that module as its one component」，所以只有一支程式的 container 也有 Component view，dynamic view 的 key 也有 component id 可用。
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 的 Execution Flow 多一行指示：留在頁面上、不呼叫路由的流程沒有 dynamic view，那一格寫 `—`；這邊的 check-rsdc README 已重記 template。
  Forge 要做的：已畫好的 `workspace.dsl` 在重跑 `/c4` 後，只有一個 module 的程式 container 會多出一個 component 與它的 Component view，嵌了這些圖的 RSDC 跟著更新；自己記錄 RSDC-App-tmp.md 的檔會變成 CHANGED，讀過這一行後重記。

- **gen-imp-app 的 Step 1 在 app dir 已存在時先問使用者，指令範例改用 `/`**（Task 24）：[Step 1](skills/gen-imp-app/SKILL.md) 開頭多一項：app dir 已經存在時停下來，問使用者要另取 app dir 名稱，還是確定寫掉它，因為 Step 1 會整個寫掉 Step 2 的修改，或 handoff 之後 builder 做出的 app dir。
  Step 0 與 Step 3 的兩個指令範例改用 `/` 分隔路徑，以前在 macOS 與 Linux 的 shell 會壞掉；description 寫出 Step 3 的 handoff file，Step 3 的 builder 那一句用 term app config keys。
  Forge 要做的：沒有要改的檔；對已有 app dir 的 app 跑 Step 1 時，要回答這個新問題。

- **gen-imp-app 寫出的 owner skill 有了照範本的 README pair，checker 也檢查它**（Task 24）：[gen-imp-app](skills/gen-imp-app/SKILL.md) 的 Step 3 不再把 `# Dataflow` 與每個 step 的 step purpose 寫進 owner skill 的 SKILL.md，改成照 README-tmp.md 寫 `README.md` 與 `README-tw.md`（Dataflow、Step Purposes、Files Each Step Uses、When the Skill Is Changed、Tracked Dependencies，最後是 `# Prompts`），並以 `depends_on.py record` 記錄 header quote。
  owner skill 每個 step 的開頭從四項變成三項（component、contract、verification obligations）；`step_3.yaml` 的 `readme` 改成 `readmePair`。
  `check_owner_skill.py` 多了 README pair 的檢查，並把 SKILL.md 裡的 `# Dataflow`、`# Steps at a Glance` 與 `- **Purpose**:` 報成 FAIL；找剩下的 placeholder 時也認得 `{SKILL_NAME}` 形式，以前只認舊的三個底線形式，所以找不到。
  Forge 要做的：已經產生的 owner skill 不必改，但對它重跑 `check_owner_skill.py` 會因為沒有 README pair 或 SKILL.md 有 `# Dataflow` 而 FAIL；要改時用 check-skill 檢查那個 owner skill，照 finding 把這些內容搬到 README pair。
  之後由 gen-imp-app 產生的 owner skill 都是新格式。

- **gen-imp-app 有了 README.md**（Task 24）：新的 [README.md](skills/gen-imp-app/README.md) 照 README-tmp.md 寫，header quote 記錄 gen-rsdc-app 的 SKILL.md 與 RSDC-Standard.md。
  [SKILL.md](skills/gen-imp-app/SKILL.md) 刪掉三個 step 底下的「No script for this step」（scripted-versus-not 現在只寫在 README 一次）、MUST FOLLOW 重寫 skill-writing.md 的兩條規則與 term no forward-reference；step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 gen-imp-app 時，check 1 不再報缺 README.md。

- **reformat-md 有了 README.md**（Task 24）：新的 [README.md](skills/reformat-md/README.md) 照 README-tmp.md 寫，When the Skill Is Changed 以 ⇄ 列出它的三支 script 與 md-style.md，並說明其他 skill 也執行 `reformat_md.py` 與 `check_reformat.py`。
  [SKILL.md](skills/reformat-md/SKILL.md) 的 Prompt 1 換成 `/reformat-md` 加路徑；四個連到 md-style.md 的連結改成 `{skillGroups.common}/rules/md-style.md`，以前在 Forge 會斷掉；Step 1 說明 `run step 1` 會丟掉 Step 2 手動放回的數字，之後要再跑 Step 2。
  兩支 script 沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 reformat-md 時，check 1 不再報缺 README.md。

- **check-wiki-doc 的 SKILL.md 照範本的結構排，並有了 README.md**（Task 24）：[SKILL.md](skills/check-wiki-doc/SKILL.md) 的 heading 改成範本的 `# TERMINOLOGY` 到 `# Workflow` 與 `## Step 0 - Warmup` 到 `## Step 5 - Change the Documents`，參數段的範例成為 Prompt 1、其餘搬進 Step 0，內文仍是中文，step 的做法沒有改。
  `# MUST FOLLOW` 補上一次執行一個步驟、沒有 `run step N` selector、不寫 MD report 與 step file；`# CONFIGURATION` 三行只留值。
  新的英文 [README.md](skills/check-wiki-doc/README.md) 照 README-tmp.md 寫，header quote 記錄它執行的 `scan_md_deps.py` 與 `depends_on.py`。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 check-wiki-doc 時，check 1 不再報缺 README.md 與缺 heading；說 `### 3.` 這類舊步驟名稱的地方，改成 Step 3。

- **ask-note 有了 README.md，SKILL.md 拿掉該放在 README 的內容**（Task 24）：新的 [README.md](skills/ask-note/README.md) 照 README-tmp.md 寫，Step Purposes 與 Files Each Step Uses 照原意收下 SKILL.md 的 5 個 Purpose 與 scripted-versus-not 的粗體句，When the Skill Is Changed 列出 `search_notes.py` 與 write-note。
  [SKILL.md](skills/ask-note/SKILL.md) 拿掉這些 Purpose、介紹 Purpose 的段落與粗體句，也拿掉 MUST FOLLOW 重寫 skill-writing.md 的兩條規則與只用在那裡的 term no forward-reference；step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 ask-note 時，check 1 不再報 1.11（SKILL.md 有該放在 README 的內容）。

- **write-topic 有了 README.md，SKILL.md 補上範本的段落**（Task 24）：新的 [README.md](skills/write-topic/README.md) 照 README-tmp.md 寫，header quote 與 When the Skill Is Changed 列出 task-rules.md，因為兩者規定同一組不能用在 topic 標題的字元。
  [SKILL.md](skills/write-topic/SKILL.md) 的 `# MUST FOLLOW` 說明沒有 `run step N` selector；`# CONFIGURATION` 的 Images directory 與 Topic file 兩行只留路徑。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 write-topic 時，check 1 不再報缺 README.md。

- **write-note 有了 README.md，SKILL.md 補上範本的段落，Step 0 不再執行 PowerShell**（Task 24）：新的 [README.md](skills/write-note/README.md) 照 README-tmp.md 寫，When the Skill Is Changed 列出讀寫每日筆記的 add-tags-note、write-note-tags 與 write-note-new-files。
  [SKILL.md](skills/write-note/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Daily note、Referenced note、Tag database），`# CONFIGURATION` 的 Note file 改名為 Daily note；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file，並拿掉重寫 skill-writing.md 的兩條規則。
  Step 0 取日期、時間與星期縮寫不再執行 PowerShell 的 `Get-Date`，只說格式，所以在 macOS 與 Linux 也能跑；每日筆記的格式沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 write-note 時，check 1 不再報缺 README.md。

- **write-note-new-files 有了 README.md，SKILL.md 補上範本的段落，Step 0 不再執行 PowerShell**（Task 24）：新的 [README.md](skills/write-note-new-files/README.md) 照 README-tmp.md 寫，When the Skill Is Changed 列出 write-note 與 add-tags-note；add-tags-note 的 README 也反過來列出本 skill，因為它讀本 skill 寫的 `Note:` 行。
  [SKILL.md](skills/write-note-new-files/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Daily note、Recently-added-files data、New Notes section、Tag database），`# CONFIGURATION` 的 Note file 改名為 Daily note；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file，並拿掉重寫 skill-writing.md 的兩條規則；連到 write-note 的連結改成 `{skillGroups.common}/...`，以前在 Forge 會斷掉。
  Step 0 取日期、時間與星期縮寫不再執行 PowerShell 的 `Get-Date`，只說格式，所以在 macOS 與 Linux 也能跑。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 write-note-new-files 時，check 1 不再報缺 README.md。

- **set-tag-status 有了 README.md，SKILL.md 補上範本的段落，Step 3 改從 `step_2.yaml` 讀更新的 tag**（Task 24）：新的 [README.md](skills/set-tag-status/README.md) 照 README-tmp.md 寫，When the Skill Is Changed 列出也讀 `database/tags.yaml` 的 4 個 skill。
  [SKILL.md](skills/set-tag-status/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Tag database），`# CONFIGURATION` 的 Tags file 改名為 Tag database；`# MUST FOLLOW` 說明沒有 `run step N` selector；Step 3 先從 `step_2.yaml` 讀 tag、舊的與新的 status，再寫 MD report 的 Updated Tags，以前沒說這一節的資料從哪裡來。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 set-tag-status 時，check 1 不再報缺 README.md。

- **write-note-tags 有了 README.md，SKILL.md 補上範本的段落**（Task 24）：新的 [README.md](skills/write-note-tags/README.md) 照 README-tmp.md 寫，When the Skill Is Changed 列出 write-note 與 add-tags-note；add-tags-note 的 README 也反過來列出 write-note-tags，因為它讀本 skill 寫的 section `>Tags:` 行。
  [SKILL.md](skills/write-note-tags/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Daily note、Section tag line、Tag database），`# CONFIGURATION` 的 Note file 改名為 Daily note，兩行只留路徑；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 write-note-tags 時，check 1 不再報缺 README.md。

- **del-tags 有了 README.md，SKILL.md 補上範本的段落**（Task 24）：新的 [README.md](skills/del-tags/README.md) 照 add-tags 的 README.md 寫，兩份的 When the Skill Is Changed 互相列出，因為兩個 skill 讀寫同一種 Tags field 與 build-log 的列。
  [SKILL.md](skills/del-tags/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Target file、Tag value、Tag database、Build-log MD report），`# CONFIGURATION` 的 Untagged files 改名為 Target files，三行只留路徑；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file；Prompt 1 以 `/del-tags` 開頭；Step 2 不再執行 PowerShell 的 `Get-Date`，只說時間格式 `yyyy-MM-dd HH:mm`。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 del-tags 時，check 1 不再報缺 README.md。

- **add-tags-note 有了 README.md，SKILL.md 補上範本的段落**（Task 24）：新的 [README.md](skills/add-tags-note/README.md) 照 README-tmp.md 寫出 Dataflow、Step Purposes、Files Each Step Uses、When the Skill Is Changed 與 Tracked Dependencies。
  [SKILL.md](skills/add-tags-note/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Daily note、Referenced note、Section tags、Tag database），`# CONFIGURATION` 的三行只留路徑；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file。
  step 的做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 add-tags-note 時，check 1 不再報缺 README.md。

- **add-tags 有了 README.md，SKILL.md 補上範本的段落**（Task 24）：新的 [README.md](skills/add-tags/README.md) 照 README-tmp.md 寫出 Dataflow、Step Purposes、Files Each Step Uses、When the Skill Is Changed 與 Tracked Dependencies。
  [SKILL.md](skills/add-tags/SKILL.md) 多了 `# DEDICATED TERMINOLOGY`（Target file、Tag value、Tag database、Build-log MD report），`# CONFIGURATION` 的 Tagged files 改名為 Target files，三行只留路徑；`# MUST FOLLOW` 說明沒有 `run step N` selector，也不寫 MD report 與 step file；Prompt 1 以 `/add-tags` 開頭。
  Step 2 不再執行 PowerShell 的 `Get-Date`，只說 Updated field 的時間格式 `yyyy-MM-dd HH:mm`，所以在 macOS 與 Linux 也能跑；step 的其他做法沒有改。
  Forge 要做的：沒有要改的檔；以 check-skill 檢查 add-tags 時，check 1 不再報缺 README.md。

- **check-skill 與 check-rsdc 的 item 改名為 entry，items file 改為 `entries.json`，並改了它與 status file 的 key**（Task 137）：[check-skill](skills/check-skill/SKILL.md) 與 [check-rsdc](skills/check-rsdc/SKILL.md) 的 term item、decision item、items file 改為 entry、decision entry、entries file，Step 6（check-skill）與 Step 5（check-rsdc）的標題改為 Apply the Named Entries 與 Apply the Selected Entries。
  entries file 是 `entries.json`：每個 check 的 `items` 改為 `entries`；拿掉 `type`，有 `options` 的 entry 是 decision entry，沒有的是 direct fix；`recommended` 改為 `best`，卡片與報告的標籤 **Recommended** 改為 **Best option**；check-rsdc 的 entry 多了 `severity`（`issue` 或 `recommendation`），標題不再用括號帶嚴重度。
  使用者寫在卡片上的 note 改名為 **comment**：status file `review-status.json` 的 `items` 改為 `entries`，每筆的 `note` 改為 `comment`，`version` 是 2；卡片的輸入框是「Comment (optional)」。
  兩支 make_review.py 只讀 `entries.json` 與 `best`，decision entry 少了 `why` 也報 FAIL；check-rsdc 的 builder 對 `{{` 與 `}}` 之間不是 `{{en:N}}` 或 `{{tw:N}}` 的文字報 FAIL，以前會放過。
  check-rsdc 的 term standard 改為 **RSDC Standard**，Technical words 加上 comment、severity 與 RSDC Standard。
  Forge 要做的：Forge 若有自己的 check-skill 或 check-rsdc run 的 Checkpoint Dir，要重建它的 review page，得先把 `items.json` 改成新格式；新的 run 不必做什麼；正在跑的 review server（port 8791、8792）要重新啟動，舊的 server 會寫出舊的 key。

- **gen-rsdc-skill 先執行 c4 畫 C4 model、對名稱，再嵌入 view 寫 RSDC；skill 的 RSDC template 的 3.3 寫出每個 component 的檔案**（Task 132.4）：[gen-rsdc-skill](skills/gen-rsdc-skill/SKILL.md) 在 Step 4 Delimit the System 之後多了 Step 5「Have c4 Draw the C4 Model」與 Step 6「Match the Context Names」，原來的 Step 5–10 變成 Step 7–12，step file 跟著改號；Prompt 2 的 `run step 9` 改成 `run step 11`，仍是 Check the Skill's Citations。
  Step 5 以 `/c4 <skill 的目錄>` 執行 c4，C4 model 寫在 skill 的 `references/c4/`，Structurizr local 留著在跑；Step 6 列出 SystemContext 的人與外部 system，連同 delimitation 與已有 RSDC 的名稱請使用者確認，把 delimitation 留給 skill 的程式從 model 移除，並把 software system 改名成 system name（c4 以 skill 的目錄命名，嵌進 RSDC 會指名 skill），再 validate 並重新 export。
  Step 7 照定下的名稱寫 Terminology 與 Artifact Types，原樣嵌入 view，3.3 寫出每個 component 在 model 的檔與 view，3.4 寫出 dynamic view；Step 9 的 checker 加上 `--c4`；Step 10 讓 target skill 的 CONFIGURATION 連到 C4 model、Directory Structure 列出 `references/c4/`；MD report 多了 C4 Model 與 Context Names 兩節。
  [RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 的 3.3：程式與共用模組的 bullet 也寫出 `, the file `…`` ，並多一行說明檔案是 C4 model 的 `source`；`--standard` 仍是 PASS，這邊的 check-rsdc README 已重記 template。
  Step 0 確認的檔改成 `data-types.md`、多確認 c4 的 SKILL.md，Step 2 的連結改成 `[[data-types]]`；description 從 1044 字縮到 997 字。
  Forge 要做的：自己記錄 RSDC-Skill-System-tmp.md 的檔會變成 CHANGED，讀過 3.3 的變更後重記；已寫好的 skill RSDC 在重跑 gen-rsdc-skill 前不必改；跑 gen-rsdc-skill 時要回答 c4 的 deployment 與名稱的問題，結束後以 `kill <pid>` 停掉 Structurizr local；用 `run step N` 的指令要改成新的號碼。

- **check-skill 的準則 2.4 也判寫死 skill group 根目錄的連結，stub 的訊息跨行也認得**（Task 138）：`scan_skill.py` 新增 `config_shape.literal_group_links`，列出 `SKILL.md` 中寫死 `skill-groups/...` 的 Markdown 連結，準則 2.4 判成 recommendation，修法是改成 `{skillGroups.<group>}/...`；`scripts_that_are_stubs` 讀到 `sys.exit` 或 `raise` 的右括號為止，訊息拆成幾段字串、跨了行也算。
  Forge 要做的：下次以 check-skill 跑 check 2 時，可能多出寫死連結的 recommendation，照 finding 改成 `{skillGroups.<group>}/...`；Forge 自己的 skill 寫死 `skill-groups/common/...` 的連結本來就找不到檔，由準則 1.16 報。

- **imp-app 的 `reverse` 留下 c4 的 Structurizr local**（Task 132.4）：[imp-app](skills/imp-app/SKILL.md) 的承諾從「`vibe`、`reverse` 與 `update` 不留下伺服器」改成「不留下 app 的伺服器」，server origin、Workflow 開頭的總結句與 `reverse` 的結尾跟著改。
  `reverse` 把 gen-rsdc-app 的三個問題（app 在哪裡跑、名稱、commit）都轉給使用者，結尾從 handoff file 顯示 Structurizr local 的 URL 與 PID，以及 `kill <pid>`，`step_2.yaml` 多了 `structurizr`，MD report 的 Summary line 也寫出它；gen-rsdc-app 與 component 的定義改成新流程。
  Forge 要做的：沒有要改的檔；跑 `reverse` 時要回答兩個新問題，結束後以 `kill <pid>` 停掉 Structurizr local。

- **gen-rsdc-app 先執行 c4 畫 C4 model、和使用者對名稱，再嵌入 view 寫 RSDC**（Task 132.4）：[gen-rsdc-app](skills/gen-rsdc-app/SKILL.md) 多了 Step 1「Have c4 Draw the C4 Model」與 Step 2「Match the Context Names」，原來的 Step 1、2 變成 Step 3、4，step file 也跟著改成 `step_3.yaml` 與 `step_4.yaml`。
  Step 1 依名稱執行 c4 skill（`/c4 {app dir}`），c4 會問 app 在哪裡跑，並留下 Structurizr local 在跑；Step 2 列出 view `SystemContext` 的每個人與外部 system，連同已有 RSDC 的名稱，請使用者確認，改名時只改 `workspace.dsl` 裡的名稱，再 validate 並重新 export views。
  Step 3 照 Step 2 的名稱寫 Terminology 與 Artifact Types，從 `docs/c4/views/` 原樣嵌入 System Context、Containers 與 Components 的 view，Core Component Responsibilities 寫出每個 component 在 model 的檔與 view，Execution Flow 寫出 dynamic view；RSDC Checker 一律加上 `--c4 "{app dir}/docs/c4/workspace.dsl"`。
  「不留下任何正在跑的東西」改成「只留下 c4 skill 的 Structurizr local 在跑」；Step 0 確認的檔改成 `data-types.md`，template 檢查的連結改成 `[[data-types]]`，並多確認 c4 的 SKILL.md；description 縮到 1024 字以內。
  Forge 要做的：之後跑 gen-rsdc-app（或執行它的 imp-app `reverse`）時，要回答 app 在哪裡跑與名稱兩個問題，`{app dir}/docs/c4/` 會被寫入，結束後以 `kill <pid>` 停掉 Structurizr local；需要 `structurizr` 指令；沒有要改的檔。

- **check-skill 多了準則 2.9，並解析 `{skillGroups.…}` 連結、報出 stub**（Task 128）：check 2 多了 2.9 Generated configuration：workspace 以 `gen_config.py` 產生 `config.yaml` 時，叫 agent 直接改 `config.yaml` 的 step 或 reference 是 issue；準則 2.6 加上 Forge 的例外：`{skillGroups.common}` 在 workspace 外時，與專案無關的 skill 放在 workspace 自己的群組不是 finding。
  `scan_skill.py` 會以 `config.yaml` 的值解析 `{skillGroups.…}` 開頭的連結，找不到檔就列進 `broken_github_links`；也新增 `scripts_that_are_stubs`，列出以 `sys.exit` 或 `raise` 說「not written yet」的 script，準則 1.16 把 step 執行的 stub 判成 issue；找名稱時，句首的 In、If 等字與「Prompt 1」不再算進名稱；準則 4.3 不把 step 給報告段落的名稱算成 term 的變體。
  Forge 要做的：下次以 check-skill 跑 check 1 與 check 2 時可能多出 finding：找不到檔的 `{skillGroups.…}` 連結、step 執行的 stub、叫 agent 改 `config.yaml` 的 step，照 finding 修；通用的 skill 放在 Forge 自己的群組，不再被 2.6 報出來。

- **兩個 RSDC template 與 gen-rsdc-app、gen-rsdc-skill、imp-app 不再提 DFD**（Task 132.4）：兩個 template 的群組說明改成「讀寫表把多份輸入寫成同一列時」；三個 skill 的 RSDC standard 拿掉「with its diagram notation in DFD.md」，gen-rsdc-skill 的兩句改說讀寫表與 RSDC 的 Dataflow。
  twin 跟著改；兩個 template 的 `--standard` 仍是 PASS，這邊的 check-rsdc README 已重記兩個 template。
  Forge 要做的：自己記錄 RSDC-App-tmp.md 或 RSDC-Skill-System-tmp.md 的檔會變成 CHANGED，讀過這一行的變更後重記；已寫好的 RSDC 不必改。

### 2026-11-17

- **check_rsdc.py 以檔案路徑比對 RSDC 與它的 C4 model**（Task 132.8）：`--rsdc` 也讀 RSDC 旁的 `c4/workspace.dsl`，或新的 `--c4` 指定的那一份，經由 `structurizr export -format json` 讀成 model。
  Core Component Responsibilities 每個 component 寫的檔，要和 model 某個 component 的 property `source` 一樣，model 的每個 component 也要在 Core Component Responsibilities 裡；Components 與每個 component 寫出的 view 要是 model 的 Component view，並畫了那個 component；Execution Flow 表上的 dynamic view 要在 model 裡；不符時是 [FAIL]。
  沒有 model、沒有 `structurizr` 指令，或 model 是 c4 寫 property `source` 之前畫的，給一個 [WARN] 並略過比對。
  這邊的 InvFinSight-RSDC 與 4 份 RSDC 的 verdict 與 exit status 都沒變，只各多一個 [WARN]；check-rsdc 的 SKILL.md、README 與 twin 跟著改。
  Forge 要做的：舊的 `c4/workspace.dsl` 會得到「run /c4 again」的 [WARN]，重跑 `/c4 <app 的目錄>` 後才會比對；新格式的 RSDC 跑 check-rsdc 或 gen-rsdc-app 時，component 的檔與 view 要和 model 一致。

- **check_rsdc.py 印出造成每個結果的每一行，相對路徑從 workspace 根目錄讀，輸出是 UTF-8**（Task 132.8）：[check_rsdc.py](scripts/check_rsdc.py) 的 [FAIL] 與 [WARN] 不再只印 12 行再寫「... and N more」，而是印出每一行。
  相對的 `--rsdc`、`--tw`、`--template`、`--tw-template`、`--keep`、`--skill` 與 `--standard` 從新的 `--workspace`，或從目前目錄往上第一個 config.yaml 有 skillGroups 的目錄讀；找不到這種目錄時，照舊從目前目錄讀。
  stdout 與 stderr 設成 UTF-8，Windows 上 stdout 是 cp1252 時，印 twin 的中文不再以 UnicodeEncodeError 結束。
  這邊的 InvFinSight-RSDC 與 4 份 RSDC 照舊得出同樣的 verdict 與 exit status，只多印了原本被截掉的行；`--standard` 對兩個 template 仍是 PASS。
  Forge 要做的：沒有要改的檔；gen-rsdc-app、gen-rsdc-skill 與 check-rsdc 的 checker 輸出可能變長。

- **check-rsdc 把 twin 不對應判為 issue**（Task 132.2）：check-rsdc 的 **issue** 定義加上 **twin** 的定義，Step 3 表格的最後一欄改名 The rule，第 7 列寫明它的規則是 **twin** 的定義，不在 RSDC-Standard.md 裡。
  以前 twin 與英文檔不對應的 finding 只是 recommendation，check 7 最多給 ⚠️；現在它是 issue，check 7 可以給 ❌。
  Forge 要做的：沒有要改的檔；有 twin 的 RSDC 再跑 `/check-rsdc` 時，twin 不對應的地方會以 issue 報出，照報告修 twin。

- **c4 改成只讀 app 的原始碼：參數是 app 的目錄，輸出到 app 的 `docs/c4/`（skill 則是 `references/c4/`），每個元素以 property `source` 註明它來自哪個檔案，更新時保留名稱並列出差異，並把每個 view 匯出成 mermaid**（Task 132.3）：prompt 從 RSDC 的路徑改成 app 的目錄，例如 `/c4 ../InvestForge/InvFinSight`；目錄裡有 `SKILL.md` 時，它是 skill，c4 讀它執行的程式，輸出到 `references/c4/`。
  c4 不再讀 RSDC 與它的 twin。
  [c4-modeling-rules.md](skills/c4/references/c4-modeling-rules.md) 的「From an RSDC to a C4 Model」改成「From the Source to a C4 Model」：每個元素在 DSL 中有 `properties { "source" "<路徑>" }`，路徑從 app 根目錄起算，兩個以上以 `, ` 分隔，設定檔給的位址或路徑寫成 `app.config.json#quotes.tpex.url`；id 依規則只從原始碼產生；名稱、描述、動詞片語、view 的標題與註解都用英文；dynamic view 是 person 啟動的每個動作，也就是頁面的控制項或打開頁面，而且 server 為它讀寫資料或連到外部系統。
  workspace.dsl 已存在時，Step 0 先把它存成 Working Dir 的 `previous.dsl`；寫檔是 Step 2，它讓同 id 的元素保留原名稱，所以使用者為了對齊 RSDC 改的名稱不會被蓋掉，原始碼沒給部署時，也保留 workspace.dsl 原有的部署。
  詢問部署是寫檔之後的 Step 3：workspace.dsl 沒有部署時才問使用者，並把回答寫進 workspace.dsl；選「不要 Deployment view」時，software system 加上值為 `none` 的 property `deployment`，之後的執行不再問。
  Step 4 的 [check_dsl.py](skills/c4/scripts/check_dsl.py) 以 `--previous` 列出新增、刪除與改名的元素與關係，並以 `no_source` 列出沒有 source 的元素。
  新的 Step 5 以 `structurizr export -format mermaid` 把每個 view 寫成 `views/structurizr-<key>.mmd`，給把它們嵌進 RSDC 的 skill 用；開圖改成 Step 6。
  在 InvFinSight 的副本上跑兩次 `/c4`：第二次的 id 與第一次相同，差異清單是空的，事先改過的名稱也保留了。
  在拿掉 `start.sh` 與 `start.cmd` 的副本上，第一次的 Step 3 問使用者部署並寫進 workspace.dsl，第二次不再問，部署照舊。
  這邊 c4 的 `README.md` 與 `README-tw.md` 照現行的 DFD.md 重畫 Dataflow，並重記 DFD.md。
  Forge 要做的：以新的 prompt 重跑 `/c4 <app 的目錄>`。
  從 RSDC 畫出的舊 workspace.dsl（說明是繁體中文，例如 InvestForge 的 `InvFinSight/docs/c4/workspace.dsl`），第一次重跑時 id 會換成取自原始碼的，只有 id 剛好相同的元素保留舊名，Structurizr local 存在 `workspace.json` 的版面可能要重排；之後名稱由 Task 132.4 的步驟和 RSDC 對齊，c4 更新時會保留它們。
  c4 由元素沒有 property `source` 認出舊檔，不留它的部署：原始碼沒給部署時，第一次重跑的 Step 3 會再問一次。

### 2026-11-16

- **check-rsdc 照新格式檢查 RSDC：check_rsdc.py 不再檢查 DFD，改讀讀寫表、System Context 與第 3 章的 view；`--skill` 把沒寫節名的 § 引用判 FAIL**（Task 132.2）：[check_rsdc.py](scripts/check_rsdc.py) 拿掉 DFD 的檢查（圓角方塊、hexagon、藍線與 legend），載入新的 template 時不再停在「How to read the diagram:」。
  讀寫表：Type 只能是 external input、one-run data 或 record；Written by 與 Read by 的每個名字，是 Dataflow 開頭列出的 stage，或 Terminology、Artifact Types 的粗體詞（比對時忽略大小寫與開頭的 The、A、An）；Data 欄的每個名字也要是這樣的詞；external input 沒有 writer，手動修改它的 role 寫在括號裡；只有 record 有 Made from，Made from 的每一項是表中的一列，而且 record 的 writer 會讀它；Dataflow 列出的每個 stage 都在表裡。
  [data-types.md](references/data-types.md) 的兩種缺陷：Data Read/Write Rules 有 template 的那一段（「A defect by the one-writer rule.」或「A defect by the has-a-source rule.」）並寫出那份資料時是 WARN，沒有寫出是 FAIL；有那一段，表上卻沒有這種缺陷，也是 FAIL。
  Dataflow 只能有讀寫表與其後三個小節，而且不能有圖。
  System Context、Containers 與 Components 每個小節的圖，都要是 `structurizr export -f mermaid` 寫出的 view；System Context 的每個 person 與外部 system，名稱都要是 Terminology 或 Artifact Types 的詞；Core Component Responsibilities 的每個 component，都要寫出 Components 嵌入的一個 view。
  check-rsdc 的 Step 3 仍是七項 check：check 1 改名 Template shape and tables，也讀這些輸出。
  `--skill` 的 FAIL 附上補節名的指令 `renumber_rsdc.py <RSDC> --old-file <RSDC> --cites <SKILL.md> --write`：RSDC 沒有改號時，每個引用保留原號，並補上節名。
  以 `workspace.dsl` 的檔案路徑比對 RSDC 的部分，等 Task 132.3 定好 c4 寫出的路徑格式，由 Task 132.8 做。
  這邊的 check-rsdc `README.md` 與 `README-tw.md` 已重記 RSDC-Standard.md、data-types.md、check_rsdc.py、兩個 template 與 tw-keep-english.md；它們記錄的 DFD.md 仍等 Task 132.7。
  Forge 要做的：舊格式的 RSDC 跑 check-rsdc，會在缺少 System Context、Containers、Components，以及 Dataflow 有 DFD、沒有讀寫表的地方 FAIL，照下面 RSDC-Standard.md 261116 那一則，等 Task 132.4 再重寫；gen-rsdc-skill 的 Step 9 會把沒寫節名的 § 引用判 FAIL，對每個 FAIL 跑上面那個指令，看過清單再加 `--write`，skill 的 twin 用 RSDC 的 twin 另跑一次。

- **check_compiled.py 也檢查 stale 的兩次執行有沒有寫東西**（Task 74）：stale 副本的兩次執行改在它們自己的一個空資料夾跑，跑完多查一項 `no stale run wrote anything`，那個資料夾必須仍是空的，副本的資料夾除了檢查者自己改的 `SKILL.md` 也必須沒有改變。
  以前這兩次跑在已經查過是空的地方，之後沒有再查，所以 stale script 在拒絕之前寫了東西也會 PASS，但 SkillCompiler-RSDC 的 2.3 規定 refusal 什麼都不寫。
  SkillCompiler-RSDC 的 3.2 與 4.4 跟著改，4.5 Defects 拿掉這一項；這邊的 compile-skill `README.md` 與 `README-tw.md` 已重記 `[[SkillCompiler-RSDC]]`。
  這邊用新版檢查 InvestForge 的 report-inv-week/skill.py，仍是 PASS。
  Forge 要做的：對自己編好的 Compiled Script 重跑 `check_compiled.py`，新的一項 FAIL 就照 compile SOP Step 3 改 script，讓它每次被呼叫都先查指紋，stale 就直接以 `4` 結束、之前什麼都不做；自己記錄 `[[SkillCompiler-RSDC]]` 的檔若變成 CHANGED，讀過、確認仍成立後重記。

- **RSDC-Standard.md 換成 261116 版：第 2 章在 Artifact Types 與 Dataflow 之間多了 System Context 一項；Dataflow 不畫 DFD，改用讀寫表，也不再引用 DFD.md：三種資料與缺陷搬到新的 data-types.md，標準與 DFD.md 都引用它，彼此互不引用；第 3 章多了 Containers 與 Components，Execution Flow 改連 dynamic view；兩個 RSDC template 照著改，第 2 章從 Dataflow 起往後移一號，第 3 章重新編號，不再提 DFD；新增改節號的 renumber_rsdc.py；tw-keep-english.md 換成 261116 版，多了 container 與 view**（Task 132.1、Task 132.6、Task 132.7）：
  兩個 template 的第 2 章是 2.1 Terminology、2.2 Artifact Types、2.3 System Context（嵌入 `c4/workspace.dsl` 的 view `SystemContext`）、2.4 Dataflow，其後各節都多一號，到 2.11 Invariants。
  Dataflow 的 DFD 換成 `### Read/Write Table`（欄是 Data、Type、Written by、Made from、Read by，Made from 取代 DFD 的藍線）；Data Read/Write Rules 改說「表寫不出來的」。
  三種資料、兩種缺陷與輪流修改不算缺陷，搬到新的 [data-types.md](references/data-types.md)，只用中立的說法；標準的 Dataflow 與 [DFD.md](references/DFD.md) 都引用它，各自只說明讀寫表或 DFD 怎麼呈現它們。
  標準與 DFD.md 互不引用：DFD.md 若引用標準，標準將來再引用 DFD.md 時就會成環。
  兩個 template 的 Type 欄改成「as 2.2 defines them」，拿掉 `> [[DFD]]`，改記 `> [[data-types]]`，也拿掉檔頭提到 DFD.md 的那半句；第 3 章 Execution Flow 拿掉「nothing here is drawn as a DFD」。
  System Context 圖裡的每個人與每個外部 system，都用 Terminology 或 Artifact Types 的名稱；C4 model 的名稱不同時，由使用者選一個，改 C4 model，或改 Terminology、Artifact Types。
  [RSDC-App-tmp.md](skills/gen-rsdc-app/assets/RSDC-App-tmp.md) 的第 3 章改成 3.1 Containers、3.2 Components、3.3 Core Component Responsibilities（每個 component 寫出畫它的 view）、3.4 Execution Flow（一張表把使用者能啟動的流程對到 dynamic view，不再畫 DFD）、3.5 Directory Structure、3.6 Presentation Form；[RSDC-Skill-System-tmp.md](skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 改成 3.1 到 3.4，Execution Flow 的表以 2.9 的命令對到 dynamic view。
  圖一律照 `structurizr export -w c4/workspace.dsl -f mermaid` 寫出的樣子原封不動嵌入，`c4/` 在 RSDC 旁邊。
  [renumber_rsdc.py](scripts/renumber_rsdc.py) 比對 RSDC 改號前（git 的版本，或 `--old-file` 給的舊檔）與改號後的節名，改 RSDC 裡沒動過的舊行與 `--cites` 檔裡的 § 引用；沒寫節名的 § 引用照舊號改，並補上節名；預設只列出要改的地方，加 `--write` 才寫檔。
  [tw-keep-english.md](references/tw-keep-english.md) 加上 C4 的 container 與 view，Flagged 是「容器」與「視圖」。
  check_rsdc.py 還要求 Dataflow 有 DFD，所以新格式的 RSDC 在 Task 132.2 改好 check-rsdc 之前跑 check-rsdc 會 FAIL；Task 132.2 之後，check-rsdc 的 `--skill` 也會把沒寫節名的 § 引用判 FAIL。
  這邊的 check-rsdc `README.md` 與 `README-tw.md` 記錄的 RSDC-Standard.md、兩個 template 與 tw-keep-english.md 也等 Task 132.2 再重記。
  這邊記錄 DFD.md 的 13 份 skill README 還是 CHANGED，Task 132.7 會重記：它們的圖仍然成立。
  Forge 要做的：做 keep-english chore；自己記錄 RSDC-Standard.md、RSDC-App-tmp.md、RSDC-Skill-System-tmp.md 或 tw-keep-english.md 的檔會變成 CHANGED，已寫好的 RSDC 維持舊格式，先不要重記，等 Task 132.4 的 gen-rsdc-app、gen-rsdc-skill 與 imp-app 能產生新格式再重寫；新格式的 RSDC 在 Task 132.2 之前不要跑 check-rsdc。
  重寫一份 RSDC 時，先照新的節號改好它的標題，再跑 `renumber_rsdc.py <RSDC> --cites <引用它的 skill 檔>`，看過清單再加 `--write`；RSDC 的 twin 與 skill 的 twin 各另跑一次；fenced block 裡的 § 引用它只列出，要自己改。
  重寫的 RSDC，header quote 不再有 `> [[DFD]]`。
  自己記錄 DFD.md 的檔會變成 CHANGED：三種資料與缺陷只是搬到標準，圖仍然成立，讀過 DFD.md 的變更後重記。

- **SKILL-tmp.md 的 CONFIGURATION 列出兩份 rules，每個 step 最後才寫進 run record；README-tmp.md 範例的 `step_0.yaml` 到 Step 1 是藍色；gen-skill 寫明輸入、檔名的值與箭頭的顏色**（Task 135）：SKILL-tmp.md 的 CONFIGURATION 多了 Report rules 與 Run data rules 兩行；Step 1 與 Step 2 的 `Add this step to the run record` 移到最後，`result: completed` 在存好報告之後才寫；報告檔還不存在時，例如 `run step 0` 之後，只顯示 run record 的路徑；寫出 run record 之前就停下的 run 不顯示路徑，只說停在哪裡；Step 0 的 `step_0.yaml` 那一項也列出 canonical skill invocation，「Add this step to the run record」自成最後一項。
  README-tmp.md 範例 Dataflow 的 `step_0.yaml` 到 Step 1 改成藍色，因為 Step 1 把 canonical skill invocation 與 run record 的路徑寫進報告表頭，圖例多一條說明。
  gen-skill：Step 0 要說明每個輸入在每一種 Prompt 範例裡的位置；檔名樣式中 `{yymmdd}` 以外的值只在 Step 0 的一項定義，由 `step_0.yaml` 那一項存；第一個存報告的 step 建立報告與表頭，並在那個 step 裡寫明；`step_0.yaml` 進到把值寫進 record 的 step 是藍色。
  這邊記錄 SKILL-tmp.md 與 README-tmp.md 的 7 份 README 都已重記。
  Forge 要做的：自己記錄 SKILL-tmp.md 或 README-tmp.md 的檔會變成 CHANGED，讀過、確認仍成立後重記，已寫好的 skill 維持舊形狀即可。

### 2026-11-15

- **forge-setup.md 的 Step 2 補上 run 寫出的目錄、檢查只看 `workBranches`，也不再要 `wikiRootDir`**（Task 134）：建 Forge 時，`.gitignore` 除了 `/config.yaml` 與 `/config.local.yaml`，也要加 `checkpoints/`、`temp/`、`database/` 與 `handoff/`；Step 2 的檢查改成 `workBranches` 的那一項不再是 `{WORK_BRANCH}`，template 註解裡的不算；`config.local.yaml` 只要 `gestaltRoot`、`workBranch` 與 `wikiDir` 三個值，[config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 也刪掉 `wikiRootDir` 那一行，因為沒有 script 讀它；[glossary.md](references/glossary.md) 的 knowledge-base root 不再說由 `wikiRootDir` 給路徑。
  Forge 要做的：確認 `.gitignore` 有 `checkpoints/`、`temp/`、`database/` 與 `handoff/`，沒有就補上；`config.shared.yaml` 與 `config.local.yaml` 的 `wikiRootDir` 可以刪掉，留著也不會出錯，刪了之後跑一次 `gen_config.py`。

- **check_rsdc.py 的 `--skill` 與 depends_on.py 的 `cited` 不再把 inline code 裡的 § 算成引用**（Task 75）：寫在 inline code 裡的 `§2.6 *The Verdict*` 只是示範寫法，兩支程式都略過它；`plan.md` §2 這種別的檔的引用照舊排除。
  gen-rsdc-skill 教 target skill 怎麼引用 RSDC 的 6 處範例改放進 inline code，它的 `--skill` 檢查從 FAIL 變成 PASS，記下的 `[[SkillCompiler-RSDC]]` 指紋只涵蓋 §2.3 *Dataflow*。
  這邊記錄 depends_on.py 或 check_rsdc.py 的 README（asd-ste、check-skill、gen-skill 與 check-rsdc）都已重記。
  Forge 要做的：自己記錄 depends_on.py 或 check_rsdc.py 的檔會變成 CHANGED，讀過、確認仍成立後重記；有 `cited` 記錄的檔若把真正的引用寫在 inline code 裡，`depends_on.py check` 會報 CHANGED，把那個引用移出 inline code 再重記。

- **SKILL-tmp.md 的 rules 連結改用 `{skillGroups.common}`、script 改收 Run Number；gen-skill 新增 Step 7，跑 `gen_config.py` 登記新 skill**（Task 115）：SKILL-tmp.md 的 MUST FOLLOW 兩個連結改成 `[run-data-rules.md]({skillGroups.common}/rules/run-data-rules.md)` 這種寫法，Step 0 也把 `{skillGroups.common}` 換成值；`run step 0` 開始新的一次執行，其他的 `run step N` 接續上一次執行；MUST FOLLOW 多一行寫出 data file 的名稱；Step 0 把 Run Number 與 `config.yaml` 的值也存進 `step_0.yaml`，讓 `run step N` 拿得到；Step 1 的指令改用 `/`，傳 `--run {yymmdd}.{N}` 給 script，不再傳 `{WORKING_DIR}`。
  README-tmp.md 的範例 Dataflow 多一條 `step_0.yaml` 到 Step 2 的黑色箭頭，Files Each Step Uses 也寫出 Step 1 與 Step 2 讀 `step_0.yaml`。
  gen-skill 的 Step 0 先請使用者確認 skill group，`skillGroups` 沒有的 group 就停下，common 在 workspace 外時預設提議 workspace 自己的 group；Step 1 提醒報告的檔名樣式要帶一個隨輸入而不同的值；Step 3 逐一刪掉 template 寫給作者的句子，Prompt Examples 寫出輸入，`run step N` 只在有 step file 時保留；Step 4 的 stub 有內容，script 的 stub 會以錯誤結束；common 在 workspace 外時，新 README 的 header quote 寫 `{skillGroups.common}`，記錄時加 `--config`。
  這邊記錄 SKILL-tmp.md 與 README-tmp.md 的 7 份 README 都已重記。
  Forge 要做的：自己記錄 SKILL-tmp.md 或 README-tmp.md 的檔會變成 CHANGED，讀過、確認仍成立後重記，已寫好的 skill 維持舊形狀即可；在 Forge 裡以 gen-skill 寫出的 skill，README 的 header quote 用 `{skillGroups.common}`，對它跑 `depends_on.py check` 要加 `--config config.yaml`；gen-skill 最後會自己跑 `gen_config.py`，不必再手動跑。

- **tw-keep-english.md 換成 261115 版：glossary 多了「字彙表」**（Task 133）：[tw-keep-english.md](references/tw-keep-english.md) 的 glossary 那一列，Replaces 與 Flagged 加上「字彙表」，說明改成四種譯法；中文版 tw-keep-english-tw.md 的同一列跟著改。
  以前的稽核與 `check_parity.py --keep` 都抓不到「字彙表」；這邊有 4 份中文版、23 行用它指 glossary，由 Task 73 改。
  這邊記錄 tw-keep-english.md 的 check-rsdc `README.md` 與 `README-tw.md` 都已重記。
  Forge 要做的：做 keep-english chore；中文版的「字彙表」指 glossary 的，改成 glossary；自己記錄 tw-keep-english.md 的檔會變成 CHANGED，讀過、確認仍成立後重記。

- **skill-writing.md 多一條規則：skill 執行的程式不使用 LLM；check-skill 加準則 1.18 檢查它**（Task 76）：規則放在「A skill tells one time」那一條之後，需要 LLM 的 step 由 agent 依 `SKILL.md` 的指示做。
  check-skill 的 check 1 多了 1.18 Programs that use an LLM：step 執行的 script 或命令 import LLM client、送 request 給 LLM 的 API，或啟動 agent（例如 `claude -p`），都是 issue；check 1 為此也讀整份 `SKILL.md` 與每個 step 執行的 script。
  這邊記錄 skill-writing.md 的 15 份檔都已重記。
  Forge 要做的：自己記錄 skill-writing.md 的檔會變成 CHANGED，讀過、確認仍成立後重記；下次以 check-skill 跑 check 1 時，1.18 可能多出 issue，照 finding 把用 LLM 的程式改成由 agent 照 `SKILL.md` 做的 step。

- **check-skill 的準則 6.5 也讀每個 step 的文字與寫出資料的 script**（Task 129）：`unsourced_data` 只看 Dataflow 圖上有沒有箭頭到達節點；現在 check 6 也要比對 step 所用的每一項資料，與寫出它的 step 或 script 說它寫了什麼，由 script 寫出時就讀那支 script。
  step 使用、卻沒有任何 step 或 script 寫出的項目是 issue，例如 c4 修正前的 Step 4 要找沒出現在任何 view 的元素，`check.json` 卻只有每個 view 的元素數目。
  Forge 要做的：下次以 check-skill 跑 check 6 時，6.5 可能多出這種 issue；照 finding 讓寫出資料的 step 或 script 補上那一項，或改 step 所用的資料。

- **check-skill 的準則 4.4 也判 step 重述它遵循的 reference 的規則**（Task 129）：step 寫出它遵循的某份 reference 的一條規則（條件與結果）就是第二份，不論說法與 reference 相同或相反都是 issue；只寫出 reference 的名稱，或寫 reference 沒有的、step 自己的工作，不是 finding。
  修法是把這份副本換成一句讓 agent 遵循該 reference 的話，不能只刪掉。
  Forge 要做的：下次以 check-skill 跑 check 4 時，4.4 可能多出這種 issue；照 finding 把 step 的重述換成指向 reference 的一句。

- **RSDC-App-tmp-tw.md 的 shared line 把「識別碼」改成 identifier**（Task 130）：app template 的 twin 第 27 行，第 1 章開頭那句改為「不寫 component、函式庫、路由或取自 app 原始碼的 identifier，也不寫從某一次執行中量到的數字。」，與 [tw-keep-english.md](references/tw-keep-english.md) 一致；以前照抄這句的 RSDC twin，`check_rsdc.py` 一邊報 keep-English 的譯法，改了又報 shared line 不同。
  chinese 的 SKILL-tw.md 的 3 處「識別碼」也改成 identifier。
  Forge 要做的：用 app template 寫的每份 `X-RSDC-tw.md`，第 1 章開頭那句照抄新的句子（通常是第 14 行），不必重新 record 指紋；之後 `check_rsdc.py --tw` 不再報「識別碼」，也不報 shared line 不同。

- **check-skill 多了審核頁，Working Dir 從 `temp/` 搬到 `checkpoints/`**（Task 127）：Step 4 除了在對話中回報，也把報告寫成 `items.json`，以 [make_review.py](skills/check-skill/scripts/make_review.py) 產生 `review.html`：每個受檢 skill 一個分頁、每個 item 一張卡片，下方可切換被引用的檔案，英文檔與 `-tw` 並排；line reference 是 `{{SKILL.md:44}}` 這種帶檔名的寫法。
  [review_server.js](skills/check-skill/scripts/review_server.js)（port 8792；asd-ste 是 8790、check-rsdc 是 8791）把卡片上的選擇寫進 `review-status.json`；Step 6 在使用者回 `apply` 後以 `make_review.py selections` 讀它，對話中直接打 `fix 1.1` 仍可用，且以打的為準。
  `scan_skill.py` 的 facts file 改寫到 `checkpoints/check-skill/{yymmdd}.{N}/facts.yaml`。
  Forge 要做的：用審核頁需要 Node.js；沒有 Node.js 時 Step 4 給頁面路徑，照舊在對話打編號。
  自己的文件或腳本讀 `temp/check-skill/` 的，改成 `checkpoints/check-skill/`。

- **新增 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr local 看圖**（Task 126）：[c4](skills/c4/SKILL.md) 把一份 RSDC 與它的 twin 讀成 model，在 RSDC 旁邊寫出 `c4/workspace.dsl`（System Context、Container、Component、Dynamic 與 Deployment view），以本機的 `structurizr validate`、`inspect` 與 `export -format json` 檢查，再在背景開 `structurizr local` 給使用者看圖；DSL 不送到遠端的 MCP。
  Forge 要做的：用 c4 前先 `brew install structurizr`（需要 Java）；跑 `gen_config.py`，讓 `AGENTS.md` 的 skill 表列出 c4。
  `structurizr local` 會在 `c4/` 寫 `workspace.json`（使用者調的版面，可以 commit）與 `.structurizr/`（伺服器的索引，可以放進 `.gitignore`）。

- **check-rsdc 多了審核頁，Working Dir 從 `temp/` 搬到 `checkpoints/`**（Task 125）：Step 4 除了在對話中呈現報告，也把報告寫成 `items.json`，以 [make_review.py](skills/check-rsdc/scripts/make_review.py) 產生 `review.html`：每個 item 一張卡片，RSDC 與 twin 並排，點行號就捲到那一行；卡片上選 套用／略過／待解釋 或 option 字母，另可寫備註。
  [review_server.js](skills/check-rsdc/scripts/review_server.js)（port 8791，與 asd-ste 的 8790 分開）服務頁面，把選擇寫進 `review-status.json`；Step 5 在使用者回 `apply` 後以 `make_review.py selections` 讀它，對話中直接打編號仍可用，且以打的為準。
  Working Dir 改成 Checkpoint Dir `checkpoints/check-rsdc/{yymmdd}.{N}/`，因為狀態檔要留到 Step 5，而 Step 5 可能在另一個 session。
  Forge 要做的：用審核頁需要 Node.js；沒有 Node.js 時 Step 4 給頁面路徑，照舊在對話打編號。
  `checkpoints/` 要在 `.gitignore`（run-data-rules.md 本來就要求）。
  自己的文件寫了 `temp/check-rsdc/` 的，改成 `checkpoints/check-rsdc/`。

- **check-skill 判只對某個 agent 成立的假設與字彙表重述的規則，準則 6.3 寫明存在檢查算不算讀取**：準則 5.6 改名為 Agent-specific tools and assumptions，也判因為某個 agent 或編輯器會自己做、step 就省略的動作，例如以 VS Code 的 `chat.agentSkillsLocations` 為由不登記新的 skill，而 `AGENTS.md` 要求跑 `gen_config.py`；check 5 為此讀工作區的 `AGENTS.md`。
  準則 4.4 也判字彙表的條目重述 `# MUST FOLLOW`、某個 step 或 step 遵循的 reference 的規則；check 4 為此也讀那些 reference。
  準則 6.3 說：檢查某個檔案在不在，沒有它 step 就停止、詢問或略過工作，這就是對那個檔案的一次讀取，圖上要畫黑色箭頭；Step 0 檢查 skill 執行所需的 script、reference、規則與 template 在不在，則不算。
  Forge 要做的：下次以 check-skill 檢查 skill 時，4.4、5.6 與 6.3 可能多出 finding，例如 Step 0 在輸出已存在時詢問是否覆寫，圖上卻沒有從那個輸出到 Step 0 的箭頭；照 finding 修。
- **check-skill 也判寫範本的 skill 的殘留規則，以及指兩個東西的說法**：準則 1.8 也讀寫範本的 skill 給的殘留 placeholder 規則；規則若也符合範本要留下、或 step 刻意寫入的 token，例如 `{yymmdd}.{N}` 的 `{N}`，就是 issue。
  準則 4.4 也判不是 term、卻指兩個東西的說法，例如 "this skill" 有時指 skill 自己、有時指它寫出的 skill。
  Forge 要做的：下次以 check-skill 檢查會寫範本的 skill 時，1.8 與 4.4 可能多出 finding；照 finding 修。

### 2026-11-14

- **`check_rsdc.py` 搬到 `scripts/`，並依標題編號讀章節；新增 check-rsdc**（Task 119）：gen-rsdc-skill 的 `skills/gen-rsdc-skill/scripts/check_rsdc.py` 搬到 [scripts/check_rsdc.py](scripts/check_rsdc.py)，由 gen-rsdc-skill、gen-rsdc-app 與新的 [check-rsdc](skills/check-rsdc/SKILL.md) 共用，舊路徑不再存在。
  `--rsdc` 依標題的編號判斷每一行在哪一章哪一節，不論標題層級：標題不是 template 格式的 RSDC，例如 `## 1 Requirements`，以前 forward reference 一律是假的 `[PASS]`，現在會列出來而 FAIL；另多一個 `[WARN]`，列出第 1 章的 inline code、URL 路徑、檔名與命令列旗標。
  check-rsdc 對照 RSDC-Standard.md 與 RSDC template 檢查一份寫好的 RSDC（commit ec132f0）。
  Forge 要做的：自己的 skill 或文件寫了舊路徑的，改成 `{skillGroups.common}/scripts/check_rsdc.py`；header quote 記錄了 `check_rsdc.py` 或 `tw-keep-english.md`（第 54 行改了措辭，版本不變）的文件，讀過變更後重新 `depends_on.py record`；跑 `gen_config.py`，讓 `AGENTS.md` 的 skill 表列出 check-rsdc。
- **check-skill 把標題裡的 title case 算成 term，準則 4.4 與 6.2 寫明兩種判法**：掃描器與準則 4.3 把標題裡每個字大寫的 term，例如 "Scan the Checked Skills"，算成 term 本身。
  準則 4.4 說縮短的 term，例如 "the dashboard"，只在可能指兩個東西時才算另一個名稱；準則 6.2 照 DFD.md，參數、設定與規則檔即使有值被抄進 record，箭頭仍是黑色，但 record 記的若是某個檔案本身的標題、term 或指紋，從那個檔案來的箭頭是藍色。
  Forge 要做的：下次以 check-skill 檢查 skill 時，4.3 的變體可能變少，4.4 可能多出一個說法指兩個東西的 finding；照 finding 修。
- **check-skill 認得更多定義開頭的檔名，準則 4.7 也看含小寫字的粗體名稱**：定義開頭的檔名前面可以有一個形容詞或所有格，例如 "the shared `depends_on.py`"、"this skill's `draft.py`"，掃描器也把它記成 term 的 literal，準則 4.1 因此找得到直接寫出它的地方。
  準則 4.7 讀整份 `SKILL.md`，也判含小寫字的粗體名稱，例如 **Classification table**；引入它並說明內容的那一行就是它的定義。
  Forge 要做的：下次以 check-skill 檢查 skill 時，4.1 與 4.7 可能多出 finding；照 finding 修。

### 2026-11-13

- **check-skill 把 `step_{N}.yaml` 記成 literal，check 4 也讀整份 `SKILL.md`**：掃描器把定義開頭有 placeholder 的檔名，例如 `step_{N}.yaml`，也記成 term 的 literal，所以準則 4.1 找得到直接寫出它的地方。
  準則 4.4 與 4.6 讀整份 `SKILL.md`，判換了說法重述的定義、同一個東西的另一個名稱，與沒用 term 的表格標頭和章節名稱。
  Forge 要做的：下次以 check-skill 檢查 skill 時，4.1、4.4 與 4.6 可能多出 finding，例如 MUST FOLLOW 寫 `step_{N}.yaml` 而不是 step file；照 finding 修。
- **`AGENTS.md` 的指令能直接跑，載入的 token 變少**（Task 113）：
  - [gen_config.py](scripts/gen_config.py)、[gen_agents_md.py](scripts/gen_agents_md.py) 與 [depends_on.py](scripts/depends_on.py)：用的 python 沒有 PyYAML 時，改用根目錄 `.venv` 的 python 重跑自己；沒有這個 `.venv` 就以 `2` 結束。
    `scripts/` 裡每個 script 都以 UTF-8 輸出，不必再設 `PYTHONIOENCODING`。
  - [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Skills 一節：`{skillGroupRoots}` 換成一張表，列出每個 skill group、它的根目錄與它的 skill 名稱；agent 查表找 skill，表裡沒有就看 `chores/<name>.md`，不再一個 group 一個 group 去讀。
    所以新增或刪除 skill 之後要再跑 `gen_config.py`，不然 `--check` 是 FAIL。
  - 產生的 `AGENTS.md` 不再有標題下面的 STE 紀錄與 Technical words；`gen_agents_md.py --ste FILE`（`gen_config.py` 也有這個參數）把含這些行的全文寫到 FILE，給 `check_ste.py` 檢查。
  - 每個 agency 都要有 `config.shared.yaml` 與 `workBranches`：`gen_config.py` 與 `gen_agents_md.py` 在根目錄沒有 `config.shared.yaml` 時以 `2` 結束；`gen_agents_md.py` 在 `config.yaml` 沒有 `workBranches`、或它沒列出 `workBranch` 時也以 `2` 結束。
    所以模板不再寫「If the root has a `config.shared.yaml`」與「If the `config.yaml` has `workBranches`」。
  - [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 改成 `config.shared.yaml` 的範本：只有 `{WORK_BRANCH}` 要手動換；`{gestaltRoot}`、`{wikiDir}`、`{wikiRootDir}`、`{workBranch}` 留著，由 `config.local.yaml` 給值。
    [forge-setup.md](references/forge-setup.md) 與中文版的第 2、5、8 步、「Change an Older Workspace」與「After a Change」跟著改；[follow-gestalt](../../chores/follow-gestalt.md) 改跑 `gen_config.py`。
  - Forge 要做：
    - 還沒有 `config.shared.yaml` 的：`git mv config.yaml config.shared.yaml`；每台電腦不同的值（路徑與 `workBranch`）改成 `{wikiDir}` 這樣的 placeholder，值寫進每台的 `config.local.yaml`；`.gitignore` 加 `/config.yaml` 與 `/config.local.yaml`。
    - `config.shared.yaml` 要有 `workBranches`，列出每個 clone 的 work branch。
    - 跑 `gen_config.py`，commit `config.shared.yaml`、`.gitignore` 與 `AGENTS.md`。
    - 原本對 `AGENTS.md` 跑 `check_ste.py` 的，改成對 `--ste` 寫出的檔跑。
      自己的 chore 或文件裡要求設 `PYTHONIOENCODING` 的地方可以拿掉。
- **每個 agency 都要有 `workBranch`；[AGENTS-tmp.md](templates/AGENTS-tmp.md) 加一節 Work Branch and Commits：在 `workBranch` 上工作，commit 訊息不加 `Co-Authored-By`，根目錄的 `.claude/settings.json` 讓 Claude Code 不加**（Task 112）：
  - 這些規則原本只在 SkillsGestalt 的 `AGENTS.shared.md`，現在每個 agency 的 `AGENTS.md` 都有。
  - [gen_agents_md.py](scripts/gen_agents_md.py)：`config.yaml` 沒有 `workBranch`，或有 `workBranches` 卻沒列出 `workBranch` 時，以 `2` 結束。
    所以沒有 `workBranch` 的 Forge，`gen_agents_md.py --check` 會從 PASS 變成結束碼 `2`。
  - [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 多了 `workBranches` 與 `workBranch: "{WORK_BRANCH}"`。
    [forge-setup.md](references/forge-setup.md) 與中文版：第 2 步換掉 `{WORK_BRANCH}`；第 4 步多寫 `.claude/settings.json`，第 8 步一起 commit。
  - Forge 要做：
    - 在每台電腦定義這個 clone 的 work branch。
      有 `config.shared.yaml` 的，在它寫 `workBranches`（列出每個 clone 的分支）與 `workBranch: "{workBranch}"`，在每台的 `config.local.yaml` 寫 `workBranch`；`config.yaml` 還在 git 的，先在 `config.yaml` 寫 `workBranch` 與 `workBranches`，之後照 2026-11-13 `gen_config.py` 那一筆改成每台自己的 `config.local.yaml`。
    - 在根目錄寫 `.claude/settings.json`，內容是 `{"attribution": {"commit": "", "pr": "", "sessionUrl": false}}`；已經有這個檔的話，把 `attribution` 併進去，不要蓋掉別的設定。
    - 跑 `gen_config.py`，commit `.claude/settings.json` 與 `AGENTS.md`；`AGENTS.shared.md` 裡同樣的規則可以拿掉。
- **[publish_snapshot.py](scripts/publish_snapshot.py) 讀 `config.yaml` 頂層的 `workBranch` 與 `workBranches`**（Task 111）：
  - `workBranch` 是這個 clone 的 work branch，`check` 與 `publish` 沒有 `--work` 時用它；`workBranches` 列出每個 clone 的 work branch。
  - 有 `workBranch` 時，`--work` 和它不同、它不在 `workBranches` 裡（有這份清單時），或 git 沒有 `branch.<workBranch>.pushRemote no_push`，都以 `2` 結束。
  - 沒有 `workBranch` 時和以前一樣，用目前 checkout 的分支。
  - Forge 要做：不必做。
    在多台電腦上發佈的 Forge 可以在 `config.shared.yaml` 寫 `workBranches` 與 `workBranch: "{workBranch}"`，在每台的 `config.local.yaml` 寫 `workBranch`，`AGENTS.shared.md` 說 work branch 是 `config.yaml` 的 `workBranch`。
- **`AGENTS-local.md` 改名為 `AGENTS.shared.md`，兩個 slot 改名為 `{AGENTS-shared}` 與 `{AGENTS-shared-top}`；`AGENTS-tmp.md` 加一節 File Names**（Task 110）：
  - 檔名的規則：`-tmp` 是 `common/templates/` 裡給許多 agency 用的模板，進 git；`.shared.` 只屬於這個 agency、各台電腦共用，進 git；`.local.` 只屬於這台電腦，不進 git，例如 `config.local.yaml`。
    `AGENTS-local.md` 的內容進 git，和 `.local.` 的意思衝突，所以改名。
  - [gen_agents_md.py](scripts/gen_agents_md.py) 讀 `AGENTS.shared.md`；只有 `AGENTS-local.md` 或 `CLAUDE-local.md` 時以 `2` 結束，印出 `git mv` 的指令；`AGENTS.shared.md` 裡還有一行 `{AGENTS-local}` 或 `{CLAUDE-local}` 時也以 `2` 結束。
  - [forge-setup.md](references/forge-setup.md) 與中文版的第 4、5 步改用新名稱。
  - Forge 要做：`git mv AGENTS-local.md AGENTS.shared.md`；裡面有一行 `{AGENTS-local}` 的話，改成 `{AGENTS-shared}`；跑 `gen_config.py`，commit `AGENTS.shared.md` 與 `AGENTS.md`；自己的 chore 與文件裡的 `AGENTS-local.md` 也跟著改。
- **`gen_config.py` 讀的共用設定檔從 `config-tmp.yaml` 改名為 `config.shared.yaml`**（Task 110）：下面那一筆已改用新名稱；快照 `8e9e9d1` 發佈時的名稱是 `config-tmp.yaml`。
  - Forge 要做：已經寫了 `config-tmp.yaml` 的 Forge，`git mv config-tmp.yaml config.shared.yaml`，再跑 `gen_config.py`；自己的 chore 與文件裡的 `config-tmp.yaml` 也跟著改。
    還沒寫的照下面那一筆做。
- **新的 [gen_config.py](scripts/gen_config.py)：用 `config.shared.yaml` 與 `config.local.yaml` 產生 `config.yaml`，再跑 `gen_agents_md.py`；`gen_agents_md.py` 不再受 CRLF 影響**（Task 108）：
  - `config.shared.yaml` 進 git，放共用的設定，這台的值寫成 `{name}`，例如 `wikiDir: "{home}/MyVault"`；`config.local.yaml` 不進 git，只放 `name: value`，例如 `home: D:/Work`。
  - script 把 `config.shared.yaml` 當文字代換，註解與順序原樣留在 `config.yaml`，第一行多一行註解說它是產生的；`{{name}}` 寫成 `{name}`；`#` 開頭的註解行不代換。
    [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 不用改就能當 `config.shared.yaml`，`config.local.yaml` 寫 `WIKI_DIR`、`WIKI_ROOT_DIR` 與 `GESTALT_ROOT`。
    `config.local.yaml` 沒有的名稱、結果不是正確的 YAML，都以 `2` 結束；沒用到的名稱只印出來。
  - `--check` 比對 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md`，什麼都不寫。
    沒有 `config.shared.yaml` 的 workspace，`config.yaml` 不動，只跑 `gen_agents_md.py`。
  - [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的指令改成 `gen_config.py`，也說有 `config.shared.yaml` 時不改 `config.yaml`。
  - `gen_agents_md.py` 讀檔時把 CRLF 換成 LF，`core.autocrlf=true` 的 clone 不再印出 `the template has 0 line(s) {AGENTS-local}, not 1`；只有換行不同的 `AGENTS.md`、`CLAUDE.md` 算 PASS。
  - Forge 要做：跑 `python {skillGroups.common}/scripts/gen_config.py`，commit 改了的 `AGENTS.md`。
    在多台電腦上、路徑不同的 Forge，可以把 `config.yaml` 改寫成 `config.shared.yaml`，寫這台的 `config.local.yaml`，確認產生的 `config.yaml` 除了第一行都和原本的一樣，再把 `config.yaml`、`config.local.yaml` 與 `AGENTS.md` 移出 git，並改自己的 clone、pull、publish chore。
- **check-skill 又修了 10 個缺陷，check 4 多了準則 4.7，準則 1.12 也比對粗體句與樹**：準則 4.7 判 `SKILL.md` 用了、卻沒有任何一行定義的名稱，包括兩個以上大寫開頭的字組成的名稱，與 [SKILL-tmp.md](templates/SKILL-tmp.md) 的 `# TERMINOLOGY` 給每個 skill 的 term；step 用到時是 issue，只有定義或 MUST FOLLOW 用到時是 recommendation。
  準則 1.12 要 README 的粗體句與 Files Each Step Uses 的樹一致；check 3 也拿 step 交給 reference 或 script 去做的主張與那個檔案比，3.2 比對每個 step 寫的東西，修法以 `description_chars` 為準；準則 4 的 term 使用要指所定義的東西；check 6 把 step 交給另一個 skill 的讀寫算成那個 step 的，6.3 把 Step 0 給、之後的 step 用到的值算成讀取。
  `scan_skill.py` 不再把 Python 字串裡跳脫過的反斜線當成 UNC 路徑，script 的註解裡也找 code span，code 裡的大小寫變體不再算成 term 的變體。
  Forge 要做的：下次以 check-skill 檢查 skill 時，4.7 與 1.12 可能多出 finding，例如 glossary 沒有定義 step 用到的 Working Dir 或 Run Number，或粗體句說某個 step 不執行 script、樹上卻有它執行的程式；照 finding 修。
- **check-skill 又修了 12 個缺陷，check 1 多了準則 1.17，check 2 也找 macOS 與 Linux 的絕對路徑**：準則 1.17 比對 `# TERMINOLOGY` 的每個 term 與 [SKILL-tmp.md](templates/SKILL-tmp.md) 的定義，意思不同就是 recommendation，只是用字不同不算。
  `scan_skill.py` 的絕對路徑也包括 `/Users/<name>`、`/home/<name>`、`/private/...`、`/Volumes/...`，以及爬進這些目錄的 `../` 路徑；標籤加了反引號的 term，例如 `run step N`，只在 inline code 裡比對；行數不再多算一行；`update_dashboard.py` 產生的 `vscode://file/` 連結只有一個斜線。
  準則 1.3 給 CONFIGURATION 裡的定義定為 recommendation；4.1 不再把一個 step 存的 `step_1.yaml` 算成 literal；6.2 說雙邊框由 gen-rsdc-skill 定義，並照 DFD.md 的 Query 例子說明：資料繼續進入 record 的箭頭是藍色，中途經過旗形也一樣，停在 step 或只控制 step 的是黑色。
  Forge 要做的：下次以 check-skill 檢查 skill 時，1.17 與 2.5、2.7 可能多出 finding，照 finding 修；不用改什麼別的。

### 2026-11-12

- **新的 skill `clean-checkpoints` 與 chore `clean-checkpoints`：`checkpoints\` 超過門檻時，列出舊的項目，使用者確認後送到資源回收筒**（Task 103）：
  - 項目是 `checkpoints\{skill}\` 底下的每一個資料夾或檔案；它最新的檔案超過保留天數，才列為可以清。
  - 一定保留：`keep` 裡的 skill 資料夾、`checkpoints\chores\`，以及名稱或名稱裡 7 位以上的數字出現在 ⬜／🔄 task 檔裡的項目（task 由 `taskSummary` 與 `tasksDir` 找）。
  - 設定在根目錄 `config.yaml` 的 `cleanCheckpoints`：`maxSizeGB`（門檻，預設 10）、`keepDays`（保留天數，預設 60）、`keep`（預設沒有）；範例在 [config.shared.yaml](../../config.shared.yaml)。
  - Forge 要做：
    - 在 `config.yaml` 加 `cleanCheckpoints`，把別的 skill 還會讀的 `checkpoints\` 資料夾寫進 `keep`；然後跑 `gen_agents_md.py`。
    - 要做這個 chore 的話，照 [chore-rules.md](rules/chore-rules.md) 的「A Chore of a Different Agency」在摘要表加一列 `clean-checkpoints`。
    - 試跑 `python {skillGroups.common}/skills/clean-checkpoints/scripts/clean_checkpoints.py list --run <yymmdd>.<N>`，看 `temp\clean-checkpoints\<yymmdd>.<N>\items.yaml` 的清單是否正確；這個指令不移任何東西。
- **check-skill 的 check 5 也讀 skill 根目錄裡的 script，與 step 執行的 skill group 共用 script**：以前 check 5 只讀 `<skill>\scripts\` 底下的 script，所以放在 skill 根目錄的 script（例如 imp-home 的 `setup_target.py`），與放在 skill group 的 `scripts\`、由幾個 skill 共用的 script（例如 InvestForge 的 `.claude\scripts\plan_checklist.py`），5.1 到 5.8 都沒有判過。
  現在 check 5 讀 step 執行的每一支 script：`scripts\` 底下的、直接放在 skill directory 裡的，與 skill group 的 `scripts\` 裡的；改的是 check-skill 的 SKILL.md 的 Step 3，與 README 的 Dataflow 和 Files Each Step Uses。
  Forge 要做的：下次以 check-skill 檢查 skill 時，這些 script 第一次被 check 5 判，可能多出 finding，check 5 會從 PASS 變成有 issue；照 finding 修，例如共用 script 把選項給的相對路徑當成相對於目前的目錄（5.8）。
- **check-skill 的準則 5.8 也管選項給的輸入路徑，並分出 recommendation**：skill 說某個路徑相對於 workspace 根目錄、step 執行的 script 卻從目前的目錄取得它時，不只 `--out`，選項給的任何路徑都算，讀的、寫的都算，例如 `--report`、`--checkpoint`、`--app-dir`。
  寫到錯的地方，或沒有任何提示就讀到不是 skill 要的檔案，是 issue；script 在讀寫任何東西之前就報錯停下，是 recommendation。
  gen-imp-app 的 `check_owner_skill.py` 照這條改了：相對的 `--skill-dir` 與 `--app-dir` 也從 workspace 根目錄算起，跟 `--out` 一樣。
  Forge 要做的：自己的 script 從目前的目錄讀取 skill 說相對於根目錄的路徑時，check-skill 的 5.8 會報 issue 或 recommendation；改成從 workspace 根目錄算起。
- **`common` 的 skill 以 `{python}`，也就是 workspace 根目錄 `.venv` 的 Python，執行 script；[requirements.txt](requirements.txt) 補上 `click`**：check-skill、chinese、compile-skill、gen-skill、gen-rsdc-skill、gen-rsdc-app、gen-imp-app、imp-app、imp-home、check-md-deps、check-wiki-doc 與 ask-note 的 Step 0 改用 [SKILL-tmp.md](templates/SKILL-tmp.md) 的 `{python}` 寫法，step 執行的指令都以 `{python}` 開頭，不再用新的 shell 裡找不到的 `python`；不跑 script 的 write-topic 拿掉了那一行。
  workspace 根目錄沒有 `.venv` 時，這些 skill 在 Step 0 就停下來，請使用者照 [forge-setup.md](references/forge-setup.md) 第 3 步建立。
  gen-rsdc-skill 寫出的 skill 也以 `{python} <program>` 執行程式；imp-app 檢查 `python3 --version` 或 `python --version` 有回應即可。
  compile-skill 編譯出來的 script 用 `click`，以前 requirements.txt 沒有列，現在列了 `click==8.4.2`。
  Forge 要做的：根目錄要有 `.venv`，並在其中重新執行 `{python} -m pip install -r {skillGroups.common}/requirements.txt`，讓 `click` 也裝上；自己的 skill 若寫「Run `.venv` first」後直接用 `python`，照 SKILL-tmp.md 的 `{python}` 寫法改，check-skill 的 5.5 會報這種寫法。
- **check-skill 修了自己的 10 個缺陷，check 1 多了準則 1.16，check 5 也判 reference 給 agent 執行的指令**：`scan_skill.py` 把複數形與只差字首大小寫的寫法算成用了那個 term，只把定義開頭的檔名當成 term 指的檔案，列出它不進去的目錄，把粗體名稱或 code span 後面的 `Step N` 當成那份文件的 step 而不算 forward reference，並到 skill group 的 `scripts\` 找 step 指名的 script。
  準則 1.16 判 `leftovers` 裡的失效連結、找不到的 script 與沒有 step 指名的 script；4.3 不再把字首大小寫不同與複數算成變體；6.3 的缺口不包括 step 讀回自己寫的東西，也不包括只在對話中顯示的東西；1.8 給的指令改成 `{python} {skillGroups.common}/scripts/placeholders.py convert <file>`。
  Forge 要做的：下次以 check-skill 檢查 skill 時，1.16 與 check 5 讀到的 reference 指令可能多出 finding，照 finding 修；4.3 原本只因字首大小寫報的 item 不會再出現。

### 2026-11-10

- **`publish_snapshot.py` 可以由根目錄 `config.yaml` 的 `publish:` 設定，Forge 也能照 publish-gestalt、pull-gestalt 的做法發佈快照**（`3bd738f`）：
  - `publish:` 可以改的值有：快照標題的第一個字 `name`、restart commit 寫的 chore 名稱 `chore`、本機的快照分支 `branch`、`remote`、`remoteBranch`、快照拿掉的路徑 `excluded`、不該在 tree 裡的路徑 `privatePaths`（regular expression）、要做的掃描 `scans`（`email`、`privateIP`、`ado`、`home`、`token`、`keyword` 選幾個）、關鍵字檔 `keywords`，以及多允許的 email 網域 `emailAllowed`。
    範例在 [config.shared.yaml](../../config.shared.yaml)。
  - 沒寫的 key 用 SkillsGestalt 的值；沒有 `publish:` 時，`check` 與 `incoming` 的輸出和改之前一樣。
    不認得的 key、值的形式不對、同一個 key 寫兩次，都以 `2` 結束。
  - `scans` 沒有 `keyword` 時，不需要關鍵字檔。
    有 `publish:` 時，email 掃描只放過快照自己的 `identity`，不放過 SkillsGestalt 的 `IDENTITY`。
  - 根目錄是 `--workspace`，或從目前的目錄往上、最近一個 `config.yaml` 有 `skillGroups` 的目錄，不再從 script 自己的位置找（2026-11-09 那一筆的例外沒有了）。
  - `check` 與 `publish` 多了 `--orphan`：遠端分支已有自己的歷史（不是一串快照）時，第一次發佈用它，快照沒有 parent，push 用 `--force-with-lease` 換掉那段歷史；遠端在上次 fetch 之後變了，push 會被拒絕。
  - push 失敗時，本機的快照分支移回原位，工作分支不變，以 `2` 結束；以前快照分支會留在沒推出去的快照上。
  - token 掃描的 `sk-` 只算在字的開頭，`task-note-description` 不再是 finding。
  - publish-gestalt、pull-gestalt 仍是 Private：它們發佈到 SkillsGestalt 自己的 GitHub repo，並用 `gh` 確認。
  Forge 要做的：要像 SkillsGestalt 一樣發佈快照的 Forge，在根目錄的 `config.yaml` 寫 `publish:` 與 `identity:`，照 publish-gestalt、pull-gestalt 寫自己的 chore（確認的步驟用自己的 remote，不用 `gh`）；遠端分支已有歷史時，第一次發佈加 `--orphan`。
  不發佈快照的 Forge 不必做。

### 2026-11-09

- **asd-ste 的 review server 與 imp-home 的 `test_hub.js` 也從目前的目錄找 workspace 的根目錄**（接續 `8eae02d`）：兩支都多了 `--workspace`；除了只在 SkillsGestalt 執行的 `publish_snapshot.py`，`common` 裡已經沒有從 script 自己的位置找根目錄的 script。
  review server 的設計不變：port 8790 上只跑一個，服務啟動它的 workspace 的 `checkpoints\asd-ste\`；探測不分辨 workspace，所以另一個 workspace 啟動的 review server 占著 8790 時，探測照樣以 0 結束，連結連到的是那個 workspace 的執行（[ReviewPage-RSDC.md](skills/asd-ste/references/ReviewPage-RSDC.md) 4.6）。
  ReviewPage-RSDC.md 多了 Workspace root 一詞，asd-ste 的 README 重記 run-data-rules.md。
  Forge 要做的：要在 Forge 審核 asd-ste 的 draft 時，先看 8790 上的 review server 服務哪個 workspace：`--probe` 會印出它的 review root；是 SkillsGestalt 的，就用 `/healthz` 給的 pid 停掉它，Step 6 會為 Forge 啟動一個。

### 2026-11-08

- **task 改成八章：`1. 背景` 後面多了 `2. 結論`，`2. 現況` 改名為 `3. 過程`**：[task-rules.md](rules/task-rules.md) 的章依序是 `1. 背景`、`2. 結論`、`3. 過程`、`4. 要做的`、`5. 驗證`、`6. 與其他 task 的關係`、`7. 知識`、`8. 日誌`。
  `2. 結論` 用簡短的項目寫 task 做了什麼、每一部分的結果、改了什麼、還留下哪些問題，並指出細節在 `3. 過程` 的哪一節；還沒有結果時寫 `—`；能用表格呈現的部分（例如每一次執行、改動與問題）都用表格。
  `check_tasks.py` 對七章的 task 報 FAIL；[forge-setup.md](references/forge-setup.md) 的 Task 1 範本也改成八章。
  Forge 要做：每個 task 檔在 `## 2. 現況` 前插入 `## 2. 結論`（內容 `—`），`## 2. 現況` 改成 `## 3. 過程`，後面各章的編號加 1；`3. 過程` 裡的 `### 2.N` 改成 `### 3.N`，其他章裡帶章號的 `###` 也一樣加 1。
  日誌以外，指向這些節或章的引用（例如 `2.8`、`3. 要做的`）跟著改；日誌是當天的紀錄，不改；講 chore 的章（例如 chore 的 `4. 驗證`）與講舊格式歷史的句子也不改。
  自己的 skill、chore 若寫了 task 的章名或章號（例如 `## 7. 日誌`），也要改。
  SkillsGestalt 自己的 127 個 task 已改好。

### 2026-11-07

- **script 的根目錄是 skill 執行所在的 workspace，不從 script 自己的位置找**：Forge 就地讀取 `common`，所以從 script 自己的檔案往上找 `config.yaml` 的 script，在 Forge 執行時找到的是 SkillsGestalt 的根目錄、`skillGroups`、`wikiDir` 與 `checkpoints\`。
  現在根目錄是指令選項指定的目錄，否則是從目前的目錄往上、最近一個 `config.yaml` 有 `skillGroups` 的目錄；skill 自己的 config 仍在 skill 的檔案旁邊找。
  照這個找法改的有：imp-app 的 `resolve_session.py`、`run_tests.py`、`deploy_app.py`（`--workspace`，`1acb108`），gen-imp-app 的 `resolve_session.py`、`check_owner_skill.py`（`--workspace`，resolver 的 JSON 多了 `workspace`），asd-ste 的 `save_step.py`（`--root`）與 `draft.py`（`runs --workspace`），check-skill 的 `scan_skill.py`（`--config`）與 `update_dashboard.py`（`--workspace`），imp-home 的 `setup_target.py`（`--root`）。
  [run-data-rules.md](rules/run-data-rules.md) 把這條寫成一條規則；check-skill 的準則 5.8 改名為 Paths that follow the current directory or the script's location，從 `__file__` 或 `__dirname` 往上找 `config.yaml` 的 script 也報 issue。
  asd-ste 的 `review_server.js` 與 imp-home 的 `test_hub.js` 還是從自己的位置找根目錄，還沒改；asd-ste 的 README 因此還沒重記 run-data-rules.md。
  Forge 要做的：從 Forge 的根目錄或其下的目錄執行 skill；自己的 script 若從 `__file__` 或 `__dirname` 找 workspace 的 `config.yaml`（例如 `Path(__file__).parents[4]`），改成上面的找法，check-skill 的 5.8 會對它報 issue；引用 run-data-rules.md 的 README 報 CHANGED，讀過新規則後以 `depends_on.py record --target` 重記。
- **連到別的 vault 的 topic 用 Obsidian URI，`check_tasks.py` 也檢查這種連結**（`4b6946b`）：[task-rules.md](rules/task-rules.md) 說，`6. 知識` 的項目寫進 topic 之後，topic 在 task 檔所在的 vault 時用 wikilink，在別的 vault 時用 `[<Title>](obsidian://open?vault=<vault>&file=<path>)`，空格寫成 `%20`；vault 是從檔案往上最近一個含有 `.obsidian` 目錄的目錄，`write-topic` 的 topic 在 `wikiDir` 這個 vault。
  新 topic 的標題不用 `#`、`^`、`[`、`]`、`|`，因為 Obsidian 的連結找不到檔名含有這些字元的檔案。
  [check_tasks.py](scripts/check_tasks.py) 的檢查 10 從 Obsidian 的 vault 清單（Obsidian 設定目錄裡的 `obsidian.json`，或 `--obsidian-config` 指定的檔）依名稱或 id 找 vault；`file=` 的路徑不在那個 vault、vault 不在清單裡、清單讀不到，或連結裡留著空格，都判 FAIL；`obsidian://search` 這類別的動作不檢查。
  Forge 要做的：task 檔裡連到別的 vault 的 topic 的 wikilink（檢查 10 本來就判 FAIL）改成上面的 URI；`obsidian://open` 連結的 vault 不在這台機器的 Obsidian vault 清單裡，或 topic 改了名，檢查 10 會從 PASS 變成 FAIL，照它列出的連結修正。
  InvestForge 現有的 task 檔用的就是這種 URI，檢查 10 通過。

### 2026-11-06

- **Working Dir**（Task 100.12）：[run-data-rules.md](rules/run-data-rules.md) 把 Temp Dir 與 Checkpoint Dir 定為兩種 Working Dir；一次執行所有的 working data（step 檔、資料檔、暫存檔）都放在它唯一的 Working Dir，由寫 skill 的人二選一。
  [SKILL-tmp.md](templates/SKILL-tmp.md) 的 CONFIGURATION 列兩行 Working Dir、只留一行，CONFIGURATION 之後都寫 Working Dir，新增 `{WORKING_DIR}` placeholder；gen-skill 問要用哪一種；check-skill 的準則 1.15 要求只有一個 Working Dir，準則 5.7 檢查 working data 都在 Working Dir 裡。
  imp-home 的 `test_hub.js --run` 改寫到 `checkpoints\imp-home\{yymmdd}.{N}\test-hub\`。
  Forge 要做的：自己的 skill 若同時有 Temp Dir 與 Checkpoint Dir，併成一個；CONFIGURATION 那行改成 `- **Working Dir** — the Checkpoint Dir, ...`（或 the Temp Dir），之後的 Checkpoint Dir／Temp Dir 改成 Working Dir；check-skill 會對兩個 Working Dir 報 issue，對其餘舊寫法報 recommendation。
- **Scratch files 改成 Temp Dir**（Task 100.11）：[run-data-rules.md](rules/run-data-rules.md) 把一次執行的暫存檔放進 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，結構和 Checkpoint Dir 一樣，檔名不必以 skill 名開頭，skill 不移除它；step 執行的 script 由 step 傳入 Run Number。
  [SKILL-tmp.md](templates/SKILL-tmp.md) 的 Glossary 與 CONFIGURATION 把 Scratch file(s) 換成 Temp Dir。
  check-skill 的 `scan_skill.py` 改用 `--run-number`，不再有 `--out`，facts file 是 Temp Dir 裡的 `facts.yaml`；準則 5.7 檢查 Temp Dir 的規則。
  imp-home 的 `test_hub.js` 加上 `--run`。
  [tw-keep-english.md](references/tw-keep-english.md) 換成 261106 版，加上 working data，中文版不再寫「執行時的工作資料」。
  Forge 要做的：自己的 skill 把 `temp\{skill}-*` 的暫存檔改放進 Temp Dir，拿掉以完整名稱移除暫存檔的步驟；中文版的「工作資料」改成 working data；做 keep-english chore；check-skill 可能對還在舊位置的暫存檔報 recommendation。
- **CONFIGURATION 先列輸入與工具**（Task 100.8）：[SKILL-tmp.md](templates/SKILL-tmp.md) 的 CONFIGURATION 依序是「The inputs and tools」、「The working data of a run」、「The last outputs」；gen-skill 照它寫，check-skill 的準則 1.3 檢查組的順序。
  Forge 要做的：自己的 skill 把讀取的檔、執行的 script 與用到的程式列在第一組；check-skill 可能對放錯組的行報 recommendation。
- **Process record 改名為 Run record，22 個 skill 的 CONFIGURATION 分成兩類**（Task 100.7）：run-data-rules 的「The Data of the Process」改成「The Working Data of a Run」；`database\skill-runs\` 的檔改稱 run record，script 輸出的欄位改成 `run_record`、`runRecord`；MD report 的表頭欄是 `Run record`。
  Forge 要做的：自己的 skill 與文件照新名稱改；讀 `resolve_session.py` 或 `save_step.py` 輸出的地方，欄位名改成 `runRecord` 或 `run_record`。
- **CONFIGURATION 照兩類分組，MD report 的 Checkpoint 欄改名為 Process record**（Task 100.7）：[SKILL-tmp.md](templates/SKILL-tmp.md) 的 CONFIGURATION 分成過程產生的資料（Scratch files、Checkpoint Dir）與最後的輸出（Process record、Handoff file、MD report），TERMINOLOGY 加上 Scratch file 與 Handoff file；[report-md-rules.md](rules/report-md-rules.md) 的表頭欄 `Checkpoint` 改成 `Process record`，placeholder 改成 `{PROCESS_RECORD_PATH}`。
  Forge 要做的：自己的 skill 寫 MD report 時，表頭用 `Process record` 欄；引用 SKILL-tmp.md 的 README 會顯示 CHANGED。
- **其餘 9 個 skill 也寫 process record**（Task 100.6）：add-tags、add-tags-note、ask-note、check-wiki-doc、chinese、del-tags、write-note、write-note-new-files、write-note-tags；現在 `common` 的每個 skill 都寫 process record。
  check-wiki-doc 讀的設定名稱從 `wikiRootDir` 改成 config.yaml 實際有的 `wikiDir`。
  Forge 要做的：沒有；第一次 run 時建立 `database\skill-runs\`。
- **13 個 skill 照 run-data-rules 改，兩個舊規則檔刪掉**（Task 100.4）：asd-ste、check-md-deps、check-skill、compile-skill、gen-imp-app、gen-rsdc-app、gen-rsdc-skill、gen-skill、imp-app、imp-home、reformat-md、set-tag-status、write-topic。
  - 每個 skill 都寫 process record；有 checkpoint 的改成 `checkpoints\{skill}\{yymmdd}.{N}\` 的 step 檔；script 的根目錄從 `config.yaml` 找，不跟著目前目錄。
  - gen-rsdc-app 交回的結果寫進 `handoff\gen-rsdc-app\`，gen-imp-app 的 prompt log 寫進 `handoff\gen-imp-app\`；imp-app 與 gen-imp-app 從 handoff 檔讀。
  - run-data-rules.md 加一條例外：不可以找到 workspace 檔案的測試，可以用系統的暫存目錄（compile-skill 的驗證試跑）。
  - scratch-rules.md、report-yaml-rules.md 與中文版刪掉。
  Forge 要做的：引用這兩個舊檔的檔改連 [run-data-rules.md](rules/run-data-rules.md)；舊格式的 Checkpoint Dir（例如 `checkpoints\asd-ste\{parent}-{name}\`）不會再被讀到，要留的資料自己搬；`database\skill-runs\` 與 `handoff\` 第一次 run 時建立。
- **範本、gen-skill 與 check-skill 照 run-data-rules 改**（Task 100.3）：
  - [SKILL-tmp.md](templates/SKILL-tmp.md)：Glossary 加上 Run Number、Step file 與 Process record，拿掉 YAML checkpoint；Checkpoint Dir 是 `checkpoints\{SKILL_NAME}\{yymmdd}.{N}\`；Step 0 取得 Run Number 並寫出 process record；每一步保存 `step_N.yaml`，再把自己加進 process record；`{CHECKPOINT_DIR_NAME}` 拿掉。
  - [README-tmp.md](templates/README-tmp.md)：header quote 與依賴樹改連 run-data-rules.md；Dataflow 畫 step 檔，不畫 process record。
  - gen-skill 的 Step 1 改問 MD report 與 step 檔；每個 skill 都寫 process record。
  - check-skill 加上 5.7（用系統的暫存目錄）與 5.8（路徑跟著目前目錄）兩項。
  Forge 要做的：用 gen-skill 寫新的 skill 時照新範本；已有的 skill 照 Task 100.4 的做法改，check-skill 的 5.7 與 5.8 可能報出新的 issue；引用 SKILL-tmp.md 或 README-tmp.md 的 README 會顯示 CHANGED。
- **run-data-rules.md 取代 scratch-rules.md 與 report-yaml-rules.md**（Task 100.2）：[run-data-rules.md](rules/run-data-rules.md) 把 run 寫的資料分成兩類。
  - 過程產生的資料：`temp\` 的暫存檔，script 的暫存檔也放這裡，不用系統的暫存目錄；`checkpoints\{skill}\{yymmdd}.{N}\` 的 `step_{N}.yaml`。
  - 最後的輸出：`database\skill-runs\{skill}\{yymmdd}.{N}.yaml` 的 process record（每一步的時間與 model）、`handoff\{skill}\{yymmdd}.{N}.md`、`database\`，以及 vault 的 MD report。
  [report-md-rules.md](rules/report-md-rules.md) 的 Checkpoint 欄改成 process record 的路徑；兩個舊檔只剩一句指向新檔；`.gitignore` 加上 `handoff/`。
  Forge 要做的：`.gitignore` 加上 `handoff/`；範本與 skill 照新規則改的部分在 Task 100.3 與 100.4，做完會再加一筆。
- **6 個很少用的 skill 搬到 `skill-groups/archived/skills/`**（Task 100.1）：report-logs、report-week、report-skills、notify-week、synch-two-mds 從 `common` 搬走，eli5 從 `external` 搬走；`skill-groups/archived/` 不在 `skillGroups` 裡，裡面的 skill 不能執行。
  [publish_snapshot.py](scripts/publish_snapshot.py) 發佈時也排除 `skill-groups/archived/`。
  Forge 要做的：用到這幾個 skill 的 Forge，把它們從自己的 skill 清單、workspace 檔或文件裡拿掉；InvestForge 的 `InvestForge.code-workspace` 仍列著 `skill-groups/external/skills`，這個目錄現在沒有 skill。
  add-tags 與 del-tags 仍會改 `{wikiDir}\report-logs\` 裡舊的報告，report-logs 不再產生新的報告。

### 2026-11-02

- **AGENTS.md 寫明怎麼找 skill，並列出 skill group 的根目錄**（Task 97.1）：[AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Skills 一節說明 `/<name>` 的 `<name>` 是 skill、後面是參數；只在每個 skill group 的根目錄找 `skills/<name>/SKILL.md`，不搜尋 repository，找不到就告訴使用者。
  [gen_agents_md.py](scripts/gen_agents_md.py) 把範本的 `{skillGroupRoots}` 換成 `config.yaml` 的 `skillGroups` 清單；Chores 一節改成只在找或做 chore 時先讀摘要表，說出 skill 名稱的請求不是 chore。
  VS Code 的 Copilot harness 仍會先查自己的 skill 清單再搜尋，所以 Skills 一節再寫明：這些 skill 不在 agent 的清單裡，依序讀每個根目錄的 `skills/<name>/SKILL.md`，不用檔案搜尋、glob 或文字搜尋。
  Copilot harness 改了寫法仍先搜尋，找不到 workspace 外的 skill；在 Forge 請用 VS Code 的 Local harness 或 Claude Code，`chat.agentSkillsLocations` 照舊。
  Forge 要做：執行 `{python} {skillGroups.common}/scripts/gen_agents_md.py`，commit AGENTS.md。
- **skill 只寫動作，不寫只有某個 agent 才有的工具名稱**（Task 97.3）：[skill-writing.md](rules/skill-writing.md) 多一條規則；check-skill 的 check 5 多了 criterion 5.6 Agent-specific tool names，找到時是 issue；check-skill 自己的 check picker 不再寫 `vscode_askQuestions`。
  Forge 要做：對自己的每個 skill 執行 `/check-skill <name> 5.6`，把 step 裡的工具名稱（例如 `vscode_askQuestions`、`AskUserQuestion`）改成動作，例如「問使用者一題多選題」；依賴 skill-writing.md 的檔報 CHANGED，讀過新規則後以 `depends_on.py record --target` 重記。
- **規則改寫在 AGENTS.md；CLAUDE.md 只有 `@AGENTS.md`**（Task 97.2）：`CLAUDE-tmp.md` 改名為 [AGENTS-tmp.md](templates/AGENTS-tmp.md)，`gen_claude_md.py` 改名為 [gen_agents_md.py](scripts/gen_agents_md.py)；script 寫出 AGENTS.md，另寫一行 `@AGENTS.md` 的 CLAUDE.md，`--check` 比對兩個檔。
  agency 自己的部分改名為 `AGENTS-local.md`，裡面的 `{CLAUDE-local}` 改成 `{AGENTS-local}`；只有 `CLAUDE-local.md` 時，script 停下並說明。
  `skills/CLAUDE.md`（改 skill 前先讀 README）刪掉，內容搬進範本的 `## Skills`。
  Forge 要做：`git mv CLAUDE-local.md AGENTS-local.md`，把裡面的 `{CLAUDE-local}` 改成 `{AGENTS-local}`；執行 `{python} {skillGroups.common}/scripts/gen_agents_md.py`，commit AGENTS-local.md、AGENTS.md 與 CLAUDE.md；自己的檔與 chore 裡的 `gen_claude_md.py` 改成 `gen_agents_md.py`。
- **`.github` 改名為 `skill-groups`；CLAUDE.md 多了 Skills 一節**（Task 97.7）：SkillsGestalt 的 skill group 在 `skill-groups/common` 與 `skill-groups/external`，舊的 `.github/` 路徑都已改掉。
  CLAUDE-tmp.md 多了 `## Skills`：skill 在 `<skill group 的根目錄>/skills/<name>/SKILL.md`，要執行 skill 時讀它，照它的步驟做。
  check-skill 的 `scan_skill.py` 把 `skill-groups/` 與 `.github/` 開頭的路徑都當成寫死的路徑。
  Forge 要做：`config.yaml` 的 `skillGroups.common` 改成 `<SkillsGestalt>/skill-groups/common`，執行一次 `gen_claude_md.py`；VS Code workspace 檔的 `chat.agentSkillsLocations` 也改成新的路徑；自己的檔裡指向 SkillsGestalt `.github/` 的路徑跟著改。
  改之前，Forge 找不到 common 的 skill、規則與 script。
- **Forge 必須有 `.venv`**（Task 96）：forge-setup.md 的「Make a Forge」多了第 3 步，原本的第 3 到 7 步變成第 4 到 8 步；套件清單是新的 [requirements.txt](requirements.txt)。
  SKILL-tmp.md 的 Step 0 要求 `.venv`，以 `{python}`（`.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`）執行每個 script，沒有 `.venv` 就停下；asd-ste 已照著改。
  Forge 要做：照 forge-setup.md 第 3 步在根目錄建 `.venv`，或在已有的 `.venv` 加裝 `{skillGroups.common}/requirements.txt`；`.gitignore` 要有 `.venv/`。
- **STE 不查標題的字；ste-custom.md 多 8 個字**（Task 41.1）：`check_ste.py` 不再問標題的字，清冊的標題字 `[TODO]`、檢查的「標題裡字典沒收的字」`[WARN]`，以及 findings key `heading_words_to_decide`、`heading_words_not_in_dictionary` 都拿掉，asd-ste 的 Step 1 也不再存 `heading_words`。
  ste-custom.md 把 activity、event、partial、process、request、route、stage 與 variable 當名詞核准；DFD.md、RSDC-Standard.md、tw-keep-english.md、report-yaml-rules.md 與 scratch-rules.md 的 `Technical words:` 拿掉這些字，內文沒變。
  Forge 要做：照 ste-custom.md 跑一次 `draft.py recheck`，commit 它記下的紀錄；自己的 STE 檔，`Technical words:` 裡和 ste-custom.md 意思相同的這 8 個字拿掉；引用 DFD.md、RSDC-Standard.md、report-yaml-rules.md 或 scratch-rules.md 的文件報 CHANGED，以 `depends_on.py record --target` 重記。

### 2026-10-31

- **task 多了「取消」狀態與 `6. 知識` 章**（`00e333e`）：Status 可以是 `取消`，圖示 ⊘；task 檔固定七章，`5. 與其他 task 的關係` 之後是 `6. 知識`，日誌改為 `7. 日誌`。
  `check_tasks.py` 對只有六章的 task 報 FAIL。
  Forge 要做：每個 task 檔在 `## 6. 日誌` 前插入 `## 6. 知識`（內容 `—`），並把 `## 6. 日誌` 改成 `## 7. 日誌`；摘要表的圖例加上 `⊘ 取消`。
  SkillsGestalt 自己的 108 個 task 已改好。
- **新的 chore follow-gestalt**（Task 88.3）：Forge 以它處理本檔的條目。
  Forge 要做：在 `dashboard/chore-summary.md` 加一列文字的 `follow-gestalt`，Title 與何時要做照 SkillsGestalt 的 `chores/follow-gestalt.md`；`config.yaml` 要有 `agencies.SkillsGestalt`。

### 2026-10-30

- **chore 不放自己的程式；private chore**（`1f0b0a8`）：chore 檔裡每個執行檔案的指令，路徑都要寫成 `{skillGroups.X}/…`；別的 agency 的 private chore 不能做。
  Forge 要做：自己的 chore 若有指令寫實際路徑或本 repo 的程式，改成 `{skillGroups.X}/…`，程式搬進 skill group；摘要表不能有 `publish-github`。
- **沒有 `chores/` 也可以**（`78c4dc1`）：只做別的 agency 的 chore 時，`check_chores.py` 把不存在的 `chores/` 當成空的。
  Forge 要做：不必放空的 `chores/`。
- **chore 改用名稱，執行紀錄搬到摘要表**（`3a1fd0c`）：chore 檔是 `chores/<name>.md`，名稱在所有 agency 裡只有一個；chore 檔只放定義；執行紀錄寫在自己的 `dashboard/chore-summary.md` 的 `## 執行紀錄`；別的 agency 的 chore 寫成文字的名稱，由 `config.yaml` 的 `agencies` 找到定義；checkpoints 放在 `checkpoints/chores/<name>`；commit 前綴 `chore <name>: `。
  取代同一天的使用檔做法（`3d23308`、`6af3dbd`）。
  Forge 要做：照 [forge-setup.md](references/forge-setup.md) 的 Change an Older Workspace 改；`config.yaml` 加 `agencies`；和 SkillsGestalt 做同樣工作的 chore 刪掉自己的檔，改成文字的一列。
  InvestForge 已在 Task 15 @ InvestForge 做完。
- **`keepEnglishChore`**（`19b96b6`、`d29a546`）：CLAUDE.md 的 keep-English chore 由 `config.yaml` 的 `keepEnglishChore` 填入，值是 chore 的名稱。
  Forge 要做：`config.yaml` 加 `keepEnglishChore`，再執行一次 `gen_claude_md.py`。
- **CLAUDE.md 由模板產生**（`2815afe`、`e9ed765`）：CLAUDE.md 由 [CLAUDE-tmp.md](templates/AGENTS-tmp.md) 與 agency 根目錄的 `CLAUDE-local.md` 經 `gen_claude_md.py` 產生；`CLAUDE-local.md` 裡一行 `{CLAUDE-local}` 把它分成放在開頭與結尾的兩段；連到 common 的連結是相對路徑。
  取代同一天的 `agency-rules.md` 與 `check_claude_md.py`（`e50a302`、`188afa9`），兩者已刪。
  Forge 要做：把只有自己的規則搬到 `CLAUDE-local.md`，執行 `gen_claude_md.py`，不再手改 CLAUDE.md。
