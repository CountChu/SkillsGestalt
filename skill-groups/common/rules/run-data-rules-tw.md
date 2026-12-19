# Run Data Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-06`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：checkpoint、folder、handoff、handoff file、handoff files、model、scratchpad、temp dir、untracked file、wildcard、step saver。

這些規則說明 skill 的一次執行把它的資料寫在哪裡，以及什麼時候移除這些資料。
一次執行寫兩種資料：

- **一次執行的 working data** 把每個 step 的輸出交給之後的 step。
  它也幫助這次執行完成它的工作，並在它停下之後接著做。
  執行結束後，沒有人、也沒有 skill 必須讀它。
- **最後的輸出**是執行結束後，人、另一個 skill 或之後的分析要讀的資料。

## The Number of a Run

- **每次執行都有一個編號，就是 Run Number，Step 0 以 step saver，也就是 `{skillGroups.common}/scripts/` 中的 `save_step.py --new-run`，取得它。**
  它的格式見 [save_step.md](../scripts/save_step.md) 的「The Shape of the Run Data」一節。
- **一次執行的 Working Dir、run record 與 handoff 檔使用同一個編號。**
  所以你可以在每個目錄中找到同一次執行的資料，而這些檔案不必互相引用。

## The Working Data of a Run

### The Working Dir

- **一次執行的 Working Dir 存放這次執行所有的 working data。**
  它是 workspace 根目錄下列兩個目錄之一：
  - **Temp Dir**，`temp\{skill}\{yymmdd}.{N}\`。
  - **Checkpoint Dir**，`checkpoints\{skill}\{yymmdd}.{N}\`。
- **這兩個目錄的結構相同。**
  每個目錄永遠是同一個。
  你不能在 `config.yaml` 中設定它。
  這兩個目錄都在 `.gitignore` 中，所以其中的檔案都不會進入 commit。
- **寫 skill 的人在 skill 的 CONFIGURATION 一節從這兩個目錄中選一個，如 [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) 的規則 2 所說。**
  在 CONFIGURATION 一節之後，skill 使用 Working Dir 這個名稱。

### Step Files

- **每個 step 以 step saver 把它的輸出寫進 Working Dir 中自己的 step 檔。**
  之後的 step 從 step 檔讀取這些輸出，不再計算一次。
  另外，同一次執行的後一個 command 也讀取它們，例如 asd-ste 的 `replace` command。
  step 檔的名稱與內容見 [save_step.md](../scripts/save_step.md) 的「The Shape of the Run Data」一節。
- **一次執行的資料檔也放在它的 Working Dir 中。**
  每個 skill 都在自己的 MUST FOLLOW 一節中寫出每個資料檔的名稱。

### Temporary Files

- **把一次執行的每一個暫存檔都放進它的 Working Dir。**
  暫存檔是一次執行寫出、但不是 step 檔、資料檔或其 skill 的輸出的每一個項目。
  例如做測試或檢查的臨時 script，以及這次執行保留下來的指令輸出。
  其他例子是這次執行在寫出輸出之前使用的 JSON 檔，以及為了測試而做的目錄臨時副本。
- **沒有 Working Dir 的 skill，可以在另一個 skill 的一次執行中運作。**
  這時它把要保留的每一個檔放進那次執行的 Working Dir。
  因此這些檔跟著使用它們的那次執行。
- **Working Dir 中檔案的名稱說明檔案的功能**，例如 `facts.yaml`。
  名稱不以 skill 的名稱開頭，因為 Working Dir 的路徑已經寫出 skill 與這次執行。
  所以兩次執行不會用到同一個檔案。
- **step 執行的 script 也把它的暫存檔放進這次執行的 Working Dir。**
  step 把 Run Number 交給 script，由 script 組出 Working Dir 的路徑。
  script 不使用系統的暫存目錄。
  它擋下的函式與例外，見 [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) 的規則 3。
- **step 執行的 script 使用 skill 執行時所在 workspace 的根目錄。**
  如果 step 的指令給出根目錄，script 就使用那個根目錄。
  如果沒有，script 從目前的目錄找出根目錄，如 lint_skill.md 的規則 4 所說。
  它不從它自己檔案的位置找出根目錄。
- **不在 skill 的執行中運作的 script，把它的暫存檔放進 `temp\`。**
  它的目錄名稱以 script 的名稱開頭，例如 `temp\publish-gestalt-index-{pid}\`。
  script 在停下之前移除這個目錄。
  lint_skill.md 的規則 5 檢查 skill 的 script 有沒有移除它。

### The Removal of the Working Dir

- **skill 不移除 Working Dir，也不移除其中的檔案。**
  在完成工作之前就停下的執行，把它的檔案留在 Working Dir。
  這些檔案顯示出它做了多少工作。
- **`temp\` 與 `checkpoints\` 中的每個項目都可以在你想要的時候安全地手動移除。**
  移除一個項目時，寫出它的完整名稱。
  不要使用萬用字元，因為萬用字元也可能符合另一次執行的檔案。

## The Last Outputs

### The Run Record in `database\skill-runs\`

- **一次執行的 run record 是 `database\skill-runs\{skill}\{yymmdd}.{N}.yaml`。**
  它記下這次執行每個 command 的 prompt、AI model、執行開始與停下的時間，以及它的結果。
  不要移除它。
- **每個 step 結束時以 step saver 更新 run record。**
  最後一個 step 結束時，加上 `--last`。
  所以執行在最後一個 step 之前停下時，它的 run record 會說出它停在哪一個 step。
  run record 的欄位見 [save_step.md](../scripts/save_step.md) 的「The Shape of the Run Data」一節。

### Handoff Files in `handoff\`

- **handoff 檔是一次執行為另一個 skill 產生的資料。**
  這次執行每次都重新產生它，由另一個 skill 讀取。
- **一次執行的 handoff 檔是 workspace 根目錄的 `handoff\{skill}\{yymmdd}.{N}.md`。**
  `{skill}` 是寫出這個檔案的 skill。
  每個 handoff 檔都是 Markdown 檔。
  這個目錄在 `.gitignore` 中。
- **寫出 handoff 檔的 skill，在自己的 MUST FOLLOW 一節中寫出它。**
  讀取這個檔案的 skill，寫出是哪個 skill 寫的。
- **讀取 handoff 檔的 skill，讀使用者指定的檔案。**
  使用者沒有指定時，它讀編號最大的檔案。
  它說明自己讀了哪個檔案。
- **skill 不移除 handoff 檔。**
  在你想要的時候手動移除它。

### Shared Data in `database\`

- **workspace 根目錄的 `database\` 包含許多 skill 使用、並在多次執行中累積的資料**，例如 `database\skill-runs\`。
  一次執行在這些資料中加上內容，或改變它。
  它不會每次都重新產生這些資料。
  一次執行每次為另一個 skill 重新產生的資料是 handoff 檔。
- **寫出 `database\` 中某個檔案的 skill，在自己的 MUST FOLLOW 一節中寫出這個檔案的名稱。**
- **不要移除 `database\` 中的資料。**
  這個目錄在 `.gitignore` 中。

### MD Reports in the Report Directory

- **一次執行的 MD report 放在 report 目錄中，它的 skill 的資料夾裡。**
  `config.yaml` 的 `reportDir` 給出 report 目錄，預設是 workspace 根目錄的 `report\`。
  Git 保留 report 目錄。
  MD report 給人閱讀。
  [report-md-rules.md](report-md-rules.md) 說明怎麼寫它。
  lint_skill.md 的規則 6 擋下寫 `report\` 路徑、而不是 `{reportDir}` 的 `SKILL.md`。
- **MD report 的 `Run record` 欄位寫出這次執行的 run record 的路徑。**

## The Vault and the Obsidian Links

- **每個 workspace 的根目錄都是一個 Obsidian vault。**
  根目錄包含 `.obsidian` 目錄。
  vault 的名稱是根目錄的名稱。
- **Git 保留 `.obsidian` 目錄，但不保留 `.obsidian\workspace.json`。**
  每次 Obsidian 開啟這個 vault，它都會改變 `workspace.json`。
- **一個檔案的 `obsidian://` 連結，從 [obsidian_link.py](../scripts/obsidian_link.py) 取得。**
  把檔案的路徑給這個 script；要 Markdown 連結時，加上 `--md`。
  script 找出檔案的 vault：檔案上面最近的、包含 `.obsidian` 目錄的目錄。
  對 workspace 中的檔案，這個 vault 是 workspace 的根目錄。
- **如果 script 寫出警告，說 vault 不在 Obsidian 的 vault 清單中，告訴使用者。**
  使用者在 Obsidian 中開啟這個 vault 一次之後，這個連結才能開啟。

## Locations That You Must Not Use

- **不要使用 agent 的 scratchpad。**
  例如，Claude Code 的每個 session 都有自己的 scratchpad。
  [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) 的規則 7 擋下使用 scratchpad 的 `SKILL.md`。
- **不要使用系統的暫存目錄：使用 Working Dir。**
  例外見 [lint_skill.md](../skills/check-skill/scripts/lint_skill.md) 的規則 3，例如不可以找到 workspace 檔案的測試。
- **不要把一次執行的資料放在 workspace 的根目錄。**
  執行寫在那裡的檔案是未追蹤的檔案，*但 git 不會忽略它*。
  所以它會在 `git status` 中顯示成雜訊。
  另外，如果你在 commit 之後使用 `git clean -fd`，它會移除這個檔案，而且不會先取得你的同意。
  同時，`git clean -fd` 會移除與它相鄰、屬於其他執行的所有檔案。
- **不要把一次執行的資料放在它的原始檔旁邊。**
  一次執行所有的 working data 都用 Working Dir。

## Directories That These Rules Do Not Control

**app 的 `temp\` 目錄是另一個目錄。**
app 可以有一個 `temp\` 目錄，放它的某個 stage 交給下一個 stage 的資料。
這個目錄是 app 的一部分。
app 的 design document 說明它。
這些規則不適用於它。

**另外，`__pycache__` 不是一次執行的暫存檔。**
當你在 script 所在的目錄執行它時，Python 會產生 `__pycache__` 作為副作用。
另外，git 會忽略它。
移除 `__pycache__` 是可選的。
