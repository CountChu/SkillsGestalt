---
name: chinese
description: >-
  把一份英文 Markdown 檔翻譯成繁體中文，寫在原檔旁邊作為它的 twin，檔名是在 .md 前面加上 -tw。標題、glossary term、inline code、fenced block、連結目標、placeholder，以及 keep-English list 上的 term，都保留英文。沒有 frontmatter 的檔案以 line for line 翻譯；SKILL.md 則逐個標題比對，它的 twin 會多出一行 pairing line。twin 已經在 git 裡時，只重新翻譯 git diff 顯示來源檔自 twin 上一次 commit 以來改動的部分。它拒絕本來就是繁體中文、或本身就是 -tw.md twin 的來源檔，絕不編輯來源檔，除了 twin 與它的 run record 之外只會寫入它新增到 keep-English list 的 term。每次執行都以 parity check 作結，並詢問是否把 twin 連同它的來源檔一起 commit。英文檔旁邊有 -tw.md twin 時，只要英文檔一改動，就在同一次執行中對它執行這個 skill。觸發語：「translate this skill」、「translate this md」、「build the chinese version of」、「update the twin」、「SKILL-tw」、「-tw.md」。
---

本文件為 [SKILL.md](skill-groups/common/skills/chinese/SKILL.md) 的繁體中文版。
任一份改了某節，另一份必須在同一次執行中一起改。

# TERMINOLOGY

每個 skill 都以相同的定義使用這些 term。

- **`run step N`** — 放在 prompt 結尾、用來識別某一個 step 的選擇子。
- **Run Number** — 一次執行的編號 `{yymmdd}.{N}`。
  `{N}` 是這個 skill 在那一天的執行序號，從 1 開始。
- **Run record** — 記下一次執行的 prompt、AI model、時間與結果的檔案。
  分析一個 skill 的效率時使用它。

# DEDICATED TERMINOLOGY

只有本 skill 使用的 term。

- **source file** — 本次執行所翻譯的英文 Markdown 檔：一個 skill 的 `SKILL.md`、一份 template、一份參考文件、一份 rule doc——任何 `.md` 都可以。
  它只讀、絕不寫入。
- **TW twin** — 本次執行寫在 source file 旁邊的檔案，檔名是在 `.md` 前面插入 `-tw`：`SKILL.md` 變成 `SKILL-tw.md`，`RSDC-App-tmp.md` 變成 `RSDC-App-tmp-tw.md`。
  其中的 `tw` 指台灣，取自語系代碼 `zh-TW`——台灣使用的繁體中文——而不是 twin 的縮寫。
  它是 twin，而不只是譯文：同一份文件換成另一種語言，source file 的骨架——標題、fenced block、表格與連結——原封不動，並與它保持同步：任一份改了某節，另一份必須在同一次執行中一起改。
  在本 skill 中，單獨的 twin 一律指 TW twin；別的 twin 一律帶一個說明是誰的 twin 的字，例如 template 的 twin 或 baseline twin。
  它是本 skill 的輸出；一次執行會寫入的其他檔案只有它的 run record 與 **keep-English list**，而 keep-English list 只用來新增 term。
- **line for line** — source file 沒有 frontmatter 時，TW twin 的排法：行數與來源檔相同，每一行都是同一行號那一行的譯文——來源檔是空行的地方是空行，是清單項目的地方是同樣縮排的清單項目，表格列有同樣多的儲存格，每一條 fence 行與 fence 裡的每一行都逐字相同。
  這樣兩份就能以機械方式比對，一份裡改過的節，在另一份的同一行就找得到。
  有 frontmatter 的來源檔——每一份 `SKILL.md`——不在此列：它譯好的 `description` 會變成一個 folded block，它的 twin 也多出一行 **pairing line**，所以它的各行無法保住行號，改為逐個標題比對。
- **term** — 在 source file 的主題裡有固定意思的詞或片語，例如 *checkpoint*、*commit*、*placeholder* 或 *verdict*，和平常意思下的一般用字相對。
- **glossary term** — source file 在它的 `# TERMINOLOGY` 或 `# DEDICATED TERMINOLOGY` 標題底下，或在任何層級名為 `Terminology` 的標題底下（例如 RSDC 的 `2.1 Terminology`），以 `- **name** — definition` 條列項目定義的 term。
  在其他地方以粗體開頭的條列項目——例如 MUST FOLLOW 底下的一條規則——不是 glossary term。
  以其他形式的 glossary 定義 term 的檔案——一份 term 清單、一張定義表——同樣有 glossary term，只是只有閱讀才找得到。
- **kept-English span** — source file 中必須原封不動進入 TW twin 的片段：每一行 `#` 標題、每一個 fenced code block、每一個 inline-code span、每一個連結目標與 wiki link（`[[name]]`）、檔頭引用區的每一行（文件開頭的 `>` 行，每一行是一個連到它所依賴之文件的連結，以及其後的 inline code）、frontmatter 的鍵以及 `description` 以外的每一個值、每一個 **glossary term**（凡是指稱所定義之物的地方，不論是否粗體）、**keep-English list** 上的每一個 term（凡是以清單所給的意思使用的地方），以及每一個 `{PLACEHOLDER}` token 與每一個 `{placeholder}` token。
- **keep-English list** — 每一份繁體中文 twin 在散文中都保留英文的 term 共用清單，附有決定哪些 term 屬於它的規則，以及每個 term 所取代的中文譯法。
  每一個會寫 twin 的 skill 都共用它，所以一個 term 決定一次，在所有 twin 中讀起來都一樣。
- **pairing line** — TW twin 中連回 source file 的那一行。
  有 frontmatter 時它是新增的：緊接在 frontmatter 底下的一行，連回 source file，並聲明任一邊改了某節，另一邊必須在同一次執行中一起改——這是本 skill 唯一會加入、而 source file 沒有的內容。
  沒有 frontmatter 時什麼都不新增，twin 才能保持 **line for line**：當 source file 的開頭——第一節之上——連到某個 `-tw.md` 檔時，含有那個連結的那一行就譯成 pairing line，連結改指回英文檔——同一個目標，把 `-tw.md` 換成 `.md`；沒有這樣的連結時，twin 也就沒有 pairing line。
- **template** — source file 所填寫自的檔案，由它的檔頭引用區指名：一個以 `-tmp` 結尾的 `[[name]]`，例如 `> [[RSDC-App-tmp]]`；先在 source file 的 vault 裡找，找不到再到 `{skillGroups.common}` 找；它旁邊有 template 的 twin，與它 **line for line**。
  檔頭引用區沒有指名 template 的 source file，就沒有 template。
- **shared line** — source file 中，除去兩端空白之後與其 **template** 某一行完全相同的行：那一行不是空行、fence 內的行、標題、引用或表格的分隔列，也不含尚待填寫的 `{PLACEHOLDER}`——也就是文件原封不動取自 template 的句子、表格列或標籤。
  它在 TW twin 中的那一行，照抄 template twin 同一行號的那一行，好讓填自同一份 template 的每一份文件，共有的內容都用同樣的寫法，也就是 template twin 審定過的寫法。
- **parity check** — 證明 TW twin 保住了 source file 骨架的比對：同樣的標題行、同樣的順序，同樣逐字相同的 fenced block，同樣的表格欄數，同樣的連結目標，每一節同樣的 inline-code span 與章節引用，每一個 **glossary term** 粗體的次數至少一樣多，frontmatter 仍能解析且鍵相同——來源檔沒有時，twin 也沒有——以及在 **line for line** 時，行數相同、每一個行號上的行種類也相同。
  給定 **keep-English list** 時，它也會對 TW twin 散文中找到的每一個被標記的譯法發出警告，對 TW twin 中每一個會讓頁面顯示出星號的 `**` 發出警告；source 沒有 frontmatter 而且指名了 **template** 時，也會對寫法與 template twin 不同的每一個 **shared line** 發出警告。
- **baseline** — 最後一次改動 TW twin 的 commit，連同那個 commit 所保存的 source file：也就是 twin 上一次翻譯時所依據的來源檔版本——前提是兩者一起 commit，正如 Step 4 commit 它們的方式。
  從它到目前的 source file 所做的 `git diff`，就是 twin 寫成之後改動的內容。
- **change set** — source file 自它的 **baseline** 以來改動的內容，由 Step 1 的 `diff_md.py` 從 `git diff` 讀出：以 **line for line** 寫成的 twin，是每個 hunk 的來源行，以及它們所取代的 twin 行；逐個標題比對的 twin，則是 hunk 碰到的各節——整節翻譯——以及它們所取代的 twin 各節。
  它的 verdict 決定 Step 2 做什麼：`UNCHANGED`，什麼都不做；`INCREMENTAL`，只翻譯 change set；`FULL`，翻譯整份檔案，因為沒有可以據以更新 twin 的 baseline。

# CONFIGURATION

本 skill 在一次執行中所使用的值。

執行時讀取或執行的輸入與工具：

- **Workspace configuration** — workspace 根目錄的 [config.yaml](config.yaml)。
- **source file** — prompt 給的 `.md` 路徑，相對於 workspace 或絕對路徑皆可；prompt 指名的是一個 skill 時，則是 `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`。
  於 Step 0 解析。
- **keep-English list** — `{skillGroups.common}\references\tw-keep-english.md`。
- **template** — source file 的檔頭引用區所指名的 `-tmp` 檔案，以及 template 的 twin（有的話）。
  Step 1 與 Step 3 拿 source file 和它們比對。
- **Scripts** — `{skillGroups.common}\skills\chinese\scripts\scan_md.py`、`{skillGroups.common}\skills\chinese\scripts\diff_md.py` 與 `{skillGroups.common}\skills\chinese\scripts\check_parity.py`。
- **Header-quote script** — `{skillGroups.common}\scripts\depends_on.py`，`scan_md.py` 與 `check_parity.py` 會載入它；Step 0 檢查它存在。

最後的輸出，人、另一個 skill 或之後的分析會讀它：

- **TW twin** — `<name>-tw.md`，位於 source file 自己的目錄，其中 `<name>` 是 source file 去掉 `.md` 的檔名。
- **Run record** — `database\skill-runs\chinese\{yymmdd}.{N}.yaml`。
- **Step saver** — `{skillGroups.common}\scripts\save_step.py`。

# MUST FOLLOW

- 逐一執行 workflow 的每個 step，並顯示每個 step 的編號。
- **遵守 `run step N` 選擇子**：執行 Step N，然後停止。
  不要執行後續的 step。
  本 skill 不寫 step 檔，所以每個 step 都從 prompt 與磁碟上的檔案重新推導自己的輸入——它做得到，因為 source file、TW twin 與它們的 git history 是任何 step 唯一需要的狀態。
  `run step N` 的執行仍然先取得它的 Run Number 並寫出它的 run record，做法與 Step 0 相同；這時 Step N 就是它的最後一個 step。
- **本 skill 不產出 MD report，也不產出 step 檔。**
  TW twin 是它的輸出；它會寫入的其他檔案只有它的 run record 與 **keep-English list**，而 keep-English list 只用來新增本次執行決定的 term。
  它唯一的另一項寫入，是 Step 4 所做的 commit，而且只在使用者答應時才做。
  `lint_skill.py` 的 rule 13 在 README.md 沒有列出 step 寫的檔時給出 warning，rule 12 在 commit 的 step 前面沒有關卡時讓它 FAIL。
- **step saver** 取得 Run Number 並寫出 run record，如 [save_step.md]({skillGroups.common}/scripts/save_step.md) 所說。
- **只在使用者答應時 commit，而且只 commit 本次執行的檔案。**
  Step 4 在目前所在的分支上，commit TW twin、它的 source file 與 **keep-English list** 中有改動的那幾份——絕不包含其他已暫存或已修改的檔案，也絕不推送、不建立新分支、不改寫既有的 commit。
  沒有先問就做的 commit，會把使用者對來源檔尚未完成的修改，連同 twin 一起寫進歷史紀錄。
- **source file 是唯讀的。**
  絕不編輯、重新排版、重新編號或「修正」它——即使翻譯暴露出它真正的缺陷也一樣。
  回報缺陷，留給使用者處理。
- **拒絕本來就是繁體中文、或本身就是 TW twin 的來源檔。**
  它的 twin 會是一份逐字相同的副本外加一行 pairing line——兩份說同一件事的檔案，終將彼此偏離，而且無從分辨哪一份才是最新的。
  Step 0 會拒絕檔名已經以 `-tw.md` 結尾的檔案；至於語言，由 Step 1 的 `scan_md.py` 決定，而不是讀者的眼睛，它的 verdict 具有約束力。
- **絕不翻譯 kept-English span。**
  換了語言的標題、identifier、旗標、路徑、連結目標或 placeholder token，就不再對得上它所指稱的東西，parity check 也會拒絕它。
- **shared line 從 template 的 twin 照抄，絕不翻譯。**
  它在 twin 中的那一行，就是 Step 1 印出的 template twin 那一行，縮排則跟 source 那一行相同。
  template twin 寫成某個樣子的句子，若在每一份文件裡重新翻譯，每一份都會變成不同的句子；讀者比較填自同一份 template 的兩份文件時，會看到兩種譯法，而 template 原本只想說一條規則。
  找不到、沒有自己的 twin，或自己的 twin 不是 line for line 的 template，不提供任何 shared line：Step 1 會說明原因，每一行都照常翻譯。
  即使 shared line 翻譯了 source file 的一個 glossary term，也照抄它：同一份 template 在每一份文件裡讀起來都一樣，比一份 twin 裡一個 term 保留英文更重要。
- **glossary term 凡是指稱所定義之物，不論是否粗體，都保留英文。**
  同一個字用於一般意義時是散文，要翻譯：在一個定義了 **run** command 的 skill 裡，「run the script」用的是一般動詞。
  不確定某處用法屬於哪一種時，保留英文。
  一個 term 在這一句被翻譯、下一句又保留英文，讀者就分不出哪個中文字才是被定義的那個，glossary 也就不再描述這份 twin。
- twin 在散文中保留英文的 term、決定新 term 的規則，以及新 term 怎麼加入清單，遵守 [tw-keep-english.md]({skillGroups.common}/references/tw-keep-english.md)。
- **在 frontmatter 中，只翻譯 `description` 的值，其他都不翻。**
  `name` 以及其他每一個鍵與值都原封不動複製。
  把譯好的 description 寫成 folded block scalar——`description: >-` 後面接一行縮排的文字——絕不寫成 plain scalar，plain scalar 遇到中文 description 的第一個 `: ` 就會壞掉。
  Step 3 的 `check_parity.py` 會解析 frontmatter，鍵或 `name` 改了是 FAIL，description 寫成別的樣子也是 FAIL。
- **沒有 frontmatter 時，line for line 翻譯。**
  來源檔的每一行恰好變成 twin 的一行，留在同一個行號：英文在哪裡換行，中文就在哪裡換行，絕不合併、拆分或移動任何一行。
  斷行要落在全形標點上或英文字旁邊，絕不落在兩個中文字之間，顯示時那會變成一個空格。
  行數或行的種類不同時，Step 3 的 `check_parity.py` 給出 FAIL，對這樣的斷行給 warning。
- **twin 有 baseline 時，只翻譯 change set。**
  **change set** 沒有列到的 TW twin 每一行都逐字保留，只有 Step 1 的 verdict 是 `FULL` 時才翻譯整份檔案。
  沒改的行再翻一次，就改寫了別人已經讀過的譯文，也讓下一次審查 twin 變成審查整份檔案。
- **讓粗體保持為粗體。**
  碰到標點符號的 `**`，只有在它另一側是空白或標點時，CommonMark 才會把它讀成粗體：`。**` 後面要接空格、標點或行尾，`**「` 前面要是空格、標點或行首。
  否則頁面會直接顯示星號——所以粗體句子要以 `。**` 加一個空格結尾，或把標點放在粗體之外。
  不會顯示成粗體的 `**`，Step 3 的 `check_parity.py` 給出 warning。
- **把 TW twin 寫成不帶 BOM 的 UTF-8**，使用建立檔案的工具——就地更新時，則使用編輯檔案的工具。
  絕不透過 PowerShell 的雙引號字串輸出它：反引號是 PowerShell 的跳脫字元，所以每一個 inline-code span 兩側的反引號都會默默改寫文字（`` `r `` 變成 CR、`` `n `` 變成 LF，其他的則失去反引號）。
  帶 BOM 的 twin，Step 3 的 `check_parity.py` 給出 FAIL。
- **標點符號跟隨它所在片段的語言。**
  中文散文使用全形標點（`，` `。` `（）` `、`）；kept-English span 則完全保留它的 ASCII 標點。
  破折號 `—` 在中文散文中變成 `——`，在 kept-English span 中仍是 `—`。
  表格列以外，半形的 `,` `;` `:` `?` 或 `!` 緊貼中文字時，Step 3 的 `check_parity.py` 會給 warning。
- **英文與中文之間留一個空白。**
  英文詞、數字、inline-code span 或 placeholder token（`{PLACEHOLDER}`、`{variable}`）緊貼中文字時，中間留一個空白；緊貼全形標點時不必留。
  兩個中文字之間永遠不留空白，中間隔著粗體標記也一樣——所以 placeholder 填入的若是中文，它在 template 裡前後的空白要一併拿掉。
  Step 3 的 `check_parity.py` 會對每一處給 warning。
- **在 skill 停止之前，顯示 TW twin 與 run record 的路徑。**
  只顯示這兩個路徑，不要顯示它們的內容。
  把這兩個路徑寫成點一下就能開啟的 Markdown 連結。
  不要寫成 inline code 或純文字。
  - **run record** 要用從 workspace 起算的連結目標。
    以正斜線作為其中的分隔符號。
    例如：`[{yymmdd}.{N}.yaml](database/skill-runs/chinese/{yymmdd}.{N}.yaml)`。
  - 每一次執行都要這樣做，只有一個 step 的執行也一樣。

# Prompt Examples


## Prompt 1

```
/chinese
skill-groups\common\skills\check-skill\SKILL.md
```

## Prompt 2

```
/chinese
check-skill
run step 3
```

## Prompt 3

```
把 check-skill 的 SKILL.md 翻譯成繁體中文存成 SKILL-tw.md，章節名稱和 terminology 保留英文
```

## Prompt 4

```
/chinese
skill-groups\common\skills\gen-rsdc-app\assets\RSDC-App-tmp.md
```

# Workflow

## Step 0 - Warmup

- 找出 `{python}`，也就是 workspace 根目錄的 `.venv` 裡的 Python。
  macOS 與 Linux 上它是 `.venv/bin/python`，Windows 上是 `.venv\Scripts\python.exe`。
  後面 step 的每個 script 都以 `{python}` 執行：Step 1 與 Step 3 的 script 會 import `PyYAML`，而 `diff_md.py` 會執行 `git`。
  每個指令都在新的 shell 裡執行，新的 shell 不會沿用另一個指令啟動的 `.venv`。
  workspace 沒有 `.venv` 時，停下來。
  請使用者照 `common` skill group 的 forge-setup.md 第 3 步建立它。

- 讀取 [config.yaml](config.yaml)，也就是 workspace 根目錄的設定檔，並找出這個值：
  - **`skillGroups`**：從群組名稱到其 skills 根目錄的對應表。
    沒有路徑的 skill 名稱是 `{skillGroups[<group>]}\skills\<skill-name>\SKILL.md`，本 skill 的目錄是 `{skillGroups.common}\skills\chinese\`。
  - 把本 `SKILL.md` 中的每一個 `{python}`、`{skillGroups.common}` 與 `{skillGroups[<group>]}`，換成你找到的值。
    指令中與每一個連結目標中也要這樣做。
  - 如果 `config.yaml` 不存在，或缺少 `skillGroups`，就停止，並請使用者提供。

- 本 skill 不呼叫任何 Azure DevOps API，也不需要 `ADO_PAT`——它只讀寫本機檔案。
  絕不索取憑證。

- 執行 workflow 之前，確認下列 script 與檔案都在。
  - `{skillGroups.common}\skills\chinese\scripts\scan_md.py`
  - `{skillGroups.common}\skills\chinese\scripts\check_parity.py`
  - `{skillGroups.common}\skills\chinese\scripts\diff_md.py`
  - `{skillGroups.common}\references\tw-keep-english.md`
  - `{skillGroups.common}\scripts\depends_on.py`——`scan_md.py` 與 `check_parity.py` 用它讀取 source file 的檔頭引用區。

- prompt 符合 **Prompt Examples** 中的某一個例子。
  解析它，並找出這些項目：
  - **source file**（必要）：一個 `.md` 檔的路徑——相對於 workspace 或絕對路徑皆可，如 Prompt 1 與 Prompt 4——或一個單獨的 skill 名稱，代表那個 skill 的 `SKILL.md`，在每一個 `skillGroups` 根目錄下尋找 `<root>\skills\<name>\SKILL.md` 來解析。
    一個名稱若在不只一個根目錄下都找得到，就是有歧義：列出所有符合的項目並詢問是哪一個，絕不直接挑第一個。
  - **`run step N`**（選用）：放在結尾的 step 選擇子。

- 如果缺少必要的輸入，請使用者提供。
  本 skill 絕不提供檔案清單讓人挑選——prompt 沒有指名任何檔案時，請使用者輸入路徑或 skill 名稱，並等待回答。

- 確認 source file 存在；遇到下列情況時停止並說明哪一項檢查失敗，而不是照樣翻譯：
  - 檔名不是以 `.md` 結尾——本 skill 只翻譯 Markdown；
  - 檔名以 `-tw.md` 結尾——它本身已經是 TW twin，它的 twin 只會是一份副本；
  - 它是一份 `SKILL.md`，而它的 YAML frontmatter 無法解析出 `name` 鍵——這樣的檔案不是 skill；
  - 它以一段無法解析的 frontmatter 開頭——twin 的 frontmatter 就無法拿來與它比對。

- 推導 TW twin 的路徑：source file 自己的目錄，加上在 `.md` 前面插入 `-tw` 的檔名。
  若該檔已存在，先說明；要就地更新還是覆寫，由 Step 1 決定。

- 保存 canonical skill invocation，讓後續的 step 可以參照它。

- 以 **step saver** 取得 Run Number 並寫出 run record：`{python} {skillGroups.common}/scripts/save_step.py --skill chinese --new-run --prompt "<canonical skill invocation>" --model "<model>"`。

- 顯示解析出的 source file 路徑與 TW twin 路徑。

- 以 **step saver** 更新 run record。


## Step 1 - Inventory the Kept-English Spans and the Changes

- 以 `--file` 與 `--keep` 參數執行 script `scan_md.py`。
  - `--file`：Step 0 解析出的 source file。
  - `--keep`：**keep-English list**。
  - 範例：`{python} {skillGroups.common}/skills/chinese/scripts/scan_md.py --file "skill-groups/common/skills/check-skill/SKILL.md" --keep "{skillGroups.common}/references/tw-keep-english.md"`

- script 把清冊印到 **stdout**，不寫任何檔案：
  1. 檔案是否有 frontmatter、能否解析，以及它帶有哪些鍵。
  2. 每一行 `#` / `##` / `###` 標題，依序列出，並附行號。
  3. fenced code block 的數量，以及每一條 fence 的行號。
  4. 每一個 inline-code span（去除重複），以及每一個 **glossary term**——只從兩個 TERMINOLOGY 節與名為 Terminology 的節讀取，所以 MUST FOLLOW 底下以粗體開頭的規則不會被誤認為 glossary term。
  5. 每一個 Markdown 連結與 wiki link（`[[name]]`），列出顯示文字與目標。
  6. 每一個 `{PLACEHOLDER}` token 與每一個 `{placeholder}` token。
     已停用寫法的 placeholder 兩者都不是：一則警告會列出它，並附上在 source file 與其 twin 中轉換它的指令。
  7. 每一個表格區塊的欄數。
  8. 散文中用到的每一個 **keep-English list** term，以及出現次數。
  9. 形狀：twin 是否以 **line for line** 寫成；若是，它的 pairing line——第一節之上連到某個 `-tw.md` 檔的那一行，以及 twin 同一行要連回的目標——或說明沒有這一行。
  10. **template**：檔頭引用區指名的 `[[name]]`、它與它的 twin 在哪裡找到，以及 source 中的每一個 **shared line**——它的行號與 template twin 對它的寫法——或說明檔頭引用區沒有指名 template，或它指名的 template 為什麼不提供 shared line。
  11. 散文中 CJK 字元的比例、帶有 CJK 的標題行數、`description` 是否帶有 CJK，以及 `translatable` 或 `ALREADY-CHINESE` 的 **verdict**。
      fenced block 與 inline-code span 不列入計算，所以只是引用了一段中文字串的英文檔案不會被它誤判。

- **若 script 以 `2` 結束，它的 verdict 是 `ALREADY-CHINESE`——就在這裡停止本 skill。**
  回報它印出的比例，並說明來源檔不需要翻譯；不要進入 Step 2，也不要寫 TW twin。
  以 `0` 結束表示 `translatable`，執行繼續。

- 閱讀印出的清冊。
  它列出的每一項都是 kept-English span；以其他形式的 glossary 定義的 **glossary term** 也是，只是 script 看不到——要閱讀檔案去找。
  除此之外都不是：兩者皆非的字詞就是散文，要翻譯。

- 以 `--en` 與 `--tw` 參數執行 script `diff_md.py`。
  - `--en`：Step 0 解析出的 source file。
  - `--tw`：Step 0 推導出的 TW twin 路徑。
  - 範例：`{python} {skillGroups.common}/skills/chinese/scripts/diff_md.py --en "skill-groups/common/skills/check-skill/SKILL.md" --tw "skill-groups/common/skills/check-skill/SKILL-tw.md"`

- script 從 git 讀取 **baseline**，印到 **stdout**，不寫任何檔案：
  1. 形狀：line for line，或逐個標題比對。
  2. baseline 的 commit、日期與主旨——或說明沒有 baseline，以及原因。
  3. **change set**：以 line for line 寫成的 twin，是每個 hunk 的來源行，以及它們所取代的 twin 行、或要接在其後的 twin 行；逐個標題比對的 twin，是每一組要整節翻譯的各節、它們所取代的 twin 各節或要接在其後的 twin 行，以及 frontmatter 是否改動。
  4. `UNCHANGED`、`INCREMENTAL` 或 `FULL` 的 verdict。

- 依 verdict 行事：
  - `UNCHANGED`——TW twin 已經翻譯了來源檔目前的樣子。
    說明這一點；Step 2 不寫任何東西。
  - `INCREMENTAL`——Step 2 只翻譯 change set。
  - `FULL`——沒有可以據以更新 twin 的 baseline：還沒有 twin、它不在 git 裡、它有自己尚未 commit 的修改，或在它上一次 commit 時就沒有與來源檔對齊。
    還沒有 twin 時，直接繼續。
    twin 已存在時，說明它為何無法就地更新，並詢問是否以整份翻譯覆寫它；拒絕就結束這次執行，什麼都不寫。
    原因是 twin 自己尚未 commit 的修改時，說明先 commit 就能保住那些修改，而下一次執行也就只會翻譯改動的部分。

- 顯示清冊的簡短摘要：標題數、fence 數、term 數、keep-English term 數、連結數、表格數、shared line 數，以及 twin 是否以 line for line 寫成——還有 verdict，以及它留下多少行或多少節要翻譯。

- 以 **step saver** 更新 run record。


## Step 2 - Translate into the TW Twin

- 讀取 **keep-English list**，以及 source file——整份翻譯時讀全部，就地更新時讀 change set 及其周圍的各行。
  以 Step 1 的清冊作為 kept-English span 的清單，並以它的 verdict 決定這個 step 做什麼：`UNCHANGED`，什麼都不做，這個 step 就此結束；`INCREMENTAL`，進行下方的就地更新；`FULL`，建立下方的整份 twin。

- 下列規則適用於後續的每一個指示：
  - **只翻譯散文。**
    每一個 kept-English span，以及每一個章節引用——`§2.3`，以及在照 **template** 填寫的檔案中單獨的 `2.3`——都逐字照搬。
  - **每一個 shared line 都照抄** template 的 twin，照 Step 1 印出的樣子、縮排跟 source 那一行相同，不翻譯——就地更新與完整建立時都一樣。
  - **glossary term 凡是指稱所定義之物，不論是否粗體，都保留英文**，同一個字用於一般意義時則翻譯。
    `description` 也不例外：它當作 term 使用的 term，在那裡同樣保留英文。
  - **keep-English list 上的每一個 term 都保留英文**，只要它是以清單所給的意思使用。
    清單上沒有的 term，就套用清單的規則；若它保留英文，就在這個 step 結束前，照清單的「Adding a term」一節把它加入清單。
  - **照抄技術用字。**
    source 的一行 `> Technical words: a, b.`，在 TW twin 中寫成 `> 技術用字：a、b。`：相同的字，順序與大小寫都相同，不翻譯。
  - **不新增、不刪除、不合併、不拆分、不重排任何東西。**
    來源檔的一個條列項目變成 twin 的一個條列項目，一個編號項目變成一個編號項目，一個段落變成一個段落，順序相同——沒有 frontmatter 時，一行也變成一行。
    frontmatter 底下的 pairing line 是唯一允許的新增——不加譯者註，不加額外解釋，也不替讀起來彆扭的論述做整理。
  - **強調保留在來源檔放置的地方。**
    加粗的警告仍然加粗，落在承載同樣份量的中文字上，並且寫成頁面仍會顯示為粗體的樣子。
  - 若一句話無法在不改變其主張的情況下譯出，就把英文 term 留在句中，圍繞它翻譯，而不是改寫那個主張。

- verdict 是 `INCREMENTAL` 時，就地更新 TW twin：
  - 只翻譯 change set 指名的部分，遵守上方的每一條規則，以及下方建立 TW twin 的各點中、它碰到的每一點——改動過的文件標題照樣逐字照搬，改動過的 pairing line 仍然連回 source file。
  - **Line for line**：每個 hunk 的每一行來源行各給 twin 一行，放在 change set 指定的地方——取代它指名的 twin 行，或接在它指名的 twin 行之後。
    沒有來源行的 hunk，就刪除它指名的 twin 行。
  - **逐個標題比對**：把每一組的來源各節整節翻譯，標題也包括在內——來源檔沒改的每一句，都保留 twin 原本的寫法——放在它指名的 twin 各節的位置，或接在它指名的 twin 行之後。
    change set 說 `description` 改了時，重新翻譯它；frontmatter 其他改動過的鍵則照搬。
  - 先讀每一處改動周圍的 twin 各行，讓 twin 已經譯過的 term，在新加入的行裡也譯成一樣。
  - 每一處改動都用編輯檔案的工具進行，其他每一行維持原樣——就地更新時，絕不重寫整份檔案。

- verdict 是 `FULL` 時，建立 TW twin：
  只從 source file 建立它：每一行都重新翻譯，不照抄舊 twin 的任何一行，因為沒有 baseline 告訴你它的哪些行還與 source 一致。
  讀舊 twin 只為了看它怎麼譯一個 term。
  1. **Frontmatter**——只在 source file 有 frontmatter 時。
     `name` 以及其他每一個鍵與值都不變；`description` 的值要翻譯，寫成 folded block scalar（`description: >-` 加上一行縮排的文字）。
     沒有 frontmatter 的來源檔，twin 也沒有 frontmatter。
  2. **Pairing line**——有 frontmatter 時：緊接在它底下的一行，以檔名連回 source file，並聲明任一邊改了某節，另一邊必須在同一次執行中一起改。
     沒有 frontmatter 時，什麼都不新增：Step 1 在 source file 中找到 pairing line 的話，就在它自己的行號上翻譯它，並把它的連結指向 Step 1 印出的目標——同一個目標，把 `-tw.md` 換成 `.md`——那一行上的其他連結維持原樣。
  3. **標題**——每一行 `#` 標題都逐字照搬，包括它的層級、編號與用字，文件標題也一樣。
     被覆寫的 TW twin 若在文件標題上還帶著 `（繁體中文）` 後綴，就把它拿掉：檔名已經說明哪一份是 twin，標題不同，只是多一個每支檢查程式都得放過的例外。
  4. **Fenced block**——逐字照搬，fence 標記與內容都一樣。
     prompt 範例就是使用者要輸入的內容；翻譯它，它就不能用了。
  5. **連結**——目標絕不改變，pairing line 上的那個連結除外。
     顯示文字只有在它是散文時才翻譯；顯示文字若是檔名或標題名稱，就維持原樣。
  6. **表格**——欄數相同，表頭儲存格保留英文。
     儲存格中的字面 `|` 要跳脫成 `\|`，否則它會默默多出一欄。
  7. **散文**——翻譯成繁體中文，kept-English span 留在中文句子裡，緊貼中文字的那一側留一個空白。
  8. **各行**——沒有 frontmatter 時，來源檔的每一行對應 twin 的一行，留在同一個行號，依 MUST FOLLOW 的規定換行與斷行。

- 以不帶 BOM 的 UTF-8，把 TW twin 寫到 Step 0 推導出的路徑，使用建立檔案的工具。

- 顯示 TW twin 的路徑，以及翻譯了多少行或多少節。

- 以 **step saver** 更新 run record。


## Step 3 - Parity Check

- 以 `--en`、`--tw` 與 `--keep` 參數執行 script `check_parity.py`。
  - `--en`：Step 0 解析出的 source file。
  - `--tw`：它旁邊的 TW twin。
  - `--keep`：**keep-English list**。
  - 範例：`{python} {skillGroups.common}/skills/chinese/scripts/check_parity.py --en "skill-groups/common/skills/check-skill/SKILL.md" --tw "skill-groups/common/skills/check-skill/SKILL-tw.md" --keep "{skillGroups.common}/references/tw-keep-english.md"`

- script 為每一項比對在 **stdout** 印出一行，任何一項失敗就以非零值結束：
  1. frontmatter：source file 有 frontmatter 時，兩份都能解析、帶有相同的鍵、持有相同的 `name`，而且來源檔有的 `description` 在 twin 中不是空的，並寫成 folded block `description: >-`，template 的 placeholder 除外；source file 沒有時，twin 也沒有。
  2. 標題行完全相同，順序也相同，文件標題也一樣——標題是 kept-English span，所以以逐字相等作為判準。
     舊 twin 的文件標題若還以 `（繁體中文）` 結尾，會通過，但附一則警告。
  3. fence 的數量相等，而且是偶數——奇數表示有一個區塊從未關閉——每一個區塊也都逐字相同。
  4. 表格數量相符，每個表格的欄數也相符；比對每一列之前，先去掉跳脫的 `\|`。
  5. pairing line。
     有 frontmatter 時，TW twin 在第一個標題之上帶有一個連回 source file 的連結——這是 twin 唯一可以有、而來源檔沒有的連結。
     沒有 frontmatter 時，若 source file 的開頭連到某個 `-tw.md` 檔，twin 的同一行就要連回同一個目標，只是把 `-tw.md` 換成 `.md`。
     不論哪一種，script 都會先把 pairing line 的連結放到一邊，再比對其餘的連結。
  6. 其餘的連結目標（包括 wiki link 的 `[[name]]`）一對一相符，順序相同。
  7. 每一節都含有來源檔的每一個 inline-code span，次數不少於來源檔，也沒有來源檔沒有的 span。
     它們以段落為單位讀取、單向計數：跨兩行的 span 仍是同一個 span，中文在英文說「which」的地方重複一個名稱也不會漏掉什麼；twin 次數較少的 span，或只有 twin 才有的 span，就是被漏掉或被翻譯了。
     pairing line 不列入比對，來源檔中指名 twin 的 span，與 twin 中指名來源檔的 span 視為同一個。
  8. 每一節的章節引用都與來源檔相同：`§2.3`，以及在填寫自 **template** 的檔案中，不帶 § 的 `2.3`。
  9. 來源檔中的每一個 `{PLACEHOLDER}` token 與每一個 `{placeholder}` token 都出現在 twin 中，而且兩份檔案都沒有已停用寫法的 placeholder。
  10. 每一節的條列項目與編號項目數量相符——這項檢查抓得到翻譯途中掉了一個條列項目的情形，那樣的譯文讀起來完全通順，其他每一項比對也都看不出來。
  11. 每一個 **glossary term** 在 twin 中粗體的次數，至少與來源檔一樣多。
      粗體標示 term，所以次數變少，就是有 term 被翻譯了。
  12. 技術用字：任一份檔案有這一行時，source file 在 fence 外的第一行 `> Technical words:`，與 twin 的第一行 `> 技術用字：`，列出相同的字，順序與大小寫都相同，在 twin 中以 `、` 分隔、以 `。` 結尾。
      只有一邊有的字或行，或少了 `。`，就是 failure，因為 twin 不經過 STE 檢查。
  13. **line for line**，在 source file 沒有 frontmatter 時：行數相同，每一個行號上的行種類也相同——空行、標題、fence 內的行、表格列、引用、某個縮排下的條列或編號項目，或某個縮排下的文字。
  14. twin 能以 UTF-8 解碼，而且不帶 BOM。

- 它也會為 twin 中未加粗使用次數少於來源檔的每一個 **glossary term** 印出一行 `[WARN]`。
  警告不會讓執行失敗，因為同一個字可能是被正確翻譯的一般用字。
  閱讀來源檔中該 term 未加粗的用法：一般用字被翻譯是對的；term 被翻譯就是不相符，要像其他不相符一樣修正。
  共用行裡的用法保留 template 的 twin 的譯法，不算不相符。

- 它也會為 **keep-English list** 標記、而它在 twin 散文中找到的每一個譯法印出一行 `[WARN]`，並附上所在的行。
  逐一閱讀：被標記的字用來指稱清單上的 term，就是不相符，要像其他不相符一樣修正；同一個字用在講別的事的句子裡，則是對的，維持原樣。

- 它也會為 twin 中每一行含有頁面會顯示成星號的 `**` 的行印出一行 `[WARN]`，並附上周圍的文字。
  依 MUST FOLLOW 的說明逐一修正，除非來源檔是刻意顯示同樣的星號。

- source 沒有 frontmatter 而且指名了 **template** 時，每一個 **shared line** 的寫法都與 template twin 相同，它會印出一行 `[PASS]`；否則為每一個不同的印出一行 `[WARN]`，並附上 template twin 的寫法：照抄它。
  不提供 shared line 的 template 也會印出一行 `[WARN]`，說明原因——一行都沒有檢查。

- 它也會為 twin 中英文緊貼中文字、中間沒有空白的每一行——inline-code span 與 placeholder token 都算英文——以及兩個中文字之間有空白的每一行（中間隔著粗體標記也算），各印出一行 `[WARN]`。
  依 MUST FOLLOW 的說明逐一修正。

- 它也會為 twin 中表格列以外、半形的 `,`、`;`、`:`、`?` 或 `!` 緊貼中文字的每一行，以及以中文字結尾、而同一段落的下一行以中文字開頭的每一行，各印出一行 `[WARN]`。
  依 MUST FOLLOW 的說明逐一修正：用全形標點，並在全形標點處或英文字旁斷行。

- 在 Step 2 就地更新了 TW twin 的那次執行中，再以同樣的 `--en` 與 `--tw`，加上 `--verify`，執行 script `diff_md.py`。
  它檢查 **change set** 之外的每一行或每一節，是否仍逐字是 baseline twin 的內容，有一處不是就以 `1` 結束：`[FAIL]` 指出 Step 2 應該保留的一行或一節，而 `git show <baseline>:<twin path>` 會印出 baseline twin，可以從中還原。
  在 `run step 3` 下沒有執行 Step 2，所以不做這項檢查。
  - 範例：`{python} {skillGroups.common}/skills/chinese/scripts/diff_md.py --en "skill-groups/common/skills/check-skill/SKILL.md" --tw "skill-groups/common/skills/check-skill/SKILL-tw.md" --verify`

- 若任一支 script 以非零值結束，逐一回報每個不相符之處及其所在的行，修正 **TW twin**，並重新執行這個 step 直到通過。
  **修正 twin，絕不修正 source file。**

- 若某個不相符之處其實是 source file 本身的缺陷——一個未關閉的 fence、一列欄數不對的表格、一個已停用寫法的 placeholder——就直接說明，不動來源檔，並回報為需要使用者另外執行一次來修正的事項。

- 顯示 parity 的結果。

- 以 **step saver** 更新 run record。


## Step 4 - Offer to Commit

- 只有在本次執行有東西可以 commit、而且 twin 沒有問題時，才提議 commit。
  遇到下列情況時跳過這個 step，並說明原因：
  - Step 2 什麼都沒寫——Step 1 的 verdict 是 `UNCHANGED`；
  - source file 不在 git repository 裡，或 git 忽略它——`git check-ignore <file>` 會印出它的路徑；
  - TW twin 沒有通過 parity check——在完整的執行中看 Step 3 的結果；在 `run step 4` 下，先執行 Step 3 的 `check_parity.py` 指令。

- 為涉及的每一個 repository，列出它的 commit 會包含什麼，此外什麼都不包含：
  - TW twin；
  - source file，在 git 顯示它有改動時——twin 現在翻譯的正是那些修改；
  - **keep-English list**，在本次執行有在其中新增 term 時。
    在 `run step 4` 下無從得知這一點，所以 git 顯示它有改動時，就問一下。
    它位於 `{skillGroups.common}` 的 repository，不一定是 twin 所在的 repository：這時每一個 repository 各自 commit。

- 詢問使用者是否要 commit，並為每一個 repository 列出它的檔案、它的分支、commit 的主旨，以及那裡已經暫存、但這次 commit 不會包含的其他東西。
  commit 中有檔案帶著本次執行沒做的改動時，要明白說出來——例如使用者可能還不打算 commit 的來源檔修改，或 keep-English list 中先前加入的 term。
  - 主旨依照該 repository 最近的主旨，以 `git log -5 --format=%s` 讀取：最近的主旨寫的是改動的 skill 或文件名稱時，這次就寫 source file 所屬的那一個。

- 使用者答應時，對每一個 repository：
  - 先 `git add` 每一個 git 還不認得的新檔案，再以 `git commit -m "<subject>" -- <files>` 只 commit 列出的檔案，讓其他已暫存的東西仍然留在暫存區、不進入這次 commit。
  - 絕不 `git commit -a`，絕不推送、改寫上一個 commit、建立或切換分支，也絕不略過該 repository 的 hook。
    hook 拒絕 commit 時，回報它的輸出，這個 step 就停在那裡。

- 使用者拒絕時，什麼都不 commit，並說明下一次執行會發現 twin 帶著尚未 commit 的修改，所以在它 commit 之前，無法就地更新它。

- 以 **step saver** 更新 run record，加上 `--last`，因為它是最後一個 step。

- 顯示每一個 commit 的 hash 與主旨，或說明什麼都沒有 commit，最後以可點擊的 Markdown 連結呈現 TW twin 與 run record 的路徑作結。
