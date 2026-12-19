# Checking Criteria

> [[README-tmp]]  `2026-11-28`  `d286787c0562`
> [[skill-writing]]  `2026-11-29`  `3896781eec79`

`check-skill` 這個 skill 所套用的判準。
**判準歸本檔案所有**——每一項 check 要找什麼，以及 issue 與 recommendation 的分界落在哪裡。
執行它們的 workflow 歸 `SKILL.md` 所有：哪一項 check 會跑、它讀什麼、它寫什麼。
要新增或修改某條判準，改的是本檔案，絕不是改某個 step。

只讀本次執行所選 check 對應的段落。
每一項 check 帶一個編號，其下每一條判準則以 `<check>.<n>` 定址——`1` 是整項 `Template alignment` check，`1.3` 只指它的第三條。

## Rules that apply to every check

- **把每一項 finding 分類為 issue 或 recommendation。**
  **issue** 違反了 checked skill 所承諾的契約——它的 template、它的 `config.yaml`、它自己的 description、它自己的 glossary，或必須接受它的那個 skill loader 的限制。
  **recommendation** 照現況能運作、但偏離參考基準；它永不阻擋，作者可以拒絕。
- **註明檔案與行號，並引述違規文字。**
  無法釘到行號的 finding 不可回報——絕不從某個 skill 的名稱、年紀或名聲去推斷違規。
- **絕不自行編造值。**
  每一項結論都要以該 step 所指名的輸入為依據。
  若從現有文字無法判斷，把它記為 `unknown` 並說明原因，而不是用猜的。
- **一項事實的 `region` 決定它是否被判定。**
  只判定 `body` region：出現在 `frontmatter` 或 `prompt_examples` 的字面路徑或平白行文，是在看不到 config 或 glossary 的情況下寫的，屬於刻意為之。
  唯一的例外是主體*就是* frontmatter 的那項 check——`Description accuracy` 讀的正是 `description` 欄位本身。
- **來自 `SKILL.md` 以外檔案的事實不帶 region。**
  它改帶的是 `file`、`kind`（`script`、`reference`、`template`、`twin`、`skill config`、`doc`、`other`）以及 `backticked` / `fenced` / `commented` 旗標，而正是這些旗標在說明該路徑是被*使用*還是僅被*展示*。
  `readme_shape` 與 `dataflow` 事實屬於該 skill 的 `README.md`：它們的行號都是那份檔案的行，針對它們的 finding 引用的是 `README.md`。

## 1. Template alignment

**Why it exists** — 把 template 能回答的那一個問題——形狀——單獨拉出來，讓行文讀起來無懈可擊的 skill 中的結構缺陷依然會被回報。

兩份 template 是參考基準——`SKILL-tmp.md` 對應 `SKILL.md`，`README-tmp.md` 對應 `README.md`——**不是緊身衣**。
skill 可以正當地省略它不需要的 template 區段——沒有別的 skill 讀它輸出的 skill 中的 Handoff file 行、不執行任何 script 的 skill 中的 `.venv` 行。
只有在該 skill 明顯需要時，才回報缺少的區段。

1. **Frontmatter** — 它是否能解析為 YAML、`name` 是否與目錄名稱相符、是否有非空的 `description`，以及兩者是否都在 skill loader 所載明的限制之內（[VS Code: Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)）——`name` 最多 64 個字元，且只能由小寫字母、數字與連字號組成；`description` 最多 1024 個字元？
   請讀 `name_chars`、`name_charset_ok` 與 `description_chars`。
   frontmatter 是否能解析為 YAML，由 `lint_skill.py` rule 17 判定：**lint.txt** 裡 rule 17 的每一行 `[FAIL]` 都是 issue，因為這時 loader 找不到該 skill，或讀到不同的 description。
   **超過限制就是 issue，不論該 skill 其餘部分讀起來多好**：loader 會略過該 skill，既不報錯、也沒有任何診斷訊息，因此它永遠不會出現在可用的 skill 之中、根本無法被選取——而一份其餘部分都合乎格式的檔案，不會給其他任何判準留下可抓的東西。
   在這些限制之外，只檢查是否存在與結構——**絕不評斷 description 說了什麼**。
2. **Required headings** — `required_headings` 所列的每個標題是否都存在於 `SKILL.md`、且依 template 的順序排列，`readme_shape.required_headings` 所列的每個標題是否都存在於 `README.md`、且依 README-tmp.md 的順序排列，並位於以該 skill 名稱為題的標題之下？
   那些是兩份 template 自己的標題，因此以它們為準判斷，絕不以記憶中的清單為準。
   請讀 `missing_headings`，以及 `readme_shape.missing_headings`、`heading_order_ok` 與 `title_is_skill_name`。
   只要各 step 倚賴了該 skill 從未定義的名詞——這幾乎總是如此——缺少 `# TERMINOLOGY` 或 `# DEDICATED TERMINOLOGY` 就是 issue；只有完全沒有自身領域詞彙的 skill 才可以省略 dedicated 那一節。
   對任何會寫出 MD report 或 step 檔的 skill 而言，缺少 `# CONFIGURATION` 是 issue，因為它們的路徑沒有別的地方可放。
   **沒有 `README.md` 的 skill（`readme_shape.has_readme: false`）在這裡只算一項 issue，而不是缺幾節就算幾項**：它的 Dataflow、Step Purposes 與哪些檔案要隨它一起改，都沒有別的地方可放，check 6 也沒有東西可判定。
   對每一個 skill 而言，`README.md` 缺少 `## Dataflow` 都是 issue，理由見 check 6。
   `README.md` 缺少 `# Overview` 在這裡是 issue；這一章的內容由判準 23 判斷。
3. **Glossary placement** — `terms_defined_in_configuration` 是否指出某個由 `# CONFIGURATION` 加以定義、而非僅僅給出路徑的 term？
   `# CONFIGURATION` 承載具體值；glossary 擁有定義。
   `- **X** — <path>` 這樣的行放在那裡是正確的；`- **X** — <what X means>` 這樣的行則屬於 `# TERMINOLOGY` 或 `# DEDICATED TERMINOLOGY`。
   只給一個檔案的行以檔名為名稱，例如 `- **DFD.md** — <path>`；給另一個 skill 的 `SKILL.md` 的行加上 skill 目錄，例如 **chinese/SKILL.md**：這樣兩個 skill 給同一個檔案的就是同一個名稱。
   同一個檔案用不同的名稱，例如 **DFD notation**，是 recommendation，它的修正是在 `# CONFIGURATION` 以及用到它的每個 step 裡改名。
   給多個檔案或一個目錄的行，例如 Working Dir 那一行，保留它自己的名稱。
   `# TERMINOLOGY` 或 `# DEDICATED TERMINOLOGY` 裡代表一個 script 或一個資料檔的 term，名稱也用檔名，例如 **gate.py** 或 **review.html**；用別的名稱也是 recommendation。
   若檔名也會指同一個 skill 的另一個檔，例如 imp-app 的 `assets\config.yaml` 與 workspace 的 `config.yaml` 並存時的 **skill config**，名稱是一個 role 或 component 的名稱，例如 imp-app 的 **mountable handler**，或同一個 skill 的 rule doc 或 script 的訊息也用這個名稱，例如 imp-app 的 **lifecycle record**，名稱就保留自己的寫法，不是 finding。
   這樣的定義是 recommendation：skill 照樣能執行，但定義歸 glossary 所有，第二份定義會和第一份漸行漸遠。
   `# CONFIGURATION` 的各行照 template 的順序：工具、Working Dir 那一行、最後的輸出；順序不對的行，例如輸出之中的 template，是 recommendation。
   它給出 step 用到的每個工具，例如 script、reference 或另一個 skill，即使只有一個 step 用到它也一樣。
   step 以路徑指名、`# CONFIGURATION` 卻沒有給出的工具，是 recommendation：修法是補上它的那一行，並在 step 裡用粗體的檔名；Step 0 檢查檔在不在時寫的路徑，不是 finding。
   working data 那一組中的 Working Dir 行，由判準 15 判斷。
4. **MUST FOLLOW contract** — 它是否宣告了逐步執行規則，以及它的輸出契約（MD report / step 檔，或明確聲明兩者皆不產出）？
   少了這一點，Step N 的第一次存檔就沒有 `--prompt` 也沒有 `--model`，run record 也不會記下這個命令：這是 issue。
   它是否也以 SKILL-tmp.md 的形式，為規則適用於整次執行的每一份 reference 給出 Obey 行，例如 `Obey [run-data-rules.md](…) for the Run Number, …`？
   兩個以上的 step 遵循一份 reference，或它有一條規則在每個 step 都適用時，它的規則就適用於整次執行，例如 c4 的 c4-modeling-rules.md：c4 的 Step 1 到 4 遵循它，而它只讀 app 原始碼的規則在每個 step 都適用。
   沒有 Obey 行的 reference 是 recommendation：step 仍可寫出它的名稱，但沒有一行告訴執行這些規則在每個 step 都適用，撰寫者就會把它們抄進 `# MUST FOLLOW`，而這由判準 4.4 回報。
   只有一個 step 為了自己的工作而讀的 reference，例如 check-skill 的 Step 3 套用的判準，不需要 Obey 行。
   no-forward-reference 規則與 script 與判斷之分的規則不在這裡宣告：[skill-writing.md](skill-groups/common/rules/skill-writing.md) 為每一個 skill 收錄它們，判準 7 在各個 step 本身判定前者，判準 12 判定後者的回答。
   每個 step 是否都以 save_step.py 存檔，而每條結束一次執行的路徑，最後一個 step 是否以 `--last` 存檔？
   沒有任何 step 執行 save_step.py 的 `# Workflow`，由 `lint_skill.py` rule 15 判定：**lint.txt** 裡 rule 15 的每一行 `[FAIL]` 都是 issue。
   請讀 `template_shape.step_saves`：每個 step 的區段裡存檔的每一行（`saver_lines`），也就是以粗體寫出 **save_step.py** 或 **step saver** 的行、給出帶 `--new-run` 或 `--step` 的 save_step.py 命令的行，或是 ``- Save `step_N.yaml` with save_step.py`` 這一行；那一行或縮排在它底下的行是否給了 `--last` 或 `--stopped`，以及其中是否有一行給了 `--last`（`has_last`）。
   Workflow 說出路徑在哪裡結束：在它的最後一個 step、在 command 把一次執行導向它且結束這次執行的 step，例如 imp-app 每個 command 的 step，以及在最後一個 step 之後、再存一次已完成的執行的 step，例如 check-skill 的 Step 6。
   沒有存檔的 step，與沒有 `--last` 的路徑最後一個 step，都是 issue：[save_step.md](../../../scripts/save_step.md) 在存檔給出 `--last` 之前，都把執行記成 `stopped`，所以 run record 會說一次完整的執行停下了，或說一次執行停在它已經跑過的 step。
   帶 `--stopped` 的存檔讓執行在路徑結束之前停下，不需要 `--last`。
   一個 step 要執行自己寫 run record，例如 `result: stopped`、`stopped_at` 或 `end`，而不是用 save_step.py 寫，就是 issue：record 會留著上一個存檔的 step 的 `stopped_at`，也沒有原因，因為只有帶 `--stopped` 的存檔才會寫下它們。
   只說明 save_step.py 會在 run record 寫什麼的行，不是這種 step。
   只從 save_step.py 取得 Run Number 或 `{K}` 的行，例如用 `--next-k`，不是這個 step 的存檔。
   只描述 save_step.py 的行，或在 Step 0 給出它的路徑的行，不在 `saver_lines` 裡；一個 step 用別種寫法存檔時，先讀它的區段，再報告它沒有存檔。
5. **Step 0 - Warmup** — 它是否存在、是否命名為 `Warmup`，以及是否解析了後續 step 實際會用到的所有東西？
6. **Step numbering** — `## Step N` 標題是否從 0 開始連續，沒有重複或跳號？
7. **Forward references** — 是否有任何 step **依賴**排在它之後的 step？
   **lint.txt** 把每一個都列成 `lint_skill.py` rule 9 的 `[WARN]`；照這條 criterion 判斷每一個。
   依照該參照的用途逐一判斷 `forward_references` 中的每一筆：為了控制流程而指名後方 step（`skip ahead when Step N found nothing`）是允許的，借用後方 step 的輸出則是 issue。
   `other_document_steps` 列出 scan 當成另一個 skill 或文件之 step 的每個後方 Step N，附上它的 `reason`：`named_before`、`quoted` 或 `no_such_step`。
   粗體名稱或 code span 只有在檔案也把它寫在一個 Step N 與斜體標題之前時，才是 `named_before` 所指的文件。
   在其他名稱之後，例如 "the **Run Number** Step 0 got"，這個 Step N 是這個 skill 的 step。
   `no_such_step` 的一筆，若那一行沒有寫出別的 skill 或文件，就是這個 skill 寫錯的 step 編號：這是 issue。
8. **Leftover placeholders** — `SKILL.md` 中，或從 `readme_shape.placeholder_tokens` 讀到的 `README.md` 中，是否還留著任何 `{PLACEHOLDER}` token，或從 `leftovers` 與 `readme_shape` 的 `old_placeholder_tokens` 讀到任何已停用寫法的 placeholder？
   從 template 遺留下來的 token 一律是 issue；該 step 只是在*展示*而非使用的 token 則不是——請讀 `backticked` 與 `fenced`，它們說明它是否位於 inline code 區段或 fenced 區塊之內。
   已停用寫法的 placeholder 不論是否只是展示，一律是 issue：修正方式是 `{python} {skillGroups.common}/scripts/placeholders.py convert <file>`，它會在該檔與其 twin 中轉換。
   當 skill 照 template 寫檔時，也要讀它的 step 給的殘留 placeholder 規則：規則若也符合 template 要留下、或 step 刻意寫入的 token，例如 `{yymmdd}.{N}` 裡的 `{N}`，執行就會把那個 token 刪掉，所以是 issue。
9. **Prompt Examples** — 是否至少有一個 `/` 叫用範例，以及 workflow 是否真的會解析這些範例所示的內容？
10. **Step Purposes** — `README.md` 的 `## Step Purposes` 是否列出 `SKILL.md` 的每一個 `## Step N`，名稱與它的標題完全相同、順序也相同，每一項底下都縮排寫著它的 Purpose？
    請讀 `readme_shape.step_purposes`：`steps_missing`、`items_not_steps`、`items_without_purpose` 與 `order_ok`。
    漏掉或名稱不符的 step，或沒有 Purpose 的 step，都是 issue：Purpose 是 step 為何存在的唯一紀錄，而 [skill-writing.md](skill-groups/common/rules/skill-writing.md) 把它放在那裡，不放在別處。
    也要判斷它寫了什麼：一條只是在重述該 step 的指示、而沒有說明該 step 為何要*獨立存在*的 Purpose 是 recommendation，因為 skill-writing.md 說那是終將偏離的第二份副本。
11. **執行時用不到的內容不留在 `SKILL.md`** — `SKILL.md` 是否還留著 `# Dataflow` 或 `# Steps at a Glance` 一節、`- **Purpose**:` 行、介紹 Purpose 的那一段，或回答「哪些 step 執行 script」那條規則的粗體句，又是否連到 `README.md`？
    連到 `README.md` 的連結由 `lint_skill.py` rule 8 判定：**lint.txt** 裡 rule 8 提到連結的每一行 `[FAIL]` 都是 issue。
    請讀 `readme_shape.readme_content_in_skill_md`：`found` 與 `links_to_readme`。
    種類是 `scripted rule` 的 `found` 項，是說到 step 執行不執行 script 的粗體句，例如 **No script for this step**；請確認它說的是哪些 step 執行 script 與原因，因為 [skill-writing.md](skill-groups/common/rules/skill-writing.md) 只在 Files Each Step Uses 給一次這個回答；告訴 step 做什麼的粗體句，例如給 step 寫出的 skill 的指示，就不是。
    每一項都是 issue：每次執行都會載入整份 `SKILL.md`，而與 `README.md` 中那一份並存的第二份副本會與它偏離，一個連結則會把執行引進一份不含任何執行所需內容的檔案。
    修正方式是把內容移進 `README.md`，或在 `README.md` 已經有它時直接刪除。
12. **Files Each Step Uses** — `README.md` 的 `## Files Each Step Uses` 是否以一句與它的樹一致的粗體句回答「哪些 step 執行 script」那條規則一次，並在它的樹中以每個 step 的標題指名每一個 step？
    step 存或寫了 tree 沒有給的檔時，`lint_skill.py` rule 13 給出 `[WARN]`；判斷每一個，tree 用別的名稱給出的檔不算 finding。
    請讀 `readme_shape.files_each_step_uses`：`answers_scripted_rule`、`scripted_rule`、`steps_missing`、`items_not_steps`，以及它的 `steps` 中每一項的 `runs`——step 自己執行的程式，而不是它執行的 script 再啟動的程式。
    漏掉或名稱不符的 step 是 issue：拿這棵樹去對照 Workflow 的讀者，不是找不到那個 step，就是找到另一個。
    粗體句說某個 step 不執行 script，它的 `runs` 行卻指名了一支，是 issue，反過來也是：讀者被告知了關於該 step 執行什麼的不實說法。
    這一節的行文另外區分出來的程式不算不一致——step 只為了記錄這次執行、或為了在 dashboard 上做標記而執行的 script——step 把工作交給的另一個 skill 也不算。
    缺少那句回答是 recommendation，因為各個 step 仍寫明了自己執行什麼。
13. **Tracked dependencies** — `README.md` 的 header quote 宣告的每一個檔案，是否都仍和記錄時一樣？
    請讀 `readme_shape.header_quote`：每一項都帶著 `depends_on.py check` 給它的狀態。
    `MISSING` 是 issue：那個連結指不到任何檔案，它宣告的依賴完全沒有被追蹤。
    `CHANGED`、`NO_RECORD` 或 `NOTHING_CITED` 是 recommendation：skill 所依賴的某個檔案，在有人確認 skill 依然成立之後改過，或從未被確認——修正方式是讀它改了什麼，讓 `SKILL.md` 與 `README.md` 跟著一致，再以 `depends_on.py record` 重新記錄。
    沒有 header quote 的 `README.md`，或 header quote 無法被 `depends_on.py` 讀取（`error`）的 `README.md`，是 issue：每一個 skill 至少都依賴它的兩份 template 與 skill-writing.md。
    skill 其他每個 Markdown 檔的 header quote——reference、template、twin，以及 `SKILL.md` 本身——也以同樣方式判斷，從 `readme_shape.other_header_quotes` 讀取，並引用那個檔：記錄的檔已改過的 reference，和這樣的 `README.md` 一樣過時，例如 check-skill 的 `checking-criteria.md`，它的 [[README-tmp]] 是 `CHANGED`。
    只有 `README.md` 必須有 header quote；其他檔沒有 header quote 不是 finding。
    絕不以肉眼判斷指紋；狀態由 script 決定。
    也請讀 `readme_shape.unlisted_links`：`SKILL.md` 連到、header quote 卻沒宣告的每一個 skill 外的檔。
    有 `through` 的，經由提到它的那個已宣告的檔追蹤，如 DFD.md 追蹤 data-types.md，不是 finding；沒有的是 recommendation，因為它的變動不會反映在任何紀錄上：修法是在 header quote 與 Tracked Dependencies 宣告它。
14. **README 的 twin** — 當 `SKILL.md` 有繁體中文 twin 時（`readme_shape.skill_has_twin`），`README.md` 是否也有一份（`readme_shape.has_twin`）？
    缺少 `README-tw.md` 是 issue：[skill-writing.md](skill-groups/common/rules/skill-writing.md) 要求它，而且 `lint_skill.py` rule 8 在 **lint.txt** 對它給出 `[FAIL]`。
15. **One Working Dir** — `# CONFIGURATION` 是否最多只給一個 Working Dir，而 skill 在 `# CONFIGURATION` 之後是否把它稱為 Working Dir？
    兩行 Working Dir 由 `lint_skill.py` rule 2 判定：**lint.txt** 裡 rule 2 的每一行 `[FAIL]` 都是 issue。
    請讀 `template_shape.working_dir`：`configuration_lines`、`kinds` 與 `names_after_configuration`。
    兩行 Working Dir，或兩種——一個 Temp Dir 加一個 Checkpoint Dir——是 issue：[run-data-rules.md](../../../rules/run-data-rules.md) 給一次執行一個 Working Dir，由 skill 的作者從兩者中選一個。
    以 `Temp Dir` 或 `Checkpoint Dir` 而非 `Working Dir` 命名的行是 recommendation；修正方式是 ``- **Working Dir** — the Temp Dir, `temp\<skill>\{yymmdd}.{N}\` `` 或 ``- **Working Dir** — the Checkpoint Dir, `checkpoints\<skill>\{yymmdd}.{N}\` ``，後面接該行原本就說的、這個目錄存放什麼。
    body 在 `# CONFIGURATION` 之後的通稱 `Temp Dir` 或 `Checkpoint Dir` 是 recommendation：修正方式是 `Working Dir`，而其中某個檔案的完整路徑，例如 `checkpoints\<skill>\{yymmdd}.{N}\step_3.yaml`，改成 Working Dir 中的 `step_3.yaml`。
    skill 只是*展示*的名稱（`backticked` 或 `fenced`），或兩種本身就是主題時點名兩者的名稱，例如 skill 請作者選一個時，都不是 finding；指令範例可以保留 script 需要的具體路徑。
    Working Dir 行說這個目錄裡有的東西，是否與各個 step 及它們執行的 script 寫進去的相符？
    請讀每個 `configuration_lines` 項的 `continuation`，也就是縮排在它底下的行，以及整份 `SKILL.md` 與每個 step 執行的每一支 script。
    這一行寫出、卻沒有任何東西寫出的檔，這一行說某個檔有、那個檔卻沒有的內容，或 step 或 script 寫進那裡、這一行卻漏列的檔，都是 recommendation，例如 c4 有一行說 `check.json` 有每個 structurizr 命令的輸出，`check_dsl.py` 卻把那些輸出寫進 `validate.txt`、`inspect.txt`、`export.txt` 與 `previous-export.txt`，這一行一個也沒寫出：找輸出的讀者會找錯檔。
    這一行寫出的一組檔，例如 step 檔，涵蓋那一組的每一個檔。
    也請讀 `template_shape.named_data_files`：`# MUST FOLLOW` 或 `# CONFIGURATION` 在反引號裡給出的每個檔名，也就是 skill 的資料檔清單，以及段落中寫出這個檔的每個 step（`named_by_steps`），其中 `{K}` 與 `K` 是同一個名稱。
    沒有任何 step 寫出的名稱，若是 skill group 裡的檔，例如 `lint_skill.py` 或 `gate.md`，或是 twin，`*-tw.md`，或是 step 檔，`step_{N}.yaml`，清單就不列；沒有任何 step 寫出的 placeholder，例如 `{command}-{K}-server.log` 裡的 `{command}`，代表任何名稱，但不代表清單上的另一個檔。
    清單寫出、卻沒有任何 step 寫出的 Working Dir 資料檔，例如 imp-app 的 MUST FOLLOW 寫出、當時卻沒有 step 寫出的 `reverse-{K}-parity-wireframe.txt`，是 recommendation，原因相同：找這個檔的讀者什麼也找不到。
    清單裡不是這次執行資料的檔，例如 rule doc、template 或 app 的檔，不是 finding。
    不寫 working data 的 skill 沒有 Working Dir 行，這不是 finding。
16. **Leftover links and scripts** — `SKILL.md` 的每一個 `skill-groups` 或 `{skillGroups.…}` 連結是否都解析得到（後者以 `config.yaml` 給的值解析）、`SKILL.md` 指名的每一支 script 是否都存在，以及 `SKILL.md` 是否指名了該 skill 的每一支 script？
    請讀 `leftovers`：`broken_github_links`、`scripts_named_but_missing`、`scripts_on_disk_not_named` 與 `scripts_that_are_stubs`。
    解析不到任何檔案的連結是 issue：照著它走的執行什麼也找不到。
    指名卻不存在的 script，在某個 step 從本 skill 執行它時是 issue；step 以另一個 skill 的檔案、某次執行所處理的 skill 的檔案，或執行所寫出的東西給出的名稱——例如 imp-app 寫進 app 的 `server.js`——不是 finding。
    `scripts_named_but_missing` 不列 `__` 開頭的名稱，例如 imp-app 寫進 app 的 Python package 的 `__init__.py`，也不列另一個 skill 的 `scripts\` 裡的 script。
    `SKILL.md` 從未指名的該 skill 的 script 是 recommendation，除非某個 step 執行的 script 會 import 它：沒有任何 step 執行它，所以它是遺留下來的，或是某個 step 弄丟了它的指令。
    沒有任何 step 執行的 test script，`test_*.py`，不是 finding：如 README 所說，它由人在改動之後執行，`scripts_on_disk_not_named` 也不列它。
    step 執行的 script 若仍是 stub，也就是列在 `scripts_that_are_stubs` 裡、內容說它還沒寫的 script，例如 gen-skill 寫出的 stub，就是 issue：在有人寫好它之前，那個 step 無法執行。
17. **Shared terms** — `# TERMINOLOGY` 的每個 term，意思是否都和 SKILL-tmp.md 給它的定義相同？
    請讀 `terminology.shared_terms`：每個 term 連同它的定義；template 有定義它時，也有 template 的定義（`template_text`），以及兩者是否用字相同（`same_words`）。
    template 的 `# TERMINOLOGY` 收的是在每個 skill 裡意思都相同的 term，所以意思不同的定義是 recommendation：這個 term 在本 skill 是一個意思，在其他 skill 卻是另一個。
    用不同的字說同一個意思不是 finding；以 skill 自己的名稱或自己的值取代 template 的 placeholder 也不是。
    template 沒有定義的 term 應放在 `# DEDICATED TERMINOLOGY`，這是 recommendation。
18. **Programs that use an LLM** — step 執行的 script 或 step 執行的命令，是否使用 LLM？
    script import LLM client 由 `lint_skill.py` rule 10 判定：**lint.txt** 裡 rule 10 的每一行 `[FAIL]` 都是 issue，agent 只判斷其他的方式。
    請讀每個 step 執行的 script，以及各個 step 的命令。
    程式 import 一個 LLM client（例如 `anthropic` 或 `openai`）、送 request 給某個 LLM 的 API，或啟動一個 agent（例如 `claude -p`），就是使用 LLM。
    每一個都是 issue：[skill-writing.md](skill-groups/common/rules/skill-writing.md) 規定 skill 執行的每一支程式都不使用 LLM，需要 LLM 的工作，是 agent 依 `SKILL.md` 的指示做的 step。
    程式只在註解、docstring 或它印出的文字裡提到 LLM，不是 finding。
19. **Step numbers in scripts** — skill 的 script 寫出的每個 step 編號，是否仍指它所指的 step？
    請讀 `template_shape.script_step_references`：文字中寫出 `Step N` 的每一支 script、每一行這樣的文字，以及 `run_by_steps`，也就是在段落中寫出這支 script 的 step，寫的是它的名稱，或是定義以它開頭的 glossary 粗體 term，例如 imp-app 的 **lifecycle.py**。
    script 說哪個 step 執行它，或某個 step 拿它的輸出做什麼時，它指的是 `SKILL.md` 的 step：拿這個編號對照 `run_by_steps` 與 step 的標題，並略過 Step 0，Step 0 寫出每支 script 只為了找到它。
    編號不指任何這樣的 step，或指的不是它所指的那個 step，是 recommendation，例如 c4 的 `open_viewer.py`，docstring 說它是給 Step 5 用的，執行它的卻是 Step 6：script 照樣執行，但讀者會到錯的 step 找它，而這個編號是 step 重新編號時留下的。
    另一份文件的 `Step N`，例如 script 寫出或檢查的 skill 的 step，不是 finding。
    script 把這樣的 step 寫在雙引號裡，例如 `"Step 0"`，`script_step_references` 就不列它；另一份文件的 `Step N` 沒有雙引號時會被列出，是 recommendation，修法是加上雙引號。
20. **Steps and the scripts they run** — step 對它執行的 script 所說的，是否與 script 實際做的相符？
    請讀每個執行 script 的 step——本 skill 的 script，或某個 skill group 的 `scripts\` 中的 script——以及 script 本身：step 給出的每一個 `[PASS]`、`[FAIL]` 或 `[WARN]` 的條件、step 說 script 印出的每一項輸出、它的 exit status，以及 step 說 script 寫出的每一個檔。
    step 說 script 會做、script 卻不做，或只在 step 所說的部分情況下才做的檢查，是 issue：執行信任了一項不會發生的檢查，例如 chinese 的 Step 3 曾說缺了 `。` 的 `> 技術用字：` 行會失敗，`check_parity.py` 卻讓沒有 `。` 的行通過。
    script 給出、step 卻沒有寫出或寫得不同的檢查、輸出、exit status 或檔案，是 recommendation：執行照樣進行，但 agent 不知道該拿那個結果做什麼。
    step 以「例如」或破折號列出的例子，只寫出 script 給出的一部分時，若 step 對每一個結果都做同一件事，就不是 finding。
    step 說 script 出現某個 `[WARN]` 或 exit status 時要做什麼時，請讀 script 中印出那個 `[WARN]` 或給出那個 exit status 的每一行，讓 step 涵蓋每一個原因。
    script 怎麼做它的工作——它的函式、它的 pattern、它檢查的順序——不是 finding。
21. **Formats that a later check requires** — 寫出某個檔的 step，是否告訴 agent 後面 step 或同一個 step 的 script 對那個檔要求的每一種格式？
    請讀 step 為了檢查前面 step 或同一個 step 寫出的檔而執行的每一支 script，以及寫出那個檔的 step 的指示。
    script 會讓它失敗或發出警告的格式——一定要找到的一行、分隔符號、結尾的符號、數量——寫檔的 step 與它要 agent 遵守的 reference 都沒有給出時，是 recommendation：agent 要到檢查失敗才知道這條規則，例如 chinese 的 Step 2 曾沒有說 Step 3 的 `check_parity.py` 比對的 `> 技術用字：` 行怎麼寫——字與字之間用 `、`，結尾用 `。`。
    寫檔的 step 以自己的話、以 glossary 的 term，或以它遵守的 reference 給出的格式，不是 finding。
22. **A gate before a commit** — 每個執行 `git commit` 的 step 都先問使用者嗎？
    由 `lint_skill.py` rule 12 判定：**lint.txt** 裡 rule 12 的每一行 `[FAIL]` 都是 issue，因為沒有使用者同意的 commit 可能把使用者還沒做完的工作放進 history。
23. **Overview** — `README.md` 的 `# Overview` 之表，是否以 `SKILL.md` 每一個 `## Step N` 的標題、依它們的順序列出每一個 step，它的清單是否列出 skill directory 的檔？
    請讀 `readme_shape.overview`：`steps_missing`、`items_not_steps`、`order_ok`、`files_not_on_disk` 與 `files_not_listed`。
    表漏掉或名稱不符的 step，或表沒有保持 step 的順序，是 issue：從 Overview 開始讀的讀者，看到的 Workflow 與實際執行的不同。
    清單指名而不在磁碟上的檔，或清單漏掉的 `scripts/`、`references/` 或 `assets/` 的檔，是 recommendation：清單只是索引，step 仍會指名它使用的每個檔。
    清單另外列出 step 使用的、skill directory 中的其他檔，例如 skill 的 `config.yaml`，不是 finding。
    也要判斷表的內容：Reads 或 Writes 一格與 Files Each Step Uses 對那個 step 給的明顯不一致，是 recommendation；簡短的名稱，例如以 `the step file` 代表 `step_3.yaml`，不是 finding。
    沒有 `# Overview` 的 `README.md` 由判準 2 回報，不由本判準回報。
24. **Step titles** — 每一個 `## Step N` 的標題是否說出它的 step 的主要工作，step 是否做了標題說的事？
    請讀每一個 step 的標題，再讀它的整節。
    step 的主要工作是後面的 step 或使用者會用到的產出：它寫的檔、commit，或問使用者的問題。
    只檢查或記錄那個產出的 script，以及每一次用 save_step.py 更新 run record，都是那個工作的一部分，不是另一個主要工作。
    step 只在某個條件下做的工作，例如檢查失敗時的修正，只有在 step 就是為它而有時，才是它的主要工作。
    標題說的是 agent 在 step 中的工作：停下來讓使用者做一件工作的 step，例如審查，寫出它交給使用者的頁面或檔，不寫使用者的工作。
    step 執行另一個 skill 時那個 skill 所做的工作，例如 chinese skill 的 commit，是那個 skill 的工作：標題只寫出執行那個 skill。
    標題說了 step 沒做的工作，是 recommendation，例如只顯示 diff 的 step 叫 `## Step 3 - Commit the Twin`。
    step 的主要工作標題沒說，也是 recommendation，例如也寫 MD report 的 step 叫 `## Step 2 - Read the Files`。
    兩者都是 recommendation：run 仍照 step 所說的做，但只看標題的讀者看到的是不同的 Workflow。
    標題比 step 短，省略了小部分，例如顯示的那一行或 step 檔的儲存，不是 finding。
    Step 0 由判準 5 判斷，不由本判準判斷。
25. **MUST FOLLOW and the steps** — 每一個 step 是否做了 `# MUST FOLLOW` 與 `# Workflow` 在 Step 0 之前的文字對一次 run、一個 command 或一個 step 所說的事？
    請讀這兩節，再讀規則寫出名稱的每一個 step，以及規則寫出名稱的 command 的每一個 step；對每一個 command 或每一個 step 的規則，適用於所有 step。
    規則說的是一次 run、一個 command 或一個 step 做什麼、不做什麼，或只做什麼：它寫什麼、改什麼、留下什麼在執行，以及在什麼時候。
    在 Workflow 允許 run 走的路徑上，step 做了規則禁止的事，或沒做規則承諾的事，是 issue：agent 只能遵守兩者之一，所以 run 不是違反規則，就是略過 step 的工作。
    例如 imp-app 的 Step 0 對每一個 command 都寫 adopted app dir 的 lifecycle record，而 `# MUST FOLLOW` 與 `# Workflow` 的開頭說，test 與 start 除了 test 在 History.md 的 entry 之外，不寫入 app dir。
    Workflow 或 gate 不允許 run 走的路徑不是 finding：寫出讓 run 停下的那一行。
    由另一條判準判斷的承諾不由本判準判斷：用 save_step.py 儲存與 run record（判準 1.4）、commit 之前的提問（判準 1.22），以及每一筆 record 只有一個 writer（判準 6.4）。
    只說明原因的規則，或以自己的話重述 step 已說的事的規則，不是 finding。
    glossary 中的規則由判準 4.4 判斷，不由本判準判斷。
26. **Repeated lines** — `SKILL.md` 或 `README.md` 是否把一行有文字的行連續寫了兩次？
    **lint.txt** 把每一對都列成 `lint_skill.py` rule 18 的 `[WARN]`；判斷每一對。
    編輯留下的一對是 recommendation，因為 agent 可能把那一行的指示做兩次：修法是刪掉兩行之一，或改正其中一行。
    skill 有原因才給的一對，例如兩列格子相同的表格列，不是 finding。

## 2. Config conformance

**Why it exists** — 讓 workspace 的唯一事實來源真的可以被執行：一個本應來自 `config.yaml` 的路徑，在行文中讀起來一點問題也沒有，只有在有人刻意去找它時才會現形。

`config.yaml` 是 `reportDir`、`llmWikiDir` 與 `skillGroups` 的唯一事實來源。
需要其中任一者的 skill 必須在 Step 0 解析它，而不是寫死。
**並非每一個字面路徑都是缺陷**——`checkpoints\`、`temp\`、`database\` 與 `packages\` 位於 workspace 內，以字面書寫是正確的；而像 `](skill-groups/common/rules/report-md-rules.md)` 這樣的 Markdown 連結目標，或 SKILL-tmp.md 寫的 `]({skillGroups.common}/rules/report-md-rules.md)`，是判準 1.16 會在磁碟上解析的連結，所以永遠不是路徑類判準的 finding；判準 4 只判這種連結是否把它的群組根目錄寫死。

本項 check 的主體是**整個 skill 目錄**，而不只是 `SKILL.md`。
判準 1-6 判定 `SKILL.md` 的 `config_shape` 事實；判準 7-8 则判定該目錄下每一份其他文字檔的 `dir_config_shape` 事實——各個 script、各份 reference、繁體中文 twin，以及該 skill 自己的 `config.yaml`。
判準 9 讀整份 `SKILL.md`，以及 step 要 agent 遵循的每一份 reference，因為沒有任何 fact 記錄「叫 agent 改某個檔案」這種指示。
寫死在 script 裡的路徑，壞法與寫死在某個 step 裡的一模一樣，而一次執行中再也沒有別的環節會打開那些檔案。

1. **`reportDir` and `llmWikiDir` resolution** — 若該 skill 會寫 MD report，Step 0 是否有從 `config.yaml` 解析 `reportDir`；若它會讀寫 LLM wiki 中的任何東西，Step 0 是否有解析 `llmWikiDir`？
2. **Hardcoded wiki paths** — 是否有任何 body step 使用字面的 `wiki\<skill>\` 或 `report\<skill>\` 路徑而非 `{llmWikiDir}\<skill>\` 或 `{reportDir}\<skill>\`？
   寫死的 `report\` 路徑由 `lint_skill.py` rule 6 判定：**lint.txt** 裡 rule 6 的每一行 `[FAIL]` 都是 issue。
   這是 issue：這兩個根目錄是可設定的，且 LLM wiki 位於 workspace 之外，因此字面路徑會寫到錯誤的位置。
3. **Unresolved placeholders** — 該 skill 是否在任何地方使用了 `{reportDir}`、`{llmWikiDir}`、`{vaultName}` 或 `{skillGroups.<group>}`，卻沒有在 Step 0 解析它？
   從未被解析的 placeholder 是 issue。
4. **`skillGroups` resolution** — 該 skill 是透過 `{skillGroups.<group>}` 而非字面的 `skill-groups\...` 去取得自己的目錄或另一個 skill 的目錄嗎？
   寫死的 `skill-groups\` 路徑在 skill 在群組之間搬動時就會壞掉。
   請讀 `literal_group_links`：`SKILL.md` 中每一個把 skill group 根目錄寫死的 Markdown 連結，例如 `](skill-groups/common/rules/run-data-rules.md)`。
   這種連結在把該群組放在那個路徑的 workspace 解析得到，在不是這樣放的 workspace 就會斷，例如 `common` 在 SkillsGestalt 的 Forge：是 recommendation，修法是改成 `{skillGroups.<group>}/...`。
   也請讀 `twin_literal_group_links`：skill directory 下每個 `-tw.md` twin 的這種連結也是 recommendation，因為人是在群組可能放在別處的 workspace 讀 twin。
   pairing line（`pairing: true`）以檔名連回它的 source，例如 `[SKILL.md](SKILL.md)`，如 chinese/SKILL.md 所說；`SKILL-tw.md` 的其他連結照它的 source 的寫法，經由 `{skillGroups.<group>}`，其他 twin 的連結則寫成相對於該 twin 的路徑。
5. **Absolute paths** — 是否有機器專屬的絕對路徑（例如 `C:\Users\...`、`/Users/<name>/...`、`~/...`）被寫死在 SKILL.md 中，而該處本應是 config 鍵或 workspace 相對路徑？
6. **Group placement** — 該 skill 是否位於其內容所隱含的 `skillGroups` 根目錄之下：與專案無關的放 `common`、專案專屬的放 `dedi`、匯入的第三方放 `external`？
   `{skillGroups.common}` 在 workspace 之外時，像在 Forge 裡那樣，與專案無關的 skill 放在 workspace 自己的群組不是 finding：那時 `common` 是另一個 repository，而 gen-skill 也會提議 workspace 自己的群組。
7. **Hardcoded paths outside `SKILL.md`** — skill 目錄下的任何 script、reference、twin 或其他檔案，是否寫死了字面 wiki 路徑、機器專屬的絕對路徑（`C:\Users\...`、`D:\...`、`/Users/<name>/...`、`/home/<name>/...`、`~/...`，或爬進這種目錄的 `../` 路徑）、UNC 分享（`\\host\share\...`）或字面的 `skill-groups\` 路徑？
   請讀 `dir_config_shape.hardcoded_paths`；每一筆事實都帶有 `file`、`kind` 與 `line`。
   該檔案真的**使用**的路徑——預設值、常數、fallback——是 issue：它從 `SKILL.md` 看不見，所以沒有別的判準能觸及它。
   只是被**展示**的路徑不是 finding，而這由 `commented`、`fenced` 與 `backticked` 定誰——模組 docstring、`--help` 字串或 fenced 區塊中的用法範例是文件，而佔位用的主機名（`\\host\share`）即使這些旗標都是 false 也依然是文件。
8. **Site-specific values belong in the skill's own `config.yaml`** — 它的 `config.yaml` 在它的根目錄或它的 `assets\` 裡；當 `dir_config_shape.has_own_config` 為 true 時，分享根目錄、主機、vault 路徑或實驗室專屬的目錄放在*那裡*是正確的，放在別處則是缺陷。
   一個自己指名這類路徑、而不是從該 config 讀取或以 CLI 參數接手的 script，即使目前值是對的也是 issue：下一台機器需要改程式碼而不是改 config。
   若該 skill 沒有自己的 `config.yaml`，該值屬於 workspace 的 `config.yaml` 或屬於一個參數；請讀每個檔案的 `reads_config_yaml` 行號，來分辨哪些檔案是從 config 解析路徑、哪些是把路徑寫死的。
9. **Generated configuration** — workspace 以 `gen_config.py` 產生 `config.yaml` 時，是否有某個 step，或某個 step 要 agent 遵循的 reference，叫 agent 直接改 workspace 的 `config.yaml`？
   `config.shared.yaml` 在 `config.yaml` 旁邊時，workspace 就是這樣產生它，`config.yaml` 的第一行也會寫出它是 `gen_config.py` 產生的。
   這樣的指示是 issue：下一次執行 `gen_config.py` 就會蓋掉那次修改；每一台電腦都用的值屬於 `config.shared.yaml`，只有這台電腦用的值屬於 `config.local.yaml`，之後再由 `gen_config.py` 重新產生 `config.yaml`。
   只讀 `config.yaml` 的 step，或執行 `gen_config.py` 的 step，都不是 finding。

## 3. Description accuracy

**Why it exists** — 檢查那段在 skill 被選中之前唯一會被讀到、且任何結構性 check 都觸及不了的文字；形狀完美但 description 寫錯的 skill，根本從來不會被選上。

**description 是主張；workflow 才是事實依據。**

- **workflow 具有權威性。**
  當 description 與各 step 不一致時，錯的是 description——絕不回報說 workflow 需要改成符合 description。
  step 交給它指名的 reference 或 script 去做的主張，要拿那個檔案來判定：那個檔案做的事就是 step 做的事。
- 判定**準確度與涵蓋度，絕不判定風格**。
  用字、語氣與句構是作者的裁量，判準 1.1 所強制的 1024 字元限制以內的長度也是。
  只有在 description 主張了 workflow 不做的事、或省略了 workflow 一定會做的事時，才回報 finding。
- `description` 是 skill *選取*階段唯一會被讀到的 `SKILL.md` 部分——本文要等到該 skill 被選中之後才會被讀。
  這裡的一項省略會讓使用者永遠選不到這個 skill，請依這個代價來衡量 finding 的份量。
- **同時**引述 description 的主張與與之矛盾或將其省略的那個 step。
- **修正絕不可讓 description 超過該限制。**
  補上未聲明的輸出或動作會讓它變長，而超過限制的 description 會付出判準 1.1 所說的代價——比它所修正的那項遺漏更嚴重的缺陷。
  沒有空間時，修正要指名該刪去什麼來騰出空間。
  它現在的長度是 `template_shape.frontmatter.description_chars`；不要自己數字元。
- **修正必須讓 frontmatter 仍是能解析的 YAML。**
  在沒有引號的 `description` 裡放進 `: ` 的修正會弄壞 frontmatter，loader 就會略過這個 skill，如判準 1.1 所說：修法是為這個值加上引號，或換一種寫法。

1. **Overstated** — description 是否主張了某項沒有任何 step 執行的輸入、動作或輸出？
   這是 issue：它會讓這個 skill 被選來做它做不到的工作。
2. **Unstated output** — 該 skill 是否總是寫出某個 description 從未提及的東西？
   請比對每個 step 寫的東西，而不只是 MUST FOLLOW 契約所宣告的輸出——MD report、step 檔、run record、資料儲存、HTML 頁面：契約與 description 說法一致時，只有各個 step 才看得出兩者都漏掉了什麼。
3. **Unstated action** — 是否有某個 step 做了 description 省略的實質行為，例如寫入 ADO、連線到某台主機、觸發 pipeline、寄送郵件，或變更共用檔案？
4. **Stale** — description 是否仍在描述某個 step 早已改掉的行為，例如更名的輸出目錄或已移除的引數？
5. **Trigger coverage** — 一個用日常語言詢問這個 skill 所做之事的使用者，真的會匹配到這段 description 嗎？
   指出那些會匹配失敗的說法。

## 4. Terminology usage

**Why it exists** — 讓 glossary 負起責任：一個 term 只有在行文照 glossary 給的寫法、為 glossary 定義的那個東西用了它時，才值得定義；step 依賴的名稱，要等 glossary 定義了它才安全；而一次執行中沒有別的東西會拿 glossary 與行文相比。

- 只判定行文。
  term 的小寫形式出現在**資料鍵**（`store_file`、`stored`）、**CLI 旗標**（`--share-root`）、**使用者可見字串**或**程式碼 identifier** 中，照現況就是正確的——絕不回報。
- 只有當變體所指與該 term **意義相同**時才算缺陷。
  先確認所指對象——同樣的字詞可能指的是不同的東西，那時把它們改成大寫反而會顛倒意思。
- 只有指的是 glossary 所定義的那個東西時，一次使用才算數。
  `used` 列出含有該 term 字詞的每一行，但不含較長的 glossary term 或檔名之內的字詞，而同樣的字詞可能指另一個東西，例如 "the `common` skill group" 指的是某一個 skill group，gen-skill 的 **Skill group** 卻是新 skill 寫在其根目錄下的那個 key。

1. **Literal instead of term** — 某一節是否在已為某物定義 term 之處，仍直接指名原始產物（例如已定義 **Step file** 卻寫 `step_{N}.yaml`）？
   step 指名一個這種檔不是 finding：SKILL-tmp.md 讓每個 step 以名稱存它自己的 `step_1.yaml` 或 `step_2.yaml`。
   引入該字面名稱的那一條 glossary 條目保留它；其他每一處行文用法都應改用 term。
   `# CONFIGURATION` 中是檔名的名稱，例如 **DFD.md**，就是 term 本身：連到該檔案的連結，或命令中它的路徑，都不是取代它的字面名稱，而行文中以粗體寫出檔名。
   `# CONFIGURATION` 中定義以路徑開頭的名稱，例如 **Checkpoints** 與 `checkpoints\`，它的直接用法記在 `terms_defined_in_configuration` 的 `literal_uses` 中：把每一處當成 glossary 字面名稱的用法來判斷。
2. **Wrong term** — 某一節是否在應指甲 term 處用了乙 term（例如所指之物住在檔案*內部*，卻指名了目錄）？
   這是 issue，不是風格問題：它誤述了所指對象。
3. **Variant spelling** — 已定義的 term 是否被寫成不同的大小寫或形態（`md report` 對 **MD report**、`checkpoint dir` 對 **Checkpoint Dir**）？
   字首與複數形不算變體：glossary 的標籤以大寫字母開頭，因為它開啟該條目，例如 SKILL-tmp.md 寫 **Run record**；行文則寫成小寫，例如 SKILL-tmp.md 行文中的 run record。
   標題裡每個字大寫開頭的寫法也不算，例如以 `## Step 2 - Scan the Checked Skills` 寫 **checked skill**：標題的每個字都大寫開頭。
   引號裡另一份文件的標題，每個字大寫開頭，也不算，例如在定義了 term **workspace file** 的 skill 裡寫 `"Updating a Workspace File" of **c4-modeling-rules.md**`：`variants` 不列入它。
   step 以粗體給 MD report 的段落名稱也不算，例如以 **Long Sections** 寫 **long section**：段落名稱和標題一樣，每個字都大寫開頭。
4. **Restated definition** — 某一節是否重新解釋某個 term 的意思，或用另一個名稱稱呼那個東西，而不是直接使用 term？
   定義歸 glossary 所有；重述定義的 step 終將與它偏離，而讀者會把另一個名稱當成另一個東西。
   請讀整份 `SKILL.md`：重述的定義或另一個名稱，例如以 "selected skill" 稱 **checked skill**，都不含這個 term，所以沒有任何 `terminology` fact 會顯示它。
   縮短的 term，例如以 "the template" 稱 **SKILL-tmp.md**，在它所在的那一段只能指那個東西時就是 term 本身；可能指兩個東西時才是另一個名稱，例如在一個同時執行 **check_compiled.py** 與 **Compiled Script** 的 step 裡說 "the script"。
   不是 term 的說法也可能指兩個東西，例如 "this skill" 在一個 step 指 skill 自己、在另一個 step 指它寫出的 skill：讀者可能把一個當成另一個時，它就是另一個名稱，step 應該寫明它指的是哪一個。
   反過來也一樣：glossary 的條目若重述 `# MUST FOLLOW`、某個 step 或 step 遵循的某份 reference 的規則，就是那條規則的第二份，例如 **compile SOP** 的條目重複了 `# MUST FOLLOW` 所說、step 在它周圍加上的東西。
   條目只說那個東西是什麼，規則只留在給出它的地方：兩份會偏離，例如一份算進了某一項，另一份沒有。
   step 寫出它遵循的某份 reference 的一條規則——它的條件與結果——也是第二份，例如 c4 的 Step 1 寫只有一個模組的 container 以那個模組作為它的 component，而它遵循的 c4-modeling-rules.md 已經給了這條規則。
   step 遵循的 reference，是 step 寫出名稱的 reference、`# MUST FOLLOW` 的 Obey 行寫出名稱的檔，或 step 交出工作的另一個 skill。
   所以 step 重述那個 skill 做的事也是第二份，例如 gen-skill 的 Step 6 列出 chinese skill 的 parity check、commit 與 pairing line；修法是寫出那個 skill 的名稱，只寫本 skill 需要它給的結果。
   `# MUST FOLLOW` 中給出這種規則的一項也是，例如 c4 的 `# MUST FOLLOW` 寫只讀 app 的原始碼、絕不讀 RSDC，而 c4-modeling-rules.md 已經給了這條規則。
   `# MUST FOLLOW` 中重述 save_step.md 的一行，例如 `stopped_at` 或 `result: completed`，由 `lint_skill.py` rule 14 判定：**lint.txt** 裡 rule 14 的每一行 `[FAIL]` 都是 issue。
   不論它與 reference 說的相同或不同，都是 issue：兩份會偏離，而一次執行只照其中一份做。
   step 只寫出 reference 的名稱，例如 "as **c4-modeling-rules.md** tells"，或寫出 reference 沒有給、它自己的工作，就不是 finding。
   修法是把這份副本換成一句讓 agent 遵循該 reference 的話，絕不是只把它刪掉。
   在 `# MUST FOLLOW` 中，那一句就是 SKILL-tmp.md 的 Obey 行，也就是判準 1.4 所要求的。
5. **Unused term** — 是否有 term 被定義了，卻在 glossary 之外從未使用？
   請讀 `unused_terms`，並對其餘每個 term 確認它至少有一處使用指的是所定義的東西；每一處使用都指別的東西的 term，也算沒用到。
   `unused_terms` 也列出 `# CONFIGURATION` 定義了、而 glossary 之外沒有別的行使用的 term。
   frontmatter 或 `# Prompt Examples` 裡的使用不算使用，因為 description 是用來觸發 skill 的，而 prompt 例子是使用者打的字。
   不是行文該用它，就是該把這個 term 刪掉。
6. **Heading consistency** — 表格欄位標頭與區段名稱是否使用了它們所指涉的 term？
   請讀整份 `SKILL.md` 的每一個表格標頭與每一個 heading：標頭若指出那個東西卻不含這個 term，就不在任何 fact 裡。
7. **Undefined name** — `SKILL.md` 是否用了一個它沒有任何一行定義的名稱，不論是在 glossary、`# CONFIGURATION` 底下，還是任何其他地方？
   請讀 `undefined_names`：檔案用了卻沒有定義的每一個由兩個以上大寫開頭的字組成的名稱，以及 SKILL-tmp.md 的 `# TERMINOLOGY` 給每個 skill 的每一個 term（`template_term`），連同用到它的每一行。
   一般的行或清單項的第一個字是指令的動詞，不是名稱的一部分："Confirm Node is there." 不產生名稱。
   接著讀整份 `SKILL.md`，找出每一個含小寫字的粗體名稱，例如 **Classification table**，並以同樣的方式判定：`undefined_names` 只收每個字都大寫開頭的名稱，所以沒有任何 fact 會顯示它。
   開啟一條規則的粗體短句，例如 **Run this step on every run**，不是名稱。
   引入粗體名稱並說明它內容的那一行就是它的定義，就像 SKILL-tmp.md 以 `**{STEP_2_TABLE} table** with columns` 引入表格，step 也這樣引入它解析的每個輸入。
   執行會處理的東西——step 讀取、寫入或傳遞的資料、一個目錄、一個 record——它的名稱被 step 用到時是 issue，只有定義或 `# MUST FOLLOW` 用到時是 recommendation：[skill-writing.md](skill-groups/common/rules/skill-writing.md) 要求每個 step 需要的名詞在 glossary 中有一個定義，而遇到未定義名稱的執行只能猜它是什麼。
   執行不會處理的東西，它的名稱不是 finding：專有名稱，例如 Simplified Technical English，或另一份文件的 heading。
8. **Same name in two skills** — 本 skill 定義的名稱，是否與另一個也定義它的 skill 互相矛盾，或在那裡指不同種類的東西？
   請讀 `cross_skill_terms`：glossary 或 `# CONFIGURATION` 裡、`skillGroups` 根目錄下另一個 skill 也定義的每一個名稱（不分大小寫），連同它在那裡的定義與 `same_words`。
   掃描不收 SKILL-tmp.md 定義的名稱，那是 criterion 1.17 判定的，也不收 `# CONFIGURATION` 裡只給路徑或連結的行，以及任何一節裡名稱是檔名的名稱，例如 **DFD.md** 或 **gate.py**：給同一個檔案的兩個 skill 會給它同一個名稱，而各 skill 自己的 script 的檔名只指那支 script。
   字相同的一對不是 finding。
   每個 skill 對自己同一類東西用的名稱也不是，例如指各 skill 自己的 gate 的 **gate.py**，或指各 skill 的 entries file 怎麼寫出一行的 **line reference**：兩個定義只差在是誰的東西，讀一個 skill 的人不會把它當成另一個。
   用別的字定義同一個東西、意思一致的兩個定義也不是，例如 c4 與 gen-rsdc-app 的 **structurizr**。
   先比每個定義指的是哪一種東西，再比字句：部分對整體、檔案對目錄、一個對一組，都是不同種類，絕不是同一個東西換句話說，例如一個 skill 把 **RSDC** 定義成設計文件的四個部分，check-rsdc 卻定義成一份設計文件。
   `others` 有不只一個定義時，每一對各自判斷：一對一致只代表這一對沒問題，例如四個 skill 都定義了 **RSDC**。
   同一個東西的兩個定義互相矛盾，例如 gen-rsdc-app 的 **app name** 取自 prompt，imp-app 的取自 app dir，而兩邊都用它命名 design pair，以及一個名稱指不同種類的東西，例如 clean-checkpoints 與 reduce-md 的 **item**，是 recommendation：每個 skill 照樣能跑，但兩個 skill 對那個東西的說法不一致，或兩個 skill 都讀的人會把一個東西當成兩個。
   修法是在其中一個 skill 改名，或者兩者指同一個東西時，讓兩個定義一致。
   entry 引用被檢查的 skill 的那一行，另一個 skill 的那一行則寫在文字裡，例如 `c4/SKILL.md:49`：line reference 只能指 skill directory 裡的檔。

## 5. Cross-platform compatibility

**Why it exists** — 在作者機器上能跑的指令，讀起來與到處都能跑的指令一模一樣，而一次執行中沒有任何東西會真的去執行這些指令，因此這是唯一會問它們能否在不同 shell 下存活的一關。

skill 本身，以及它的 step、reference 與 Python script 所叫用的工具或指令，必須能在 Windows、macOS 與 Linux 上運行——否則就必須聲明它們所假定的平台。
它的 step 也必須在每個 agent 上都能運行：step 寫動作，絕不寫只有某個 agent 才有的工具（[skill-writing.md](../../../rules/skill-writing.md)），也絕不因為某個 agent 會自己做某個動作就省略它。

- 只判定 skill 實際**叫用**的指令，而非僅僅**展示**的指令。
  某個 step，或 step 要 agent 依循的某份 reference，叫 agent 去執行、位於 fenced 區塊或 inline code 區段中的指令才算在範圍內；被當作「不要這麼做」的範例而引用的指令則不算——請把 `backticked`、`fenced` 與前後行文一起讀。
- **已聲明的平台不算缺陷。**
  明說只跑單一平台的 skill——例如建立在 Outlook COM 自動化或 Windows 排程工作之上、並已明言如此的 skill——其 `powershell` 與 `cmd` 指令不予回報。
  判定的是未聲明的假定，絕不判定已聲明者。
- 嚴重度：當 skill 在三個平台之一上會直接失敗、卻未說明時，是 **issue**；當存在可攜的替代寫法、而現行寫法只是縮小了 skill 可運行的範圍時，是 **recommendation**。

1. **Shell commands in steps** — 某個 step 所執行的指令是否使用了平台專屬的內建指令（Windows 的 `copy`、`dir`、`type`、`del`、`move`；macOS 的 `open`、`pbcopy`、`osascript`），卻未指名其他平台上的對應寫法、或未聲明它假定的平台？
2. **Path separators in executable commands** — agent 必須執行的指令中是否帶有 `\` 分隔符？
   反斜線路徑在 Windows shell、批次檔與 config 值中是正確的，但在 bash/zsh 中會壞掉。
   行文中的路徑歸 `Config conformance` 判定——本判準只判定可執行指令中的路徑。
   它也判定這種指令中、由 step 以 prompt 裡的路徑填入的 placeholder，例如 `<original-path>`：prompt 可能給出 `\` 路徑、卻沒有任何 step 要求以 `/` 寫它時，就是 finding。
3. **Script subprocess use** — skill 所指名的 Python script 是否透過 `os.system`、`subprocess.run(..., shell=True)` 或平台專屬執行檔來開子行程，而其實用 `pathlib` 加上 `subprocess` 引數列表即可？
   `shell=True` 是 issue：它把 script 綁死在單一 shell 的引號規則與內建指令集上。
4. **Platform-specific Python APIs** — script 是否呼叫 `os.startfile`、`win32com`、`ctypes.windll`、AppleScript 或類似 API，卻沒有依平台分支、也未聲明平台需求？
5. **External tools assumed present** — skill 或其 script 是否假定某個並非三平台皆標準配備的工具存在（`powershell`、`pbcopy`、`xdg-open`、僅 GNU 版才有的 `sed`/`date` 旗標），卻未指明該需求，也未在存在時給出可攜的替代方案？
6. **Agent-specific tools and assumptions** — 某個 step 是否寫了只有某個 agent 才有的工具，例如 Copilot 的 `vscode_askQuestions` 或 Claude Code 的 `AskUserQuestion`，而它應該寫的是動作，例如問使用者一題多選題？
   名單上的名稱由 `lint_skill.py` rule 11 判定：**lint.txt** 裡 rule 11 的每一行 `[FAIL]` 都是 issue，agent 只判斷不在名單上的名稱。
   這是 issue：其他 agent 都找不到這個工具，因此這個 step 會失敗或被略過。
   被當作「不要這麼做」的範例而引用的工具名稱不算 finding；只是前綴相同的函式或 URL scheme 也不算，例如 script 的 `vscode_url`。
   因為某個 agent 或編輯器會自己做某個動作，step 就省略這個動作，這也是 issue：在其他每個 agent 上，都沒有東西會做這個動作。
   例如一個 step 說不必登記，因為 VS Code 經由 `chat.agentSkillsLocations` 找到每個 skill，而那個 skill 放在 `chat.agentSkillsLocations` 有、`config.yaml` 的 `skillGroups` 沒有的目錄；工作區的 `AGENTS.md` 卻要 agent 只用 `locate.py` 找 skill，而 `locate.py` 只讀 `skillGroups`。
   請讀整份 `SKILL.md` 與工作區的 `AGENTS.md`：對某個 agent 的假設不寫工具名稱，所以沒有任何 fact 會顯示它。
7. **Working data outside the Working Dir** — step 或 skill 所寫明的 script，是否把暫存檔、step 檔或資料檔寫在 `# CONFIGURATION` 所給、本次執行唯一的 Working Dir 之外，而 [run-data-rules.md](../../../rules/run-data-rules.md) 規定一次執行的所有 working data 都放在那裡？
   系統暫存目錄、沒刪掉的暫存目錄與 scratchpad 由 `lint_skill.py` 的 rule 3、5 與 7 判定：**lint.txt** 裡這些 rule 的每一行 `[FAIL]` 都是 issue。
   寫在另一種 Working Dir 中的檔案——Working Dir 是 Checkpoint Dir 的 skill 寫在 `temp\` 的暫存檔，或 Working Dir 是 Temp Dir 的 skill 寫在 `checkpoints\` 的 step 檔——是 issue：一次執行只用一個 Working Dir。
   請讀 `template_shape.working_dir`：`kinds` 與 `paths_after_configuration`，再看各 script 寫入的路徑。
   透過 `tempfile`、`os.tmpdir()`、`mkdtemp` 或 `/tmp` 寫出的檔案是 issue：另一次執行、另一個 agent 與使用者都找不到這些檔案，失敗時也沒有人看得出這次執行做了多少工作。
   recommendation 是：放在 `temp\` 或 `checkpoints\` 但不在一次執行之 Working Dir 中的暫存檔，例如 `temp\{skill}-{what}.py`；執行會寫暫存檔的 script、卻沒有把 Run Number 傳給它的 step；以及移除 Working Dir 或其中檔案的 step 或 script，因為使用者會手動移除它。
   唯一的例外是不可找到 workspace 檔案（例如它的 `config.yaml`）的測試，且它在停止時移除自己的目錄，出錯後也一樣：這不是 finding。
   也請讀 skill 的 `README.md` 的「When the Skill Is Changed」一節，它說人在改動之後怎麼測試這個 skill。
   skill 的測試執行照 run-data-rules.md 所說寫出它的資料，並在 workspace 的 `AGENTS.md` 的「Test Apps」一節所說的地方做測試 app，`AGENTS.md` 有這一節時。
   在系統暫存目錄裡的測試執行，或在別的地方的測試 app，是 recommendation：skill 照樣執行，但另一個 agent 與使用者都找不到測試執行做出的東西。
8. **Paths that follow the current directory or the script's location** — skill 說某個路徑相對於 workspace 根目錄時，step 執行的 script 是否以目前的目錄為準取得它——workspace 根目錄本身、Working Dir，或某個選項給的任何路徑，不論是輸入還是輸出，例如 `--out`、`--report`、`--checkpoint` 或 `--app-dir`——或從它自己的位置找出 workspace 根目錄？
   從 `__file__` 或 `__dirname` 往上找 `config.yaml` 由 `lint_skill.py` rule 4 判定：**lint.txt** 裡 rule 4 的每一行 `[FAIL]` 都是 issue。
   它應該使用 skill 執行時所在 workspace 的根目錄：指令的某個選項指定的目錄，否則是從目前的目錄往上，最近一個 `config.yaml` 含有 `skillGroups` 的目錄。
   從另一個目錄執行時，若資料寫到錯的地方，例如在目前的目錄旁邊多出一個 `checkpoints\`，或沒有任何提示就讀到不是 skill 要的檔案，這是 issue。
   script 在讀寫任何東西之前就報錯停下時，例如 `no SKILL.md at ...`，這是 recommendation：沒有東西寫到錯的地方，但從其他任何目錄執行，這個 step 都會失敗。
   script 從它自己的檔案往上——Python 的 `__file__`、Node 的 `__dirname`——走到某個 `config.yaml` 來找根目錄時，也是 issue：這時，從另一個 workspace 就地讀取 skill group 的 workspace，會讀到另一個 workspace 的 `skillGroups` 與 `reportDir`，並把它的 run record 與 Working Dir 寫到那裡。
   script 從它自己的位置找到的 skill 或其 skill group 的檔案，例如 skill 自己的設定檔，不是 finding：它屬於 skill group，不屬於 workspace。
9. **Argument quoting** — step 叫 agent 執行的指令，是否有參數用單引號包住、裡面又有雙引號，例如 `--json confirmed='["a", "b"]'`？
   請讀 `commands.quoted_arguments`：每一項都是 `SKILL.md` 或該 skill 的 Markdown reference 裡這樣的一個指令參數，附上它的檔案、行號與 `fenced`。
   這是 issue：Windows PowerShell 5.1 把參數交給程式之前會去掉雙引號，程式收到 `[a, b]` 就失敗；bash、zsh 與 PowerShell 7.3 以後則照原樣傳過去。
   修法是把值放進檔案，像 save_step.py 的 `key=@<file>` 那樣，或透過 script 讀檔的選項給它。
   `\"` 這種跳脫不是修法：在單引號裡，bash 與 zsh 會留下反斜線。
   值裡沒有雙引號的，例如 `'[]'`，不是 finding；當成不該做的例子引用的指令，以及聲明只在 bash 或 zsh 執行的 skill 的指令，也都不是。
10. **Line ends of the text files that a script writes** — skill 的 Python script 寫文字檔時，是否給了 `newline='\n'`？
    由 `lint_skill.py` rule 16 判定：**lint.txt** 裡 rule 16 的每一行 `[WARN]` 都是 recommendation，因為 script 在每個平台都能執行，但它在 Windows 寫出 CRLF、在 Mac 寫出 LF，而 [skill-writing.md](../../../rules/skill-writing.md) 要每個 script 寫 LF。

## 6. Dataflow

**Why it exists** — skill 的 Dataflow 是唯一一處能一眼看出每個 step 讀寫什麼的地方，因此讀者會讀它而不去讀各個 step；一次執行中沒有別的東西會拿這張圖去和各個 step 比對，於是一份與 step 脫節的 Dataflow，正好在被倚賴的地方誤導人。

Dataflow 是該 skill 之 `README.md` 的 `## Dataflow`，finding 引用的每一行都是那份檔案的行（`dataflow.file`）。
它以 [data-types.md](skill-groups/common/references/data-types.md) 為準——資料種類，以及要檢查的兩種缺陷——也以 [DFD.md](skill-groups/common/references/DFD.md) 為準——畫出它們的形狀與線條——並以 `SKILL.md` 的各個 step 為準；它如何排列，由 README-tmp.md 的 `## Dataflow` 示範。
留在 `SKILL.md` 的 Dataflow 由判準 1.11 回報，絕不屬於本 check。

- **step 才是實際執行的東西。**
  當圖與某個 step 對該 step 讀寫什麼的說法不一致時，要改的是圖——除非是 step 本身違反了這張圖要檢查的規則，例如某個 record 多了第二個寫入者，那時 finding 針對的是 step。
  以名稱把工作交給另一個 skill 的 step，讀寫的就是那個 skill 所讀寫的：圖上畫出的那個 skill 的讀取或寫入是實際執行的東西，所以要留著，而 step 那一節也不必重述它。
- **只有 step 在執行時讀寫的東西才是一條邊。**
  step 只是引用的文件——它遵循的規則檔、它指名的某一節——不是它讀取的資料，圖上沒有畫它也不是 finding。
- 嚴重度：當圖說了不實的事、或漏掉了實際會執行的東西——一個 step、一次讀、一次寫、一個寫入者——是 **issue**；只有畫法不對、但所說的沒有一件不實——顏色、圖例的一行——是 **recommendation**。

1. **Every step, named exactly** — Workflow 的每一個 `## Step N` 是否都是圖中的一個 step，名稱與它的標題完全相同、連編號一起；圖上又是否沒有把不是 step 的東西畫成 step？
   請讀 `steps_not_drawn` 與 `processes_not_steps`。
   漏掉或名稱不符的 step 是 issue：拿這張圖去對照 Workflow 的讀者，不是找不到那個 step，就是找到另一個。
2. **Shapes and lines** — Dataflow 是否畫成一張 mermaid 流程圖，圖下附有說明每種形狀與每種線代表什麼的圖例？
   每個節點是否都以它的種類在 DFD.md 中的形狀畫出——external input 是平行四邊形、one-run data 是旗形、record 是圓柱、step 是圓角方框、執行 RSDC system 程式的 step 是雙邊框、skill 之外的 role 是六角形？
   箭頭是否恰好在它的資料被寫進 record、或被轉成 record 的內容時才是藍色，又是否沒有任何實線箭頭直接連接兩份資料？
   順著每個箭頭的資料看它最後到哪裡：資料繼續進入某個 record 時，箭頭是藍色，中途經過旗形也一樣，就像 DFD.md 的 Query 一路進入 Search counts；資料停在它到達的 step、或只控制那個 step 時，箭頭是黑色，就像同一個 Query 停在 Search。
   參數、設定或規則檔即使有某個值或某句話被 step 寫進 record，仍是黑色，正如 DFD.md 對參數與設定的說法：它只決定 step 怎麼做，就像 `config.yaml` 給一個 skill 的 group，決定它在 skills.md 上的區段。
   規則檔是內容告訴 step 怎麼做的檔案，例如準則、DFD.md 或 compile SOP；record 記的是某個檔案本身的事實——它的標題、它的 term 或它的指紋——時，從那個檔案來的箭頭是藍色，就像從兩份 template 到 facts.yaml 的箭頭。
   請讀 `mermaid_blocks`、`nodes`、`edges`、`edges_between_data` 與 `legend_lines`。
   沒有圖的 Dataflow 是 issue，因為沒有東西可讀；形狀說錯了節點的種類也是 issue，因為讀者正是靠形狀得知這份資料是否活得比這次執行久；兩份資料之間的實線箭頭同樣是 issue，因為它畫出了沒有任何 step 搬動的資料移動。
   顏色或圖例不對是 recommendation。
3. **Agreement with the steps** — 圖上說每個 step 讀寫的東西，是否與該 step 自己那一節在執行時讀寫的相符？
   逐一拿每個 step 的那一節，去比對它的箭頭。
   也讀 `run_number_reads_not_drawn`：每一項都是用到本次執行的 Run Number、卻沒有實線箭頭從 Step 0 所寫的資料連過來的 step；確認是否有從 Step 0 讀到這個值的地方畫來的箭頭畫出這次讀取，沒有就是 issue。
   這份清單只列 Run Number：請讀每個 step，找出它用到的 Step 0 給出的其他值，例如 `{skillGroups.common}`，以及它讀寫的每一個資料檔。
   Step 0 給出、之後某個 step 用到的值，是那個 step 的一次讀取，即使 step 只用它來找檔或放檔，例如 Run Number 或一個解析好的路徑：從存放這個值的旗形畫來的箭頭，或從 Step 0 讀到它的地方畫來的箭頭，例如 Workspace configuration，都畫出了這次讀取，兩者有一個就夠了。
   檢查某個檔案在不在時，若沒有它 step 的做法就不同，例如停止、詢問或略過工作，這就是對那個檔案的一次讀取，例如 Step 0 在 source file 不在時停止這次執行：從那個檔案畫到該 step 的箭頭畫出這次讀取；step 從檔案只得知它在不在時，箭頭是黑色。
   Step 0 檢查 skill 執行所需的檔案在不在——它的 script，以及它讀的 reference、規則與 template——不算讀取：這些檔案每次執行都一樣，這個檢查只會找出不完整的 skill，README-tmp.md 也沒有為它畫箭頭。
   不論哪一邊有缺口都是 issue：圖上漏掉的讀取，是沒人畫出來源的資料；漏掉的寫入，是沒人看得見寫入者的 record。
   step 讀回自己寫的東西，以及 step 只在對話中顯示的東西，都不算缺口：兩者都沒有藏起資料從哪裡來，或誰寫了某個 record。
4. **One writer per record** — 每個 record 是否都恰好只有一個寫入者：Working Dir 中的每一份資料檔、每一個 step 檔、MD report 的每一節？
   請讀 `multi_writer_records` 與 `records_edited_in_turn`。
   較後的 step 不讀取就直接寫入的 record 是 issue，不論是圖上這樣畫、還是 step 真的這樣做：重跑其中一個，就會悄悄抹掉另一個的結果。
   較後的每個寫入者也讀取它的 record——雙向箭頭——是依序編輯，不算缺陷（data-types.md）；只需判斷重跑第一個寫入者，對它之後的編輯會怎樣，各 step 沒有說明就是 recommendation，例如第一個寫入者不先問就覆寫，而較後的 step 又沒有重新執行。
5. **No data without a source** — step 讀取的每一份資料，是否都是 external input、由 skill 之外的 role 提供，或由某個 step 寫出？
   請讀 `unsourced_data`。
   沒有任何東西提供的資料是 issue：沒有人負責產生它，要到它第一次缺席時才會被發現。
   `unsourced_data` 只讀圖：它列出沒有任何箭頭到達的節點，絕不列出 step 從一個有來源的節點需要、卻不在其中的項目。
   所以也要讀每個 step 的區段：對它所用的每一項資料，找出寫出那份資料的 step 或 script 說它寫了什麼；由 script 寫出時，就讀那支 script。
   step 使用、卻沒有任何 step 或 script 寫出的項目也是 issue，例如 c4 的 Step 4 要找出沒有出現在任何 view 的元素，而它讀的 `check.json` 只有每個 view 的元素數目。
   skill 較早的一次 run 所寫、而這次 run 只讀取的資料，依 data-types.md 的例外，是這次 run 的 external input，例如 c4 的 previous run 的 `step_0.yaml` 與 `model.yaml`：沒有箭頭進入的平行四邊形不是 issue。
   圖例必須說明是較早那次 run 的哪個 step 寫了它，以及這次 run 怎麼找到那次 run，例如 prompt 的一行；圖例沒有說明這些就是 recommendation。
6. **No read of a later write** — 是否有任何 step 讀取較後 step 所寫的東西？
   請讀 `reads_of_later_writes`。
   每一筆都是 issue：那是發生在資料上的 forward reference，與判準 1.7 在各個 step 的行文中所判定的是同一種缺陷。
   也請讀 `records_read_as_found`：其中每一筆是第一個寫入者也讀取它的 record，所以在那個寫入者之前的 step 讀到的是它原本的樣子，掃描器因此把它們排除在 `reads_of_later_writes` 之外。
   請確認這份 record 在執行開始之前就已存在，例如執行會編輯的檔案，像它所處理的 skill；若是執行才建立它，那些 step 讀的就是一份還沒有人寫的 record，每一筆仍是 issue。
   Workflow 把每次執行導向一個 step 時，例如 imp-app 的 command，兩個從不在同一次執行裡跑的 step 不算一筆：編號較小的 step 讀的是另一個 step 在較早的執行裡寫的東西，就像較後的 command 讀較早的 command 留在 app dir 裡的 record，沒有一次執行讀到它在讀之後才寫的東西。
   請在 Workflow 裡確認這個導向：與讀的 step 在同一次執行、在它之後跑的 step，仍算一筆。
