# CHANGES

SkillsGestalt 的 `common` skill group 裡，會影響 Forge 的改動。
「會影響」是指：Forge 必須做點什麼，或它的檢查會從 PASS 變成 FAIL；只改措辭、不改做法的改動不記。
每一筆寫明改了什麼、commit，以及 Forge 要做什麼；新的日期在前。
Forge 以 chore [follow-gestalt](../../chores/follow-gestalt.md) 處理這裡的條目：它的執行紀錄記下處理到哪一筆，比那一筆新的就該做了。

### 2026-11-20

- **表 2 保留完成或取消的 task 兩天**（Task 155）：[task-rules.md](rules/task-rules.md) 規定，task 完成或取消時，從表 1 拿掉它的列，在表 2 把它的列移到它的子表最後；它的日誌最後一天與下一天過了之後，改摘要表時拿掉這一列。那個主題的子表不在時重新建；尚未完成的 task 的 sub task 仍然放在那個 task 的正下方。
  [check_tasks.py](scripts/check_tasks.py) 的第 18 項接受子表最後的 ✅ 與 ⊘ 列，順序照表 3；超過兩天的列只給 WARN，不給 FAIL。
  Forge 要做的：沒有要改的檔，現在的摘要表照樣 PASS；之後完成或取消一個 task 時，照新的規則把它的列留在表 2 兩天；自己的檔若記錄了 task-rules.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

### 2026-11-19

- **task 檔的清單改用 ⬜、🔄、✅ 與 ⊘，不用 `[ ]` 與 `[x]`**（Task 154）：Obsidian 把清單開頭的 `[ ]`、`[x]` 畫成方框，完成的項目還畫上刪除線。
  [task-rules.md](rules/task-rules.md) 與中文版規定「4. 要做的」每項寫成 `- ⬜ Step N - <work>`，做到一半 🔄、完成 ✅、取消 ⊘ 並寫原因；「3. 規劃」的「要收集的資料」與「要問使用者的問題」也用這四個圖示。
  [Task-tmp.md](templates/Task-tmp.md) 的三處清單改成 `- ⬜`；[check_tasks.py](scripts/check_tasks.py) 新增第 22 項檢查，task 檔有清單項目以 `[ ]` 或 `[x]` 開頭就 FAIL，fenced block、inline code 與行中的不算。
  新的 [replace_task_boxes.py](scripts/replace_task_boxes.py) 把清單開頭的 `[x]` 換成 ✅、`[ ]` 換成 ⬜，其餘不動，最後列出完成或取消的 task 裡剩下的 ⬜。
  Forge 要做的：跑 `replace_task_boxes.py --tasks-dir <自己的 tasks>`，換掉自己 task 檔的方框，否則 `check_tasks.py` 會 FAIL；它列出的 ⬜，不會再做的改成 ⊘ 並寫原因；不是清單方框、只是寫法相同的項目（例如 asd-ste 的 review status `[ ]` 待審），先改成 inline code 再跑；自己的檔若記錄了 task-rules.md 或 Task-tmp.md，`depends_on.py check` 會報出 CHANGED，讀過改動後以 `depends_on.py record` 重記。

- **`check_tasks.py` 與 `check_chores.py` 一定要給 `--vault`**（Task 147）：兩支 script 不再自己找 vault（往上找 `.obsidian`，找不到就取摘要檔與資料夾的共同上層）；共同上層可能是 `/`，就會掃整個硬碟。沒給 `--vault` 時以 exit 2 結束，給的不是資料夾時也一樣。
  [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的兩條指令加上 `--vault {vaultDir!q}`；[gen_agents_md.py](scripts/gen_agents_md.py) 從 `config.yaml` 的 `vaultDir` 填入，沒設時是 `.`；[config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 多一行註解的 `vaultDir`。
  [task-rules.md](rules/task-rules.md) 與 [chore-rules.md](rules/chore-rules.md) 的指令加上 `--vault .`，並說明為什麼要給；中文版跟著改。
  Forge 要做的：跑 `gen_config.py` 重新產生 `AGENTS.md`；task 或 chore 放在根目錄不是 workspace 根目錄的 vault 時，在 `config.shared.yaml` 設 `vaultDir`；自己寫的、執行這兩支 script 的指令都加上 `--vault`，否則會以 exit 2 結束。

- **imp-home 的 update 在程式結構改變時重新畫出 target model，並以 `--c4` 比對**（Task 136）：[imp-home](skills/imp-home/SKILL.md) 的 Step 3 改完程式之後，凡是新增或拿掉一個檔、一個 store 或一個它連到的 system，就對 target 執行 c4 skill、重新嵌圖，再以 `check_rsdc.py --c4 --work-dir` 比對 `docs/Home-RSDC.md` 與 `docs/c4/workspace.dsl`，直到沒有 `[FAIL]`；只改文字、按鈕或值時不跑，並在報告裡說明。
  CONFIGURATION 多了 **RSDC Checker**，Working Dir 多了 `c4-check\`，`step_3.yaml` 多了 `c4` 與 `rsdcCheck`；這樣的 update 也會留下 c4 skill 的 Structurizr local 在跑。
  [README.md](skills/imp-home/README.md) 的 Dataflow 加上 `S3 <--> TMODEL`，header quote 記錄 `check_rsdc.py`。
  check-skill run 261119.23 之後又改了：在 Windows 上，`gen` 與 `update` 都不跑 c4 skill 與 checker，target model 保持原樣並在報告裡說它落後於程式碼；skill config 的 `appDir` 改用 `/`，`setup_target.py` 接路徑前也把 `\` 換成 `/`，在 macOS 與 Linux 上 mount 才找得到 app；`test_hub.js` 的相對 hub 目錄改從 workspace 根目錄讀；`run step N` 照 template 接續上一次執行。
  check-skill run 261119.24 之後再改：`setup_target.py` 多了可重複的 `--mount <registry name>`，setup 把 prompt 的 `mounts:` 也寫進 app config；lifecycle record 多了 `modelLags`，Windows 上或 c4 skill 停下時（例如沒有 `structurizr`）設為 `true`，之後的 update 就重畫 model；checker 以 `[WARN]` 略過比對時不算通過；Step 0 先確認 setup tool、`test_hub.js` 與 seed 檔都在。
  check-skill run 261119.25 之後再改：沒有 lifecycle record 的目錄，update、test 與 run 都被閘門拒絕，要先跑 setup，而 setup 會重寫那個目錄的 app config、`start.cmd` 與 `README.txt`；`gen` 沒有把 `modelLags` 設為 `true` 時，把它寫成 `false`。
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
  Forge 要做的：已經產生的 owner skill 不必改，但對它重跑 `check_owner_skill.py` 會因為沒有 README pair 或 SKILL.md 有 `# Dataflow` 而 FAIL；要改時用 check-skill 檢查那個 owner skill，照 finding 把這些內容搬到 README pair。之後由 gen-imp-app 產生的 owner skill 都是新格式。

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
  Forge 要做的：用審核頁需要 Node.js；沒有 Node.js 時 Step 4 給頁面路徑，照舊在對話打編號。自己的文件或腳本讀 `temp/check-skill/` 的，改成 `checkpoints/check-skill/`。

- **新增 c4 skill：讀 RSDC 畫出 C4 model，用 Structurizr local 看圖**（Task 126）：[c4](skills/c4/SKILL.md) 把一份 RSDC 與它的 twin 讀成 model，在 RSDC 旁邊寫出 `c4/workspace.dsl`（System Context、Container、Component、Dynamic 與 Deployment view），以本機的 `structurizr validate`、`inspect` 與 `export -format json` 檢查，再在背景開 `structurizr local` 給使用者看圖；DSL 不送到遠端的 MCP。
  Forge 要做的：用 c4 前先 `brew install structurizr`（需要 Java）；跑 `gen_config.py`，讓 `AGENTS.md` 的 skill 表列出 c4。`structurizr local` 會在 `c4/` 寫 `workspace.json`（使用者調的版面，可以 commit）與 `.structurizr/`（伺服器的索引，可以放進 `.gitignore`）。

- **check-rsdc 多了審核頁，Working Dir 從 `temp/` 搬到 `checkpoints/`**（Task 125）：Step 4 除了在對話中呈現報告，也把報告寫成 `items.json`，以 [make_review.py](skills/check-rsdc/scripts/make_review.py) 產生 `review.html`：每個 item 一張卡片，RSDC 與 twin 並排，點行號就捲到那一行；卡片上選 套用／略過／待解釋 或 option 字母，另可寫備註。
  [review_server.js](skills/check-rsdc/scripts/review_server.js)（port 8791，與 asd-ste 的 8790 分開）服務頁面，把選擇寫進 `review-status.json`；Step 5 在使用者回 `apply` 後以 `make_review.py selections` 讀它，對話中直接打編號仍可用，且以打的為準。
  Working Dir 改成 Checkpoint Dir `checkpoints/check-rsdc/{yymmdd}.{N}/`，因為狀態檔要留到 Step 5，而 Step 5 可能在另一個 session。
  Forge 要做的：用審核頁需要 Node.js；沒有 Node.js 時 Step 4 給頁面路徑，照舊在對話打編號。`checkpoints/` 要在 `.gitignore`（run-data-rules.md 本來就要求）。自己的文件寫了 `temp/check-rsdc/` 的，改成 `checkpoints/check-rsdc/`。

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
  - [gen_config.py](scripts/gen_config.py)、[gen_agents_md.py](scripts/gen_agents_md.py) 與 [depends_on.py](scripts/depends_on.py)：用的 python 沒有 PyYAML 時，改用根目錄 `.venv` 的 python 重跑自己；沒有這個 `.venv` 就以 `2` 結束。`scripts/` 裡每個 script 都以 UTF-8 輸出，不必再設 `PYTHONIOENCODING`。
  - [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的 Skills 一節：`{skillGroupRoots}` 換成一張表，列出每個 skill group、它的根目錄與它的 skill 名稱；agent 查表找 skill，表裡沒有就看 `chores/<name>.md`，不再一個 group 一個 group 去讀。所以新增或刪除 skill 之後要再跑 `gen_config.py`，不然 `--check` 是 FAIL。
  - 產生的 `AGENTS.md` 不再有標題下面的 STE 紀錄與 Technical words；`gen_agents_md.py --ste FILE`（`gen_config.py` 也有這個參數）把含這些行的全文寫到 FILE，給 `check_ste.py` 檢查。
  - 每個 agency 都要有 `config.shared.yaml` 與 `workBranches`：`gen_config.py` 與 `gen_agents_md.py` 在根目錄沒有 `config.shared.yaml` 時以 `2` 結束；`gen_agents_md.py` 在 `config.yaml` 沒有 `workBranches`、或它沒列出 `workBranch` 時也以 `2` 結束。所以模板不再寫「If the root has a `config.shared.yaml`」與「If the `config.yaml` has `workBranches`」。
  - [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 改成 `config.shared.yaml` 的範本：只有 `{WORK_BRANCH}` 要手動換；`{gestaltRoot}`、`{wikiDir}`、`{wikiRootDir}`、`{workBranch}` 留著，由 `config.local.yaml` 給值。[forge-setup.md](references/forge-setup.md) 與中文版的第 2、5、8 步、「Change an Older Workspace」與「After a Change」跟著改；[follow-gestalt](../../chores/follow-gestalt.md) 改跑 `gen_config.py`。
  - Forge 要做：
    - 還沒有 `config.shared.yaml` 的：`git mv config.yaml config.shared.yaml`；每台電腦不同的值（路徑與 `workBranch`）改成 `{wikiDir}` 這樣的 placeholder，值寫進每台的 `config.local.yaml`；`.gitignore` 加 `/config.yaml` 與 `/config.local.yaml`。
    - `config.shared.yaml` 要有 `workBranches`，列出每個 clone 的 work branch。
    - 跑 `gen_config.py`，commit `config.shared.yaml`、`.gitignore` 與 `AGENTS.md`。
    - 原本對 `AGENTS.md` 跑 `check_ste.py` 的，改成對 `--ste` 寫出的檔跑。自己的 chore 或文件裡要求設 `PYTHONIOENCODING` 的地方可以拿掉。
- **每個 agency 都要有 `workBranch`；[AGENTS-tmp.md](templates/AGENTS-tmp.md) 加一節 Work Branch and Commits：在 `workBranch` 上工作，commit 訊息不加 `Co-Authored-By`，根目錄的 `.claude/settings.json` 讓 Claude Code 不加**（Task 112）：
  - 這些規則原本只在 SkillsGestalt 的 `AGENTS.shared.md`，現在每個 agency 的 `AGENTS.md` 都有。
  - [gen_agents_md.py](scripts/gen_agents_md.py)：`config.yaml` 沒有 `workBranch`，或有 `workBranches` 卻沒列出 `workBranch` 時，以 `2` 結束。所以沒有 `workBranch` 的 Forge，`gen_agents_md.py --check` 會從 PASS 變成結束碼 `2`。
  - [config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 多了 `workBranches` 與 `workBranch: "{WORK_BRANCH}"`。[forge-setup.md](references/forge-setup.md) 與中文版：第 2 步換掉 `{WORK_BRANCH}`；第 4 步多寫 `.claude/settings.json`，第 8 步一起 commit。
  - Forge 要做：
    - 在每台電腦定義這個 clone 的 work branch。有 `config.shared.yaml` 的，在它寫 `workBranches`（列出每個 clone 的分支）與 `workBranch: "{workBranch}"`，在每台的 `config.local.yaml` 寫 `workBranch`；`config.yaml` 還在 git 的，先在 `config.yaml` 寫 `workBranch` 與 `workBranches`，之後照 2026-11-13 `gen_config.py` 那一筆改成每台自己的 `config.local.yaml`。
    - 在根目錄寫 `.claude/settings.json`，內容是 `{"attribution": {"commit": "", "pr": "", "sessionUrl": false}}`；已經有這個檔的話，把 `attribution` 併進去，不要蓋掉別的設定。
    - 跑 `gen_config.py`，commit `.claude/settings.json` 與 `AGENTS.md`；`AGENTS.shared.md` 裡同樣的規則可以拿掉。
- **[publish_snapshot.py](scripts/publish_snapshot.py) 讀 `config.yaml` 頂層的 `workBranch` 與 `workBranches`**（Task 111）：
  - `workBranch` 是這個 clone 的 work branch，`check` 與 `publish` 沒有 `--work` 時用它；`workBranches` 列出每個 clone 的 work branch。
  - 有 `workBranch` 時，`--work` 和它不同、它不在 `workBranches` 裡（有這份清單時），或 git 沒有 `branch.<workBranch>.pushRemote no_push`，都以 `2` 結束。
  - 沒有 `workBranch` 時和以前一樣，用目前 checkout 的分支。
  - Forge 要做：不必做。在多台電腦上發佈的 Forge 可以在 `config.shared.yaml` 寫 `workBranches` 與 `workBranch: "{workBranch}"`，在每台的 `config.local.yaml` 寫 `workBranch`，`AGENTS.shared.md` 說 work branch 是 `config.yaml` 的 `workBranch`。
- **`AGENTS-local.md` 改名為 `AGENTS.shared.md`，兩個 slot 改名為 `{AGENTS-shared}` 與 `{AGENTS-shared-top}`；`AGENTS-tmp.md` 加一節 File Names**（Task 110）：
  - 檔名的規則：`-tmp` 是 `common/templates/` 裡給許多 agency 用的模板，進 git；`.shared.` 只屬於這個 agency、各台電腦共用，進 git；`.local.` 只屬於這台電腦，不進 git，例如 `config.local.yaml`。`AGENTS-local.md` 的內容進 git，和 `.local.` 的意思衝突，所以改名。
  - [gen_agents_md.py](scripts/gen_agents_md.py) 讀 `AGENTS.shared.md`；只有 `AGENTS-local.md` 或 `CLAUDE-local.md` 時以 `2` 結束，印出 `git mv` 的指令；`AGENTS.shared.md` 裡還有一行 `{AGENTS-local}` 或 `{CLAUDE-local}` 時也以 `2` 結束。
  - [forge-setup.md](references/forge-setup.md) 與中文版的第 4、5 步改用新名稱。
  - Forge 要做：`git mv AGENTS-local.md AGENTS.shared.md`；裡面有一行 `{AGENTS-local}` 的話，改成 `{AGENTS-shared}`；跑 `gen_config.py`，commit `AGENTS.shared.md` 與 `AGENTS.md`；自己的 chore 與文件裡的 `AGENTS-local.md` 也跟著改。
- **`gen_config.py` 讀的共用設定檔從 `config-tmp.yaml` 改名為 `config.shared.yaml`**（Task 110）：下面那一筆已改用新名稱；快照 `8e9e9d1` 發佈時的名稱是 `config-tmp.yaml`。
  - Forge 要做：已經寫了 `config-tmp.yaml` 的 Forge，`git mv config-tmp.yaml config.shared.yaml`，再跑 `gen_config.py`；自己的 chore 與文件裡的 `config-tmp.yaml` 也跟著改。還沒寫的照下面那一筆做。
- **新的 [gen_config.py](scripts/gen_config.py)：用 `config.shared.yaml` 與 `config.local.yaml` 產生 `config.yaml`，再跑 `gen_agents_md.py`；`gen_agents_md.py` 不再受 CRLF 影響**（Task 108）：
  - `config.shared.yaml` 進 git，放共用的設定，這台的值寫成 `{name}`，例如 `wikiDir: "{home}/MyVault"`；`config.local.yaml` 不進 git，只放 `name: value`，例如 `home: D:/Work`。
  - script 把 `config.shared.yaml` 當文字代換，註解與順序原樣留在 `config.yaml`，第一行多一行註解說它是產生的；`{{name}}` 寫成 `{name}`；`#` 開頭的註解行不代換。[config-forge-tmp.yaml](templates/config-forge-tmp.yaml) 不用改就能當 `config.shared.yaml`，`config.local.yaml` 寫 `WIKI_DIR`、`WIKI_ROOT_DIR` 與 `GESTALT_ROOT`。`config.local.yaml` 沒有的名稱、結果不是正確的 YAML，都以 `2` 結束；沒用到的名稱只印出來。
  - `--check` 比對 `config.yaml`、`AGENTS.md` 與 `CLAUDE.md`，什麼都不寫。沒有 `config.shared.yaml` 的 workspace，`config.yaml` 不動，只跑 `gen_agents_md.py`。
  - [AGENTS-tmp.md](templates/AGENTS-tmp.md) 的指令改成 `gen_config.py`，也說有 `config.shared.yaml` 時不改 `config.yaml`。
  - `gen_agents_md.py` 讀檔時把 CRLF 換成 LF，`core.autocrlf=true` 的 clone 不再印出 `the template has 0 line(s) {AGENTS-local}, not 1`；只有換行不同的 `AGENTS.md`、`CLAUDE.md` 算 PASS。
  - Forge 要做：跑 `python {skillGroups.common}/scripts/gen_config.py`，commit 改了的 `AGENTS.md`。在多台電腦上、路徑不同的 Forge，可以把 `config.yaml` 改寫成 `config.shared.yaml`，寫這台的 `config.local.yaml`，確認產生的 `config.yaml` 除了第一行都和原本的一樣，再把 `config.yaml`、`config.local.yaml` 與 `AGENTS.md` 移出 git，並改自己的 clone、pull、publish chore。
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
  - `publish:` 可以改的值有：快照標題的第一個字 `name`、restart commit 寫的 chore 名稱 `chore`、本機的快照分支 `branch`、`remote`、`remoteBranch`、快照拿掉的路徑 `excluded`、不該在 tree 裡的路徑 `privatePaths`（regular expression）、要做的掃描 `scans`（`email`、`privateIP`、`ado`、`home`、`token`、`keyword` 選幾個）、關鍵字檔 `keywords`，以及多允許的 email 網域 `emailAllowed`。範例在 [config.shared.yaml](../../config.shared.yaml)。
  - 沒寫的 key 用 SkillsGestalt 的值；沒有 `publish:` 時，`check` 與 `incoming` 的輸出和改之前一樣。不認得的 key、值的形式不對、同一個 key 寫兩次，都以 `2` 結束。
  - `scans` 沒有 `keyword` 時，不需要關鍵字檔。有 `publish:` 時，email 掃描只放過快照自己的 `identity`，不放過 SkillsGestalt 的 `IDENTITY`。
  - 根目錄是 `--workspace`，或從目前的目錄往上、最近一個 `config.yaml` 有 `skillGroups` 的目錄，不再從 script 自己的位置找（2026-11-09 那一筆的例外沒有了）。
  - `check` 與 `publish` 多了 `--orphan`：遠端分支已有自己的歷史（不是一串快照）時，第一次發佈用它，快照沒有 parent，push 用 `--force-with-lease` 換掉那段歷史；遠端在上次 fetch 之後變了，push 會被拒絕。
  - push 失敗時，本機的快照分支移回原位，工作分支不變，以 `2` 結束；以前快照分支會留在沒推出去的快照上。
  - token 掃描的 `sk-` 只算在字的開頭，`task-note-description` 不再是 finding。
  - publish-gestalt、pull-gestalt 仍是 Private：它們發佈到 SkillsGestalt 自己的 GitHub repo，並用 `gh` 確認。
  Forge 要做的：要像 SkillsGestalt 一樣發佈快照的 Forge，在根目錄的 `config.yaml` 寫 `publish:` 與 `identity:`，照 publish-gestalt、pull-gestalt 寫自己的 chore（確認的步驟用自己的 remote，不用 `gh`）；遠端分支已有歷史時，第一次發佈加 `--orphan`。不發佈快照的 Forge 不必做。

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

- **Working Dir**（Task 100.12）：[run-data-rules.md](rules/run-data-rules.md) 把 Temp Dir 與 Checkpoint Dir 定為兩種 Working Dir；一次執行所有的 working data（step 檔、資料檔、暫存檔）都放在它唯一的 Working Dir，由寫 skill 的人二選一。[SKILL-tmp.md](templates/SKILL-tmp.md) 的 CONFIGURATION 列兩行 Working Dir、只留一行，CONFIGURATION 之後都寫 Working Dir，新增 `{WORKING_DIR}` placeholder；gen-skill 問要用哪一種；check-skill 的準則 1.15 要求只有一個 Working Dir，準則 5.7 檢查 working data 都在 Working Dir 裡。imp-home 的 `test_hub.js --run` 改寫到 `checkpoints\imp-home\{yymmdd}.{N}\test-hub\`。
  Forge 要做的：自己的 skill 若同時有 Temp Dir 與 Checkpoint Dir，併成一個；CONFIGURATION 那行改成 `- **Working Dir** — the Checkpoint Dir, ...`（或 the Temp Dir），之後的 Checkpoint Dir／Temp Dir 改成 Working Dir；check-skill 會對兩個 Working Dir 報 issue，對其餘舊寫法報 recommendation。
- **Scratch files 改成 Temp Dir**（Task 100.11）：[run-data-rules.md](rules/run-data-rules.md) 把一次執行的暫存檔放進 Temp Dir `temp\{skill}\{yymmdd}.{N}\`，結構和 Checkpoint Dir 一樣，檔名不必以 skill 名開頭，skill 不移除它；step 執行的 script 由 step 傳入 Run Number。[SKILL-tmp.md](templates/SKILL-tmp.md) 的 Glossary 與 CONFIGURATION 把 Scratch file(s) 換成 Temp Dir。check-skill 的 `scan_skill.py` 改用 `--run-number`，不再有 `--out`，facts file 是 Temp Dir 裡的 `facts.yaml`；準則 5.7 檢查 Temp Dir 的規則。imp-home 的 `test_hub.js` 加上 `--run`。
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

- **task 多了「取消」狀態與 `6. 知識` 章**（`00e333e`）：Status 可以是 `取消`，圖示 ⊘；task 檔固定七章，`5. 與其他 task 的關係` 之後是 `6. 知識`，日誌改為 `7. 日誌`。`check_tasks.py` 對只有六章的 task 報 FAIL。
  Forge 要做：每個 task 檔在 `## 6. 日誌` 前插入 `## 6. 知識`（內容 `—`），並把 `## 6. 日誌` 改成 `## 7. 日誌`；摘要表的圖例加上 `⊘ 取消`。SkillsGestalt 自己的 108 個 task 已改好。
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
