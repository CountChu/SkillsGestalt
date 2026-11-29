# Task 115 - 修正沙盒測試找到的 gen-skill 與 SKILL-tmp.md 問題

**Status**：
- 完成——兩輪修改修好了表 2 到表 5 與表 8 的問題，兩次沙盒測試都通過 README 的要求；第二次看到的 7 個問題交給 [[Task 135]]，checker 缺陷併進 [[Task 128]]。

**Goal**：
- 改 SKILL-tmp.md、README-tmp.md 與 gen-skill，修好 [[Task 114]] 的沙盒測試找到、照 template 寫出的每個 skill 都會帶著的問題（表 2 到表 5）；改 template 之前先請使用者確認。
- 在沙盒裡再測：寫出的拋棄式 skill 沒有缺少的標題、沒有留下 placeholder，表 2 的兩個 issue 不再出現。
  - 照這次測試看到的問題（表 8）再修一輪，再測一次，check 6 的 6.1 與 6.2 不再出現。
- 改過的 template 與 skill 的 `check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。

**Raised**：
- 2026-11-13，[[Task 114]] 在沙盒裡測 gen-skill 時找到；使用者決定另開 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 114]] - 處理 check-skill 兩次檢查剩下的 finding 與 checker 缺陷，並重新檢查 | 在它的第 5 步找到這些問題。；它的表 6 也有 gen-skill 自己的 item，例如 Step 4 的空檔改叫 stub、Step 5 的指令改用正斜線；那些由 Task 114 修，本 task 從修好之後的 gen-skill 做起。 |
| [[Task 122]] - 修正 check-skill run 261114.2 找到的 2 個 checker 缺陷 | 修好表 3 第 1 項，並在沙盒再測一次 gen-skill，看到的問題記在表 4。 |
| [[Task 124]] - 修正 check-skill run 261115.3 找到的 3 個 checker 缺陷 | 修準則 5.6，讓 check-skill 判得出表 3 第 5 項這種只對某個 agent 成立的假設；它的重新檢查交給本 task 的問題記在表 5，它也照 Step 6 修好了表 3 第 6 項；gen-skill 其餘的寫法由本 task 修。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 補判叫 agent 改 `config.yaml` 的準則；表 5 第 3 項的 gen-skill 寫法由本 task 修；本 task 兩次沙盒測試看到的 checker 缺陷，表 9 的 4 個與第二次的準則 2.6，也併進它；gen-skill 的 README 要的 `/check-skill gen-skill` 也留給它。 |
| [[Task 135]] - 修正第二次沙盒測試看到的 gen-skill 與 template 問題 | 接手第二次沙盒測試看到的 7 個問題，表 11。 |
| [[Task 123]] - 改寫 STE 檔裡的 reader | 改 README-tmp.md 時重記了宣告它的 README；本 task 改 SKILL-tmp.md 時照同樣的做法。 |
| [[Task 76]] - skill-writing.md 加一條規則：skill 執行的程式不呼叫 LLM | 在同一批 README 重記 skill-writing.md；本 task 等它 commit 之後才重記 SKILL-tmp.md。 |
| [[Task 134]] - 修正 forge-setup.md 的 4 個問題 | 修本 task 沙盒測試看到的 forge-setup.md 問題，第 7 章記的那 4 個。 |

## 1. 背景

[[Task 114]] 照 gen-skill 的 [README.md](../skill-groups/common/skills/gen-skill/README.md) 測試 gen-skill：在 scratchpad 的沙盒 workspace 以 `/gen-skill count-md-words` 寫了一個拋棄式 skill，再以 `/check-skill` 6 個 check 全做檢查它。
沙盒的 `common` 是真的 SkillsGestalt common group，只讀；另有 `sandbox` group 與暫用的 wiki，做完已經刪掉。

寫出的 skill 沒有缺少的標題，也沒有留下 placeholder，README 的要求通過了。
但寫出的 skill 在 SkillsGestalt 以外的 workspace 有兩個 issue，原因在 template 與 gen-skill，而不在這一個 skill。
照 template 寫出的每個 skill 都會帶著這些問題，所以本 task 改的是 template 與 gen-skill。

## 2. 結論

- 兩輪修改都做完了：第一輪修表 2 到表 5 的問題，見表 7；第二輪修第一次沙盒測試看到的表 8，見表 10。
- 兩次沙盒測試都通過 README 的要求：沒有缺少的標題，沒有留下 placeholder，Step 7 讓 AGENTS.md 列出新 skill；表 2 的兩個 issue 在第一次就不見了，第一次 check 6 的兩個 issue 在第二次不見了。
- 改了 SKILL-tmp.md 與 README-tmp.md，宣告它們的 7 份 README 都重記了；兩份 template 的 STE 檢查都是 PASS，中文版的 parity 檢查都通過。
- 留下的問題：第二次沙盒測試看到的 7 個 gen-skill 與 template 問題交給 [[Task 135]]，見表 11；兩次測試看到的 5 個 checker 缺陷併進 [[Task 128]]；gen-skill 的 README 要的 `/check-skill gen-skill` 也留給 Task 128 修好 checker 之後做，Skills Dashboard 上 gen-skill 標著 needs check。
- 沙盒測試順便看到的 forge-setup.md 問題，由 [[Task 134]] 修好了。

**表 1：兩輪修改與兩次沙盒測試**

| 輪 | 修的問題 | commit | 沙盒測試 | check-skill 的結果 |
| --- | --- | --- | --- | --- |
| 1 | 表 2 到表 5，見表 7 | `115a29d`，只在本機 | 第一次：通過 README 的要求 | 2 個 issue、3 個 recommendation；issue 都在 check 6，根因在 gen-skill 與 template |
| 2 | 表 8，見表 10 | 結案的 commit，只在本機 | 第二次：通過 README 的要求 | 1 個 issue、6 個 recommendation；第一次的 check 6 兩個 issue 不見了 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 提出時的狀態

- check-skill 對拋棄式 skill count-md-words 報了 2 個 issue、8 個 recommendation；check 6 通過，準則 5.8 因為 script 是空檔而無法判定。
  表裡的行號是 2026-11-12 測試當時的，SKILL-tmp.md 與 gen-skill 之後的修改可能讓它們移動。

**表 2：拋棄式 skill 的 finding**

| Item | 種類 | 準則 | 問題 | 根因 |
| --- | --- | --- | --- | --- |
| 1.2 | issue | 1.16 | SKILL.md 連到 `skill-groups/common/rules/report-md-rules.md` 與 `run-data-rules.md`，在 SkillsGestalt 以外的 workspace 解析不到 | SKILL-tmp.md:72-73 的連結照抄 |
| 5.1 | issue | 5.2 | step 的指令用 `\` 分隔，bash 與 zsh 讀不懂 | gen-skill 的 `{WORKING_DIR}` 寫法（L200）用反斜線，SKILL-tmp.md:182 的指令照抄 |
| 1.1 | recommendation | 1.10 | README 說 Step 2 的報告只來自計數檔，其實 Step 2 也讀 `step_0.yaml` | 這一個 skill 自己的 |
| 1.3 | recommendation | 1.3 | CONFIGURATION 描述 prompt 給的 Markdown 檔，和 glossary 重複 | gen-skill L205 |
| 1.4 | recommendation | 1.5 | `run step 1` 或 `run step 2` 沒說接續哪一次執行的 Run Number、Working Dir 與 run record | SKILL-tmp.md:69-71 |
| 2.1 | recommendation | 2.6 | 通用的 skill 放在 `sandbox` group | 沙盒的安排，不算問題 |
| 3.1 | recommendation | 3.1 | description 說 each section，其實只數 `##` 的節 | 這一個 skill 自己的 |
| 3.2 | recommendation | 3.2 | description 沒提 step file 與 run record | 這一個 skill 自己的 |
| 4.1 | recommendation | 4.3 | 標題 "Write the MD Report" 和 term **MD report** 寫法不同 | 這一個 skill 自己的 |
| 4.2 | recommendation | 4.1 | data file 的名稱在 MUST FOLLOW 與 Step 2 各寫一次 | gen-skill L208 與 run-data-rules.md:56 要的位置不同 |

- 測試的 subagent 另外列出 gen-skill 的 SKILL.md 中不清楚、互相矛盾或做不到的寫法，見表 3；行號是 gen-skill SKILL.md 2026-11-12 的行號。

**表 3：gen-skill SKILL.md 的寫法問題**

| # | 行 | 問題 |
| --- | --- | --- |
| 1 | L29、L227、L275 | 「掃描 `{` 之後的大寫字母，只有 `{PLACEHOLDER}` 可以留著」會掃到 Run Number 的 `{N}`，它卻必須留下；check-skill 的掃描器要兩個字元以上，兩者不一致；已由 [[Task 122]] 修好（`2a035ea`） |
| 2 | L200 | `{WORKING_DIR}` 寫成 `temp\<skill-name>\{yymmdd}.{N}`，把反斜線放進 template 會執行的指令（SKILL-tmp.md:182） |
| 3 | Step 3（L194-225） | 沒說要改寫 template 中只在一個環境成立的內容：`skill-groups/common/rules/...` 的連結（SKILL-tmp.md:72-73）、沒說接續哪一次執行的 `run step N`（SKILL-tmp.md:69-71），以及 "All the steps of the run use this file of raw data"（SKILL-tmp.md:188） |
| 4 | L144-146 | 選 skill group 的規則沒有使用者指定 group 或測試 group 的情況，也沒說要問使用者 |
| 5 | L147-148 | 先說不必登錄，又說新的 group 資料夾要另外加進 workspace 檔；沒說 gen-skill 要不要做，假設有 VS Code 的 workspace 檔，又說 VS Code 掃描 `<root>/<dir>/SKILL.md`，但 skill 其實在 `<root>/skills/<name>/SKILL.md`；也沒提到 AGENTS.md 要求新增 skill 後跑 `gen_config.py`，否則新 skill 不在 skill 表裡，agent 找不到 |
| 6 | L33 對 L55、L67 | 說 new skill directory 是唯一的輸出，但每次執行也寫 run record；已由 [[Task 124]] 修好 |
| 7 | 只有 L192 | template 中寫給作者看的句子（SKILL-tmp.md:15-16、45-46、158）只靠一條通則拿掉；照字面執行會留在新的 SKILL.md 裡 |
| 8 | Step 3 | 沒說要改寫只有 `/{SKILL_NAME}` 的 Prompt 1 與 Prompt 2，它們因此看不出 Step 0 要解析的輸入 |
| 9 | L203 | "Edit the MUST FOLLOW section" 底下的子項目卻在改 CONFIGURATION 與 TERMINOLOGY |
| 10 | L205 | prompt 給的輸入檔沒有固定的路徑，它在 CONFIGURATION 的那一行因此成了定義（表 2 的 1.3） |
| 11 | L208 | 「把 Run Number 給 script」和 L200 與 template 給 Working Dir 路徑的做法不同；data file 的名稱放 CONFIGURATION，run-data-rules.md:56 卻要它在 MUST FOLLOW（表 2 的 4.2） |
| 12 | L212 | 「Working Dir 裡的檔寫成 `step_3.yaml`」和 check-skill 準則 4.1 的範例相反 |
| 13 | L224-225 | 只為 skill 不產出的輸出拿掉 `Save MD report file`；沒有規則處理一個 step 不寫 skill 會產出的某種輸出，也沒有規則處理 template 中需要判斷的 Step 2 遇到可以寫成程式的 step |
| 14 | L236-237 | "placeholder script file" 與 "placeholder file" 的 placeholder 和 glossary 的意思不同，也沒說空檔的內容長什麼樣 |
| 15 | L250-252 | `{COMMON_DIR}` 與 `{COMMON_PATH}` 用相對路徑，common group 在 workspace 以外時會變成 7 層與 10 層的 `../`，把只對這台電腦成立的路徑寫進 README |
| 16 | L259 | 「step 讀取或執行的、new skill directory 以外的每個檔」照字面讀，連 `config.yaml`、輸入檔與 `.venv` 的 Python 都算 |
| 17 | L75-76 對 L185 | 拿掉 STE 標記交給 Step 2，Step 2 自己卻只寫 "Copy the SKILL template" |
| 18 | L121 | 說 `wikiDir` 是 Step 1 的 MD report 目錄要用的，但 Step 1 從不使用它的值 |

#### Task 122 的沙盒測試

- [[Task 122]] 改了 gen-skill 的殘留規則之後，照 README 在沙盒再測一次 gen-skill（沙盒的 run 261115.1，寫出拋棄式 skill `count-words`）：沒有殘留的 placeholder，`{N}` 都留著，check 1 的 1.2 與 1.8 都通過；1.16 的斷掉連結就是表 2 的 1.2。
- 那次測試列出 gen-skill 指示的 10 處問題，其中 8 處是表 3 已有的，2 處是新的。

**表 4：Task 122 沙盒測試看到的 gen-skill 問題**

| # | 問題 | 對應 |
| --- | --- | --- |
| 1 | common group 不在 workspace 底下時，`{COMMON_DIR}` 與 `{COMMON_PATH}` 變成很長的 `../` 路徑寫進 README.md；template 的 `skill-groups/common/...` 連結原樣複製，就成了斷掉的連結 | 同表 3 第 15 項與第 3 項、表 2 的 1.2 |
| 2 | Step 0 只給「通用的放 common」的規則，沒有問使用者要放哪個 skill group | 同表 3 第 4 項 |
| 3 | Step 2 只寫「複製」；拿掉 STE 的 header quote 行與 header note，只寫在 MUST FOLLOW | 同表 3 第 17 項 |
| 4 | Step 3 沒有指名要拿掉 template 給寫作者的說明，例如 TERMINOLOGY 的 "Remove each term…" | 同表 3 第 7 項 |
| 5 | "Edit the MUST FOLLOW section" 底下的子項目，其實在改 CONFIGURATION 與 TERMINOLOGY | 同表 3 第 9 項 |
| 6 | Step 3 把含反斜線的 `temp\…` 路徑放進可執行指令的範例 | 同表 3 第 2 項、表 2 的 5.1 |
| 7 | 沒說新 skill 要不要保留 template 的 `run step N`，也沒說 step 的 script 自己寫 step file 時要怎麼寫 | 新 |
| 8 | 照字面讀，Step 3 與 Step 5 的「skill 讀的每個檔案」會把 `config.yaml` 與每次執行的輸入檔都算進去 | 同表 3 第 10 項與第 16 項 |
| 9 | 殘留掃描只比對開頭，不要求結尾的大括號，而 glossary 說「在大括號之間」；比較嚴，那次沒有漏掉什麼 | 新，出自 Task 122 改寫的掃描規則 |
| 10 | 不必登記的那一項，沒有提到 AGENTS.md 要求的 `gen_config.py` | 同表 3 第 5 項；[[Task 124]] 修 checker 的那一半 |

- 使用者決定：表 4 併進本 task；表 3 第 1 項已由 [[Task 122]] 修好，不用再修；表 3 第 5 項的 gen-skill 寫法由本 task 修，[[Task 124]] 只修準則 5.6。

#### Task 124 的重新檢查

- [[Task 124]] 修好 check-skill 的準則之後，以 check-skill run 261115.4 再檢查 gen-skill，列出 2 個 issue 與 3 個 recommendation。
- 使用者決定：3 個 recommendation 在 Task 124 照 Step 6 修，只改文字；2 個 issue 會改 gen-skill 的做法，交給本 task；那次報告的 checker 缺陷也指出一行叫 agent 改 `config.yaml`，gen-skill 的這個寫法同樣由本 task 修。
- Task 124 刪掉的 L33 就是表 3 第 6 項；L33 之後的行都往前一行，表 5 的行號是刪掉之後的。

**表 5：Task 124 重新檢查交給本 task 的 gen-skill 問題**

| # | 行 | 問題 | 報告的選項 | 對應 |
| --- | --- | --- | --- | --- |
| 1 | L29、L226、L274 | 殘留掃描只看形狀，會刪掉新 skill 的 step 刻意顯示的 token，例如一個也照 template 寫檔的新 skill 在 step 裡寫出的 `{SKILL_NAME}`（準則 1.8，issue） | (a) 讓 step 刻意顯示、在反引號或 fenced block 裡的 token 留下，並逐一列出它與它的行號；(b) 改掃 template 自己的 token：Step 3 與 Step 5 先列出副本裡的 placeholder 與行號，再確認每一處都換掉了；(c) MUST FOLLOW 寫明 gen-skill 不寫這種 skill；報告建議 (a) | 新；要和表 4 第 9 項一起看 |
| 2 | L146 到 L147 | 以 VS Code 的 `chat.agentSkillsLocations` 為由不登記，漏跑 `AGENTS.md` 要求的 `gen_config.py`；這要等新 skill 的目錄寫好才能跑，所以不能留在 Step 0（準則 5.6，issue） | (a) 新增 Step 7 "Register the new skill" 跑 `gen_config.py`，刪掉 L146 到 L147，`result: completed` 改由 Step 7 寫，README 的 Dataflow、Step Purposes 與 Files Each Step Uses 跟著改，description 加一句；(b) 把同一項放在 Step 6 的最後；報告建議 (a) | 同表 3 第 5 項、表 4 第 10 項 |
| 3 | L147 | 新的 group 要加進 `config.yaml` 的 `skillGroups`，`AGENTS.md:18` 卻說不要改 `config.yaml`，要改 `config.shared.yaml` 或 `config.local.yaml` | — | 新；判這種寫法的準則由 [[Task 128]] 補 |

#### 使用者的決定

- 開始修改之前，分兩輪問了使用者 8 個問題，每一題都選建議的做法，見表 6。

**表 6：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 表 5 第 1 項：殘留掃描會刪掉新 skill 刻意顯示的 token | 選 (a)：留下 step 刻意顯示、在 inline-code span 或 fenced block 裡的 token，逐一列出行號；掃描改找 glossary 定義的 **placeholder**，也就比對到結尾的 `}`（表 4 第 9 項） |
| 2 | 表 5 第 2 項：寫好新 skill 後沒跑 `gen_config.py` | 選 (a)：新增 Step 7 "Register the new skill" |
| 3 | 表 5 第 3 項與表 3 第 4 項：選 group 不問使用者，又叫 agent 改 `config.yaml` | 先提議，再請使用者確認；`skillGroups` 沒有的 group 就停下，請使用者加進 `config.shared.yaml` 或 `config.local.yaml`，再跑 `gen_config.py` |
| 4 | 表 2 的 5.1 與表 3 第 2、11 項：`{WORKING_DIR}` 用反斜線，又和 run-data-rules.md:68 不一致 | 改傳 Run Number，即 `--run {yymmdd}.{N}`；template 與 gen-skill 都不再用 `{WORKING_DIR}` |
| 5 | 表 2 的 1.2：rules 連結在別的 workspace 斷掉 | 連結目標改成 `{skillGroups.common}/rules/...`，Step 0 也把它換成值 |
| 6 | 表 3 第 15 項：common 在 workspace 外時，`{COMMON_DIR}` 與 `{COMMON_PATH}` 變成一長串 `../` | common 在 workspace 裡，照舊用相對路徑；在外面，就寫 `{skillGroups.common}`，記錄時加 `--config` |
| 7 | 改了 SKILL-tmp.md，宣告它的 7 份 README 會變成 CHANGED | 照 [[Task 123]] 改 README-tmp.md 時的做法，在本 task 讀過後重記 |
| 8 | 表 3 第 14 項的後半：stub 沒有內容 | 新增 term **stub**：script 的 stub 寫出哪一步跑它、做什麼，並以「還沒寫」的錯誤結束；參考檔的 stub 有標題與一行說明 |

#### 修改

- 照表 6 改了 SKILL-tmp.md、gen-skill 的 SKILL.md 與 README.md，以及三份中文版；每個問題的修法見表 7。
- SKILL-tmp.md 是 STE 檔：改完以 asd-ste 的 `check_ste.py --ste` 檢查，verdict 是 PASS；header note 拿掉不再用到的 output directory 與 raw data。
- gen-skill 的 description 加上 Step 7 那一句，再精簡其他句子，從 993 字元變成 1014 字元，仍在 1024 之內。
- 表 3 第 12 項不必改：準則 4.1 現在寫明 step 寫出自己那一份 step file 的名稱不算 finding，準則 15 的修法也正是「Working Dir 中的 `step_3.yaml`」。
- 表 3 第 14 項的前半，把空檔改叫 stub，[[Task 114]] 已經改好。

**表 7：每個問題的修法**

| 問題 | 修法 | 改的地方 |
| --- | --- | --- |
| 表 2 的 1.2、表 3 第 3 項前段 | 兩個 rules 連結的目標改用 `{skillGroups.common}`，Step 0 把它換成值，指令與連結目標裡的也換 | SKILL-tmp.md 的 MUST FOLLOW、Step 0 |
| 表 2 的 1.4、表 3 第 3 項中段 | `run step 0` 開始新的一次執行，其他的 `run step N` 接續上一次執行，用那次的 Run Number、Working Dir 與 run record | SKILL-tmp.md 的 MUST FOLLOW |
| 表 2 的 4.2、表 3 第 11 項 | MUST FOLLOW 多一行寫出 data file 的名稱，照 run-data-rules.md:56；gen-skill 拿掉「在 Working Dir 那一行之後寫放了什麼」與「把 Run Number 給 script」 | SKILL-tmp.md 的 MUST FOLLOW、gen-skill Step 3 |
| 表 2 的 5.1、表 3 第 2 項 | Step 1 的指令改用 `/`，傳 `--run {yymmdd}.{N}`；gen-skill 拿掉 `{WORKING_DIR}` | SKILL-tmp.md 的 Step 1、gen-skill Step 3 |
| 表 3 第 3 項後段 | 刪掉 "All the steps of the run use this file of raw data"；gen-skill 說 step 區段的固定句子只在成立時保留 | SKILL-tmp.md 的 Step 1、gen-skill Step 3 |
| 表 2 的 1.3、表 3 第 10 項 | CONFIGURATION 只列固定路徑的檔案；prompt 指名的輸入由 glossary 定義 | gen-skill Step 3 |
| 表 3 第 4 項、表 4 第 2 項、表 5 第 3 項 | 先提議 group，再請使用者確認；不在 `skillGroups` 就停下 | gen-skill Step 0 |
| 表 3 第 5 項、表 4 第 10 項、表 5 第 2 項 | 刪掉 VS Code 那兩行；新增 Step 7，跑 **Config generator**，讓 AGENTS.md 的 skill 表列出新 skill | gen-skill Step 0、Step 6、Step 7、README |
| 表 3 第 7 項 | 逐一點名 template 寫給作者的三處句子，刪掉它們 | gen-skill Step 3 |
| 表 3 第 8 項 | 編輯 Prompt Examples：寫出 Step 0 解析的輸入；Prompt 2 只在保留 `run step N` 時留下 | gen-skill Step 3 |
| 表 3 第 9 項 | 「Edit the MUST FOLLOW section」拆成 TERMINOLOGY、CONFIGURATION 與 MUST FOLLOW 三項 | gen-skill Step 3 |
| 表 3 第 13 項 | step 區段從 template 的 Step 1（跑 script）或 Step 2（要判斷）改起；`Save step_N.yaml` 只在有 step file 時、`Save the MD report file` 只在該 step 加一節時保留 | gen-skill Step 3 |
| 表 3 第 14 項 | 新增 term **stub**，Step 4 用它 | gen-skill 的 DEDICATED TERMINOLOGY、Step 4 |
| 表 3 第 15 項、表 4 第 1 項 | common 在 workspace 外時寫 `{skillGroups.common}`，記錄時加 `--config` | gen-skill Step 5 |
| 表 3 第 16 項、表 4 第 8 項 | header quote 只列共用的檔；`config.yaml`、prompt 指名的輸入與 `.venv` 的 Python 不列 | gen-skill Step 5 |
| 表 3 第 17 項、表 4 第 3 項 | Step 2 與 Step 5 都從複本拿掉 MUST FOLLOW 指明的 STE 標記 | gen-skill Step 2、Step 5 |
| 表 3 第 18 項 | Step 0 不再讀 `wikiDir` | gen-skill Step 0 |
| 表 4 第 7 項 | `run step N` 的 term、MUST FOLLOW 那一項與 Prompt 2 只在有 step file 時保留，否則寫明沒有；step 的 script 自己寫 step file 時，在 `Save step_N.yaml` 的位置寫明 | gen-skill Step 3 |
| 表 4 第 9 項、表 5 第 1 項 | 掃描改找 glossary 定義的 **placeholder**；留下刻意顯示的 token，逐一列出行號 | gen-skill Step 3、Step 5 |

- 改了 SKILL-tmp.md，宣告它的 7 份 README 會變成 CHANGED：gen-skill 的 README 在 Step 5 的改動之後重記；另外 6 份是 asd-ste、c4、check-rsdc、check-skill、clean-checkpoints 與 compile-skill。
  它們只依賴 template 的標題與 TERMINOLOGY，或只說它是 gen-skill 寫 skill 的依據，這次都沒改到，所以讀過後以 `depends_on.py record --target` 只重記 SKILL-tmp.md 那一行，有中文版的 5 份也一起重記。
- [[Task 76]] 那時正在同一批 README 重記 skill-writing.md，所以等它 commit 之後才重記，兩邊的改動沒有混在一起。
- clean-checkpoints 的 README 另有 chore-rules.md 與 task-rules.md 兩項是 CHANGED，在這之前就是，本 task 沒有動。

#### 沙盒測試

- 照 gen-skill 的 README，由 subagent 在 scratchpad 建一個最小的 Forge 當沙盒：common group 指向真的 `skill-groups/common`，只讀；新 skill 寫進沙盒自己的 `sandbox` group；`.venv` 連到 SkillsGestalt 的 `.venv`。
- gen-skill（沙盒的 run 261115.1）寫出 `count-md-words`：輸出選 `both`，Working Dir 選 Checkpoint Dir，沒有 twin。
  Step 0 先提議 `common`，問過使用者後改成 `sandbox`；Step 7 的 `gen_config.py` 結束碼是 0，AGENTS.md 的 `sandbox` 那一列列出了新 skill。
- README 要的檢查都通過：沒有缺少的標題，也沒有留下 placeholder。
- 表 2 的兩個 issue 不再出現：MUST FOLLOW 的連結寫成 `{skillGroups.common}/rules/...`，換成值之後找得到檔；指令只用 `/`，並以 `--run {yymmdd}.{N}` 把 Run Number 交給 script。
- 其他修法也照預期出現：`run step N` 寫明接續上一次執行；template 寫給作者的句子都刪了；Prompt 1 寫出輸入；MUST FOLLOW 寫出 data file；stub 以「還沒寫」的錯誤結束；沒有 STE 標記；README 的 header quote 寫 `{skillGroups.common}`，加 `--config` 檢查是 UNCHANGED。
- check-skill（沙盒的 run 261115.1）6 個 check 全做，有 2 個 issue、3 個 recommendation；3 個 recommendation 是這個拋棄式 skill 自己的，或是沙盒的安排。
- 2 個 issue 都在 check 6，根因在 gen-skill 與 template：6.1 是 Step 0 檢查輸入檔在不在，圖上卻沒有這一次讀取；6.2 是 Step 1 與 Step 2 用到 Step 0 取得的 Run Number、`wikiDir` 與 `vaultName`，`step_0.yaml` 卻沒存，`run step 2` 也就拿不到。
- 這次測試另外看到 gen-skill 的 8 個問題，見表 8；check-skill 的 4 個 checker 缺陷，見表 9；forge-setup.md 的 4 個問題，記在第 7 章。

**表 8：沙盒測試看到的 gen-skill 與 template 問題**

| # | 問題 | 使用者的決定 |
| --- | --- | --- |
| a | 在 Forge 裡，common 在 workspace 外；Step 0 預設提議 `common`，就會把新 skill 寫進另一個 repository | common 在 workspace 外時，預設提議 workspace 自己的 group；只有使用者說要 `common` 才寫進去 |
| b | Step 3 沒提到 DEDICATED TERMINOLOGY 的 `{TERM_1}`、`{TERM_1_DEFINITION}` 等，也沒提 CONFIGURATION 那一行的 `{SCRIPT_PATH_1}`，只有最後的掃描抓得到 | 加一項編輯 DEDICATED TERMINOLOGY，也寫明 CONFIGURATION 的 Scripts 那一行 |
| c | 沒說保留 `run step N` 時，Step 0 也要解析它 | 寫明要一起解析 |
| d | Step 5 的 Dataflow 清單少了檢查檔案在不在的讀取，以及 Step 0 傳給後面 step 的值；template 的 Step 0 也沒把這些值存進 `step_0.yaml`（check 6 的 6.1 與 6.2） | SKILL-tmp.md 的 Step 0 把後面 step 用到的值存進 `step_0.yaml`；README-tmp.md 的範例 Dataflow 加上 `step_0.yaml` 到 Step 2 的箭頭；gen-skill Step 5 補上這兩種 |
| e | 沒有 twin 時只刪 fenced tree 的 twin 行，README 另外 5 處提到 twin 的地方沒刪 | 寫明沒有 twin 時，刪掉每一處提到 twin 的地方 |
| f | gen-skill 自己的連結寫 `skill-groups/common/...`，在 Forge 裡找不到，又和它的 "Never hardcode" 矛盾 | 改成 `{skillGroups.common}/...`，和 template 一樣 |
| g | MD report 的檔名樣式不含輸入的值時，同一天對不同檔案的兩次 run 寫到同一份報告，第二次清掉第一次 | Step 1 說明樣式要帶一個隨輸入而不同的值；沒帶就提醒，再問一次 |
| h | Step 0 有幾處在寫出 run record 之前就停下，做不到 MUST FOLLOW 要的 `result: stopped` | MUST FOLLOW 寫明：寫出 run record 之前停下的 run 什麼都不寫，只告訴使用者停在哪裡 |

**表 9：沙盒測試看到的 check-skill checker 缺陷**

| # | 缺陷 |
| --- | --- |
| 1 | `scan_skill.py` 的 `MD_LINK` 只比對 `.github` 或 `skill-groups` 開頭的連結，所以 1.16 完全不檢查 `{skillGroups.…}` 的連結，打錯也會通過；check-skill 自己的 SKILL.md 也還寫 `skill-groups/common/...` 的連結 |
| 2 | README-tmp.md 的範例 Dataflow 沒畫 Step 0 傳給後面 step 的值，照它畫的 skill 都會得到 6.2 這類 finding；template 這一半由表 8 第 d 項修 |
| 3 | 沒有準則會報出 script stub：1.16 看到檔案在就通過，6.5 只能記 `unknown`，剛寫出、還不能執行的 skill 在 check 1 與 check 5 都是 ✅ |
| 4 | 掃描器把 MD report 的段落名稱 **Long Sections** 列成 term **long section** 的變體；準則 4.3 只對標題的 title case 不算 |

- 使用者決定：先 commit 已經做好的修改；表 8 全部在本 task 修，修完再測一次沙盒；表 9 併進 [[Task 128]]；forge-setup.md 的問題做一張卡片，之後另開 session 處理。
- 已經做好的修改 commit 成 `115a29d`，只在本機。
- 表 8 第 a、d、g、h 項有不同的做法，再問了使用者 4 個問題，都選建議的做法，也就是表 8 的「使用者的決定」那一欄。
- forge-setup.md 的卡片，使用者決定在同一個 session 做，另開 [[Task 134]]。

#### 照表 8 修改

- 照表 8 改了 SKILL-tmp.md、README-tmp.md 與 gen-skill 的 SKILL.md、README.md，以及四份中文版；每一項的修法見表 10。
- 兩份 template 以 `check_ste.py --ste` 檢查，verdict 都是 PASS；README-tmp.md 第一次有一句超過長度上限，拆成兩句之後通過。
- 中文版以 chinese 的 run 261115.28 到 261115.31 更新，`check_parity.py` 與 `--verify` 都通過。
- 兩份 template 都改了，所以宣告它們的 7 份 README 都重記：gen-skill 的 README 全部重記，另外 6 份與它們的 5 份中文版以 `depends_on.py record --target` 只重記這兩行；它們只依賴 template 的標題與 TERMINOLOGY，或只說它是 gen-skill 寫 skill 的依據，這次都沒改到。

**表 10：表 8 每一項的修法**

| # | 修法 | 改的地方 |
| --- | --- | --- |
| a | common 在 workspace 外時，預設提議根目錄在 workspace 裡的 group；只有使用者指名 `common` 才用它 | gen-skill Step 0 |
| b | 新增「Edit DEDICATED TERMINOLOGY」；CONFIGURATION 的 Scripts 那一行換成每一個 script，沒有就刪掉 | gen-skill Step 3 |
| c | 保留 `run step N` 時，Step 0 的輸入也加上它 | gen-skill Step 3 |
| d | SKILL-tmp.md 的 Step 0 把 Run Number 與 `config.yaml` 的值也存進 `step_0.yaml`；README-tmp.md 的範例 Dataflow 加上 `step_0.yaml` 到 Step 2 的黑色箭頭，Files Each Step Uses 寫出 Step 1 與 Step 2 讀它；gen-skill Step 5 要畫只檢查在不在的輸入，以及從 `step_0.yaml` 到每一個用它的 step 的箭頭 | SKILL-tmp.md、README-tmp.md、gen-skill Step 5 |
| e | 沒有 twin 時，刪掉每一處提到 twin 的地方；When the Skill Is Changed 那一項不再另外說 | gen-skill Step 5、README |
| f | 四個連結改成 `{skillGroups.common}/...`，Step 0 把它換成值 | gen-skill 的 MUST FOLLOW、Step 0、Step 3、Step 5 |
| g | Step 1 說明檔名樣式要帶一個隨輸入而不同的值，沒帶就提醒，再問一次 | gen-skill Step 1 |
| h | MUST FOLLOW 寫明：寫出 run record 之前停下的 run 什麼都不寫，只告訴使用者停在哪裡 | gen-skill 的 MUST FOLLOW |

#### 第二次沙盒測試

- 照表 10 修完之後，由 subagent 沿用第一次的設定，在 scratchpad 再建一個最小的 Forge 當沙盒，同樣寫出 `count-md-words`；這次對話裡說 Step 0 找不到輸入檔就停下，檔名樣式先答 `count-{yymmdd}`。
- gen-skill（沙盒的 run 261115.1）8 個 step 都跑完，Step 7 的結束碼是 0；README 要的檢查都通過。
- 表 8 的修法都照預期出現：Step 0 提議 `sandbox` 而不是 `common`，並請使用者確認；檔名樣式沒有隨輸入而不同的值時，提醒並再問一次；DEDICATED TERMINOLOGY 寫了真的 term；Scripts 那一行是真的 script；Step 0 解析 `run step N`，把 Run Number、`wikiDir` 與 `vaultName` 存進 `step_0.yaml`；Dataflow 畫了輸入檔到 Step 0 的箭頭，以及 `step_0.yaml` 到 Step 1、Step 2 的箭頭；README 沒有留下提到 twin 的地方。
- check-skill（沙盒的 run 261115.1）6 個 check 全做，有 1 個 issue、6 個 recommendation；第一次的 check 6 兩個 issue 都不見了。
- 6 個 recommendation 有 4 個是這個拋棄式 skill 自己的，或是沙盒的安排；那 1 個 issue 與另 2 個 recommendation 的根因在 gen-skill 與 template，連同另外看到的問題記在表 11。
- 也看到 1 個新的 checker 缺陷：準則 2.6 要求與專案無關的 skill 放 `common`，沒有 Forge 的例外。
- 使用者決定：commit 第二輪的修改並結案；表 11 交給新的 [[Task 135]]；準則 2.6 的缺陷併進 [[Task 128]] 的表 2；`/check-skill gen-skill` 留給 Task 128 修好 checker 之後的重新檢查，Skills Dashboard 上只標 gen-skill 為 needs check。

**表 11：第二次沙盒測試看到的 gen-skill 與 template 問題**

| # | 問題 | 那次的結果 |
| --- | --- | --- |
| 1 | gen-skill 沒說 MUST FOLLOW 已經連到的兩份 rules 要不要也列在 CONFIGURATION | 兩份都列了，沒有 finding |
| 2 | 檔名樣式裡 `{yymmdd}` 以外的值，例如 `{file}`，在哪裡定義、由哪一步找出，都沒說 | 定義了兩次，準則 1.3 的 recommendation |
| 3 | 沒要求說清楚每一種 Prompt 範例裡的輸入從哪裡取，包括用自然語言的 Prompt 3 | Step 0 只從斜線指令的下一行取輸入檔，準則 1.9 的 issue |
| 4 | 沒說從 `step_0.yaml` 出來的箭頭是什麼顏色；README-tmp.md 都畫成黑色，但寫進 MD report 表頭的值也從它來 | 畫成黑色，準則 6.2 的 recommendation |
| 5 | Step 1 不寫 MD report 時，沒說由哪一步建立報告和它的表頭 | 由 Step 2 建立，沒有 finding |
| 6 | SKILL-tmp.md 的 Step 2 先寫 `result: completed`，之後才存 MD report | — |
| 7 | SKILL-tmp.md 顯示路徑那一項要求 `run step 0` 也顯示 MD report 的路徑，那時報告還沒寫出來 | — |

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 先讀 gen-skill 的 [README.md](../skill-groups/common/skills/gen-skill/README.md) 與 [skill-writing.md](../skill-groups/common/rules/skill-writing.md)。
  [SKILL-tmp.md](../skill-groups/common/templates/SKILL-tmp.md) 與 README-tmp.md 是共用的 template，改了會影響每個照 template 寫的 skill；先列出要改的地方，請使用者確認。
  2026-11-15 做完，使用者的決定見表 6。
- ✅ Step 2 - 照表 2 的根因改 template 與 gen-skill：rules 的連結改用 `{skillGroups.common}`，`run step N` 說明接續哪一次執行；`{WORKING_DIR}` 依表 6 第 4 項改成傳 Run Number。
  2026-11-15 做完，見表 7。
- ✅ Step 3 - 照表 3 改 gen-skill 的 SKILL.md，以及它的 README.md 與中文版；表 4 標為「新」的兩項與表 5 的 3 項也一起修。
  2026-11-15 做完，見表 7；表 3 第 12 項不必改。
- ✅ Step 4 - 在沙盒裡再測一次：以 `/gen-skill` 寫一個拋棄式 skill，以 `/check-skill` 檢查它，再刪掉沙盒。
  2026-11-15 做完，見「沙盒測試」一節。
- ✅ Step 5 - 照表 8 修 gen-skill 與兩份 template；改了 README-tmp.md，宣告它的 7 份 README 要讀過後重記。
  2026-11-15 做完，見表 10。
- ✅ Step 6 - 再在沙盒裡測一次，確認 check 6 的 6.1 與 6.2 不再出現。
  2026-11-15 做完，見「第二次沙盒測試」一節。

## 5. 驗證

- 沙盒裡重測的 skill 沒有缺少的標題，也沒有留下 placeholder，表 2 的兩個 issue 不再出現。
- 改過的 template 與 skill，照各自的 README 跑檢查：`check_parity.py` 沒有 `[FAIL]`，`depends_on.py check` 都是 UNCHANGED。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- forge-setup.md 的 4 個問題，2026-11-15 的沙盒測試照它建最小的 Forge 時看到，由 [[Task 134]] 修好：Step 2 的檢查要 `config.shared.yaml` 不含 `{WORK_BRANCH}`，template 第 2 行的註解卻寫著它；`.gitignore` 只加 3 行，沒有列 run-data-rules.md 說的 `checkpoints/`、`temp/`、`database/` 與 `handoff/`；`config.local.yaml` 的 `wikiRootDir` 沒有任何 script 讀；Forge 不在 SkillsGestalt 旁邊時，AGENTS.md 的連結是一長串 `../`。

## 7. 日誌

### 2026-11-13

#### 當天摘要

- 提出
  - 提出：[[Task 114]] 在沙盒裡測 gen-skill 時找到，使用者決定另開 task。
- 改名
  - 改名：countdell 上的 SkillsGestalt 已把 Task 103 到 113 用於別的事，所以本 task 由 Task 105 改成 Task 115；Task 104 到 107 依序改成 114 到 117，彼此的連結跟著改，內容不變。
    在這之前的 commit 以 `task 105:` 開頭。

#### 當天成果

- 狀態：尚未開始——gen-skill 寫出的 skill 有 2 個 issue 來自範本與 gen-skill，gen-skill 的 SKILL.md 有 18 處寫法不清楚或互相矛盾，都還沒改。

### 2026-11-15

#### 當天摘要

- 併入其他 task 的問題
  - 併入 [[Task 122]] 沙盒測試看到的 gen-skill 問題，記在表 4：8 項是表 3 已有的，2 項是新的；表 3 第 1 項已由 Task 122 修好，第 5 項補上 `gen_config.py`；見第 3 章。
  - 併入 [[Task 124]] 重新檢查（run 261115.4）交給本 task 的 3 個 gen-skill 問題，記在表 5；表 3 第 6 項已由 Task 124 修好；見第 3 章。
- 第一輪修改
  - 開始：問了使用者 8 個問題（表 6），改了 SKILL-tmp.md、gen-skill 的 SKILL.md 與 README.md 和三份中文版（表 7），新增 Step 7，重記宣告 SKILL-tmp.md 的 7 份 README；見第 3 章。
- 沙盒測試
  - 沙盒測試通過 README 的要求，表 2 的兩個 issue 不再出現；另外看到的 8 個 gen-skill 與 template 問題記在表 8，要在本 task 修；4 個 checker 缺陷記在表 9，併進 [[Task 128]]。
- 第二輪修改
  - 照表 8 修了 gen-skill 與兩份 template（表 10），重記宣告它們的 7 份 README；forge-setup.md 的問題另開 [[Task 134]]，已經修好。
- 結案
  - 結案：第二次沙盒測試通過，第一次的 check 6 兩個 issue 不見了；看到的 7 個問題交給 [[Task 135]]，準則 2.6 的缺陷併進 [[Task 128]]；見第 2 章。

#### 當天成果

- 狀態：完成——兩輪修改修好了表 2 到表 5 與表 8 的問題，兩次沙盒測試都通過 README 的要求；第二次看到的 7 個問題交給 [[Task 135]]，checker 缺陷併進 [[Task 128]]。

### 2026-11-27

#### 當天摘要

- 改格式
  - 表號照表格在檔案中的位置重編，內文引用的表號跟著改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——兩輪修改修好了表 2 到表 5 與表 8 的問題，兩次沙盒測試都通過 README 的要求；第二次看到的 7 個問題交給 [[Task 135]]，checker 缺陷併進 [[Task 128]]。
