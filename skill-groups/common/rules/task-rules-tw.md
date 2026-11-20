# Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-15`  `d7c1ecdbb1c5`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：answer、blob、bold、bug、build、chapter、character、chore、column、command、commit、content、day、directory、document、feature、file、format、hash、heading、hunk、icon、indent、index、legend、line、link、list、list marker、lowercase、note、paragraph、path、prefix、pull request、question、rendering、repository、root、section、sentence、server、session、shell、skill、stage、status、subject、subtable、summary、table、template、term、test case、text、title、topic、tree line、twin、URI、URL、user、vault、wikilink、word、work item、workspace。

這些規則說明怎麼寫一個 workspace 的 task，以及怎麼維護它們的摘要表。
task 是一次 session 結束之後仍要繼續、而且會完成的工作。
每次某個條件成立就要再做一次的工作是 chore，不是 task。
[chore-rules.md](chore-rules.md) 說明怎麼寫 chore。

## Files

- **每個 workspace 把它的 task 放在根目錄的 `tasks/` 目錄，一個 task 一個檔案。**
  檔名是 `Task N.md`：`Task` 這個字、一個空格，以及 task 的編號。
  在檔案裡寫明 task 目前的狀態，以及這個 task 改動的檔案。
  這樣，沒有開始這個 task 的 session 也能接手。
- **摘要表在 workspace 根目錄的 `dashboard/task-summary.md`，不在 `tasks/`。**
  它有開頭說明與四節，裡面有表 1、表 2、表 3，以及狀態圖示的圖例。
  先讀表 1 與表 2。
  再只開你需要的那個 task。
- **workspace 也可以把 task 放在別的目錄，例如它的 vault。**
  這時在 `config.yaml` 設 `tasksDir`。
- **workspace 也可以把摘要表放在別的檔案。**
  這時在 `config.yaml` 設 `taskSummary`。
  摘要表可以放在 task 以外的目錄。
  這兩個值可以只設一個，也可以兩個都設。
  task 所在的 vault 的根目錄不是 workspace 的根目錄時，也設 `vaultDir`。
  `AGENTS.md` 會用這兩個值寫出路徑與檢查的指令。
- **workspace 只放它自己的 task。**
  task 記錄的是在它自己 workspace 的檔案上做的工作。
  一個 workspace 用了另一個 workspace 的 skill group，就可以提到那個 workspace 的 task。
  workspace 不提到用了它的 skill group 的那些 workspace 的 task。
- **每個 task 檔都用繁體中文寫。**
  [tw-keep-english.md](../references/tw-keep-english.md) 列出的每個 term 都留英文，和 TW twin 一樣。
  task 檔沒有 TW twin。
  章名與 Status 項的狀態字是中文，`check_tasks.py` 照原樣讀它們。
- **task 檔裡出現這份清單的 Flagged 譯法，`check_tasks.py` 每一處給一個 warning。**
  warning 不會改變檢查的結果。
  如果一份 task 檔是在談譯法，就在它的標題下一行加 `<!-- keep-english: off -->`，檢查會略過這份檔。
  如果某一行是在談某個譯法，就在那一行的清單符號之後加 `<!-- keep-english: ok -->`。

## Links

- **連到 task 或其他筆記時用 wikilink，例如 `[[Task 2]]`。**
- **連到 repository 裡的程式、skill、規則或文件時用 Markdown 連結。**
  路徑從 task 檔所在的目錄算起。
  這類檔案常常同名，例如 `SKILL.md` 與 `README.md`，wikilink 會指到錯的檔案。
- **提到 commit、pull request、build 或 work item 時，用含完整網址的 Markdown 連結。**
  這些項目在伺服器上，例如 Azure DevOps。
  test case、bug 與 feature 也是 work item。
  所以伺服器上每個項目的編號都要有連結。
- **連結的文字是短的 hash 或編號。**
  例如 `[a798480e68](https://<server>/<repository>/commit/<full hash>)`。
  網址裡是 commit 完整的 hash。
  commit 也可能只在本機的 repository 裡。
  這時只寫它短的 hash，不加連結，並寫明它不在伺服器上。
- **提到別的 workspace 的 task 時，寫成文字 `Task N @ <workspace>`，例如 `Task 62 @ SkillsGestalt`。**
  不要寫成連結。
  wikilink 只在它的 workspace 的 vault 裡找檔案。
  兩個 repository 不並排時，連到另一個 repository 的 Markdown 連結就會斷。
- **摘要表裡的連結不要寫別名，例如 `[[Task N|text]]`。**
  表格用 `|` 分欄。

## Numbers

- **新 task 的編號，是這個 workspace 用過的最大編號的下一個。**
  這個最大編號可能在摘要表的 `空號：` 那一行。
- **號碼用過就不再用。**
  task 搬到別的 workspace 之後，這個 workspace 裡沒有檔案用它的編號，這不是錯誤。
  號碼再用一次，以它為前綴的 commit 就會指到兩個 task。
- **task 或 sub task 搬到別的 workspace 時，把它的號碼加進 `空號：` 那一行。**
  這一行在摘要表的圖例下面，例如 `空號：18.1、18.3、28。`。
  每個號碼寫一次，號碼之間用 `、` 分開。
  再寫一句說明：這一行的 task 搬到了別的 workspace，它的號碼不會再有 task 用。
  每個號碼都有檔案時，不寫這一行。
- **`check_tasks.py` 確認從 1 到最大編號的每個號碼，不是有檔案，就是在這一行。**
  有檔案的號碼不在這一行。

## Sub Tasks

- **一個 task 可以有 sub task，每個 sub task 一個 `Task N.M.md` 檔。**
  sub task 的標題是 `# Task N.M - 標題`，wikilink 是 `[[Task N.M]]`。
  M 在每個 task 裡從 1 起，編號的規則也適用於它。
- **只靠編號表示 sub task 屬於哪個 task。**
  不要為此另加一行。
  task 的 Depends on 項不列它的 sub task。
- **sub task 的格式和 task 一樣**：它也從 Task-tmp.md 做出來。
- **sub task 的內容只寫在那個 sub task。**
  之後的紀錄也只寫在那裡。
  task 本身只留 sub task 清單，以及所有 sub task 共用的規則與決定。
  清單每項一行：連結、狀態圖示與標題，例如 `- [[Task 32.1]] ✅ DFD`。
- **sub task 的狀態改變時，改它自己的 Status 項與摘要表中的圖示。**
  也改它在 task 的 sub task 清單中的圖示。

## The Summary Table

- **摘要表的檔案有三張表。**
  表 1 只列圖示是 🔄 的 task：已經開始、尚未完成的 task。
  表 2 以它的子表列出圖示是 ⬜ 或 🔄 的 task：尚未完成的 task。
  所以圖示是 🔄 的 task 在表 1 與表 2 都有。
  表 3 列出所有 task。
  三張表依編號排列。
- **摘要表的檔案有四個 `##` 節，依序是 `## 1. 正在進行的`、`## 2. 尚未完成的`、`## 3. 所有 Task` 與 `## 4. 圖例`。**
  `1. 正在進行的` 有表 1。
  `2. 尚未完成的` 有表 2 的子表。
  `3. 所有 Task` 有表 3。
  `4. 圖例` 有狀態圖示的圖例與 `空號：` 那一行。
  圖例緊接在 `4. 圖例` 的標題下面。
- **表 1 與表 3 的前面，用一行粗體寫那張表的編號與名稱。**
  名稱是 `**表 1：正在進行的 task**` 與 `**表 3：所有 task**`。
  `check_tasks.py` 以那一行找到表 1，所以不要改它。
  表 2 沒有自己的粗體行：表 2 的每張子表有自己的粗體行。
- **表 1 與表 2 的每張子表的欄是 `Task`、`Title`、`Status` 與 `Depends on`。**
  表 3 的欄是 `Task`、`Raised`、`Title`、`Status` 與 `Depends on`。
- **表 1 或表 2 的一列就是表 3 的一列，只是沒有 `Raised` 欄。**
  列的順序和表 3 相同。
- **sub task 的上面放它的 task 那一列，在同一張表裡。**
  那個 task 的狀態不同時也一樣。
  在每張表中，每個 task 的最後一個 sub task 用線條 `└─`，其餘的 sub task 用 `├─`。
  沒有 task 是 🔄 時，保留表 1 的粗體行與前兩列。
  表 2 沒有 task 時，它沒有表。
- **表 2 把 task 分組，每組一張子表。**
  子表的前面，用一行粗體寫它的編號與名稱：`**表 2.N：<title>**`。
  子表編號 2.1、2.2、2.3 以後，依這個順序排列。
  sub task 放在它的 task 的子表裡。
  每張子表都有一列以上。
- **在表 2 加一列時，重新檢視所有的子表。**
  可以新增、合併、拆開子表，或改它的名稱。
  然後子表從 2.1 重新編號，並把各列移到它的子表。
- **新增 task 時，在表 3 的最上面加它的一列，因為最新的 task 排在最前。**
  它的狀態是 ⬜ 時，也在表 2 中它的子表加它的一列。
  它的狀態是 🔄 時，也在表 1 與表 2 各加它的一列。
- **改表 3 的一列時，也改表 1 與表 2 中的同一列。**
  task 的狀態改變時，把它的那一列放進新狀態的每張表。
  從其他的表拿掉它的那一列。
  新的狀態是完成或取消時，從表 1 拿掉它的那一列。
  在表 2，把它的那一列移到它的子表中其他列的後面。
  一張表還有那個 task 的 sub task 時，在那張表保留這個 task 的那一列。
- **表 2 保留完成或取消的 task 兩天。**
  這兩天是它的 `7. 日誌` 最後一個日期 section 的那一天，以及下一天。
  在它的主題的子表中，它的列放在尚未完成的 task 的列後面。
  那張子表不在時，重新建它。
  尚未完成的 task 的 sub task，仍然放在那個 task 的正下方。
- **每次改摘要表的檔案時，拿掉過了兩天的完成或取消的 task 的列。**
  `check_tasks.py` 對這種列給一個警告。
- **sub task 的列放在它的 task 那一列的正下方，依編號由小到大。**
  在 sub task 的連結前加上線條。
  最後一個 sub task 寫 `└─ [[Task N.M]]`。
  其餘的 sub task 寫 `├─ [[Task N.M]]`。
  新增 sub task 時，把原本最後一列的 `└─` 改成 `├─`。
  Depends on 欄裡的連結前不加線條。
- **Depends on 欄重複 Depends on 項的連結，每個連結後面接那個 task 現在的圖示**，例如 `[[Task 1]] ✅`。
- **task 的狀態改變時，改它自己的 Status 項與表中的圖示。**
  每個連到它的列，Depends on 欄中它的圖示也要改。
- **狀態圖示是：⬜ 尚未開始、🔄 進行中、✅ 完成、⊘ 取消。**
  表下方的圖例列出它們。
- **task 停下來、不會完成時，用「取消」。**
  在 Status 項寫明原因，例如 `取消——改由 [[Task 7]] 處理`。
  保留這個 task 的檔案，以及它在表中的那一列。
  檢查 Depends on 項連到它的每個 task。
  那個 task 現在不能做時，改它的 Depends on 項。

## The Task File

### Template

- **每個 task 檔都從 [Task-tmp.md](../templates/Task-tmp.md) 做出來。**
  把 template 裡的每個 `{NAME}` 換成它的值。
  template 依序給出檔頭、七個 `##` 章與它們的 `###` section。

### Head

- **檔頭依序有五項：Status、Goal、Raised、Depends on 與 Related。**
  每一項寫成一行粗體，例如 `**Status**：`。
  在它下面放一個清單；Related 則放一個表格。
  每個清單與表格後面空一行。
- **Status 清單只有一項：狀態與進度，寫成一行。**
  例如 `- 進行中——「規劃」已收集資料，還沒問使用者`。
  進度寫出工作做到哪裡。
  task 完成時，寫一行簡短的結果；task 取消時，寫取消的原因。
  其他內容寫在 `2. 結論`、`3. 規劃`、`4. 要做的` 與 `7. 日誌`。
- **Goal 清單寫出 task 完成時必須有的結果。**
  每個結果寫一項。
  一個結果有幾個部分時，在它那一項底下，把每個部分寫成一個子項。
  template 的 `{GOAL_PART}` 那一行表示一個子項。
  子項底下不要再放子項。
  結果沒有部分時，刪掉它那一項底下的 `{GOAL_PART}` 那一行。
- **Raised 清單只有一項：task 的日期與提出的原因。**
  例如 `- 2026-11-18，…`。
- **Depends on 清單只寫這個 task 之前必須先完成的 task。**
  它們完成之前，這個 task 不能做，或做了之後還得重做。
  每個 task 寫一項，只寫它的連結。
  沒有必須先完成的 task 時，寫一項 `- —`。
  這個清單只寫同一個 workspace 的 task。
- **在 Related 表格裡，寫出只是和這個 task 有關係的 task。**
  表格有 `Task` 與 `Reason` 兩欄，每個 task 一列。
  `Task` 寫成 `[[Task N]] - <title>`，標題用摘要表的表 3 給的標題。
  `Reason` 寫它的關係。
  別的 workspace 裡必須先完成的 task，也寫在這裡，寫成 `Task N @ <workspace> - <title>`。
  沒有 task 和這個 task 有關係時，寫一項 `- —`，不放表格。

### Chapters

- **七個 `##` 章依序編號 1 到 7，章名就是 template 的章名。**
  沒有內容的章，寫 `—`。
  不要拿掉這一章。

### `1. 背景`

- **在 `1. 背景` 裡，寫出這個 task 為什麼開始，以及動手之前的現況。**
  寫出這個 task 相關的檔案與數字。
  這樣，沒有開始這個 task 的 session 也能接著做。
  不要在這裡寫結果或做法：它們寫在 `2. 結論`、`3. 規劃` 與 `7. 日誌`。

### `2. 結論`

- **在 `2. 結論` 裡，用簡短的項目寫出 task 的結果。**
  寫出這個 task 做了哪些工作，以及每一部分的結果。
  寫出這個 task 做了哪些改動，以及還留下哪些問題。
  細節寫在 `7. 日誌` 的哪一個 topic，就指出那個 topic。
  `7. 日誌` 改了，`2. 結論` 也要跟著改，讓兩者一致。
  task 還沒有結果時，寫 `—`。
- **`2. 結論` 裡能用表格呈現的部分，都用表格。**
  例如每一次執行、改動與問題，都用表格列出。

### `3. 規劃`

- **在 `3. 規劃` 裡，先準備好工作，再做。**
  首先，收集足夠的資料。
  接著，對使用者提出問題，直到工作清楚為止。
  用 template 的四個 `###` section。
  它們寫出要收集的資料、收集到的資料、問題與回答。
  得到所有回答之後，才寫 `4. 要做的`。
- **要收集的資料與要問使用者的問題，每一項的開頭都寫圖示，和 `4. 要做的` 的 step 一樣。**
  收集到它的資料，或使用者回答了它，這一項就是 ✅。
  不收集或不問了，這一項就是 ⊘，後面寫出原因。

### `4. 要做的`

- **在 `4. 要做的` 裡，每一項寫成 `- ⬜ Step N - <work>`，step 依序排列。**
  開始一個 step 但還沒完成時，把 ⬜ 改成 🔄。
  一個 step 完成時，把圖示改成 ✅。
  使用者取消一個 step 時，把圖示改成 ⊘，並在 step 後面寫出原因。
- **在 task 檔裡，不要在清單項目的開頭寫 `[ ]` 或 `[x]`。**
  Obsidian 把這種項目顯示成方框，完成的項目還會畫上一條刪除線。
  改用 ⬜、🔄、✅ 與 ⊘：它們是摘要表的圖示。
  task 檔有這種項目時，`check_tasks.py` 會報 FAIL。
- **每個 step 動手之前，都必須夠具體。**
  具體的 step 寫出要改的檔、怎麼改，以及改完之後要做的檢查。
  它也寫出結果記在哪裡。
  有 step 不夠具體時，回到 `3. 規劃`。
  對使用者提出問題，直到每個 step 都夠具體為止。

### `5. 驗證`

- **在 `5. 驗證` 裡，寫出怎麼確認這個 task 已完成。**
  寫出要做的檢查，以及每項檢查必須得到的結果。
  做了一項檢查，就在它後面寫出結果。
  有一項檢查沒有得到它的結果，task 就還沒完成。

### `6. 知識`

- **在 `6. 知識` 裡，寫這個 task 中可以寫進 `write-topic` 的 topic 的內容。**
  用格式裡的三個 `###` section。
  在 `適合寫成新 topic` 裡，寫新 topic 的標題、內容與來源。
  在 `適合併進現有 topic` 裡，寫要併進哪個 topic，以及要補的內容。
  在 `不算知識` 裡，寫只屬於這次工作的事實，例如某一個檔案的路徑。
  該由另一個 task 修的工具問題，也寫在那裡。
- **新 topic 的標題不要用 `#`、`^`、`[`、`]` 或 `|`。**
  標題就是 topic 檔的檔名。
  在 Obsidian 裡，連結找不到檔名含有其中任何一個字元的檔案。
- **`6. 知識` 的一個項目寫進 topic 之後，在它前面加上 ✅，並加一個連到那個 topic 的連結。**
  topic 在 task 檔所在的 vault 時，用 wikilink，例如 `[[<Title>]]`。
  topic 在別的 vault 時，用連到 Obsidian URI 的 Markdown 連結，例如 `[<Title>](obsidian://open?vault=<vault>&file=<path>)`。
  `<vault>` 是 vault 目錄的名稱，`<path>` 是 topic 檔從那個目錄算起的路徑。
  URI 裡的每個空格都寫成 `%20`。
  還沒檢視過這個 task 的這類內容時，這一章只寫 `—`。
- **一個檔案的 vault，是從它往上最近一個含有 `.obsidian` 目錄的目錄。**
  `write-topic` 的 topic，vault 就是 `config.yaml` 的 `wikiDir` 指定的目錄。
  在 Obsidian 與 `check_tasks.py` 中，wikilink 都只在 task 檔所在的 vault 裡找檔案。
  Obsidian 找不到這個檔案時，點這個 wikilink 會在那個 vault 裡建一個空的筆記。

### `7. 日誌`

- **在 `7. 日誌` 裡，照時間順序寫下做過的工作、改動與找到的事實。**
  每天寫一個 `### yyyy-mm-dd` section。
  檔案裡第一個日期 section 一定是 Raised 項的日期。
  之後的每一天都放在它後面。
  在一天的 section 裡，每個 topic 寫一個 `#### <topic>` section，照工作的順序排列。
  同一天再改這個 task，就補在那一天的 section。
- **一天結束之後，重寫那一天的 section，只留 `#### 當天摘要` 與 `#### 當天成果` 兩個 topic。**
  當天的 section 不要這樣做。
  寫新的一天的 section 之前，檢查它前面的日期 section。
  還有其他 topic 的，都這樣做。
  task 的狀態改成完成或取消時，最後一個日期 section 也這樣做。
- **在 `#### 當天摘要` 裡，那一天的每個 topic 寫一項，項目寫 topic 的名稱。**
  每一項下面寫一到五個子項，寫出那個 topic 的工作。
  然後拿掉那一天的 topic。
- **在 `#### 當天成果` 裡，寫那一天結束時的成果，不寫成果之前的過程。**
  先寫 `- 狀態：<status>` 這一項，內容是那一天結束時的 Status 項。
  這個狀態照抄那一天最後一個改到 task 檔的 commit。
  那一天沒有 commit 改到這個檔時，寫那一天的 section 所顯示的狀態。
  然後寫成果：改動、決定、commit，以及留下的問題。
  那一天的表格放在這裡，編號不變。
- **在 `#### 當天成果` 裡，commit 只在本地 repository 時，寫一次就好。**
- **在 `7. 日誌` 裡，只寫為了這個 task 的 Goal 所做的工作。**
  其他工作寫在那件工作的 task，或寫在新的 task。
- **日期只寫在 `7. 日誌` 的日期 section 標題。**
  不要在 `3. 規劃` 裡寫日期，也不要在 topic 或它的 section 的標題寫日期。
  `#### 當天成果` 的狀態那一項是照抄的，所以可以有日期。

### Tables and Style

- **內容在比較幾個項目、把項目分類，或列出數量時，用表格。**
  表格放在它所屬的清單之後，不縮排。
  表格寫過的，清單裡不再寫一次。
  每個表格有表號，在一個檔案裡從 1 開始數。
  表號與表名寫在表格前面的一行粗體，例如 `**表 1：字的分類**`。
  檔頭的 Related 表格沒有表號，因為它的粗體行就是它的名稱。
- **照 [md-style.md](md-style.md) 寫。**

## Commits

- **task 的工作所做的 commit，主旨以小寫的 `task N: ` 開頭，後面接摘要。**
  sub task 用 `task N.M: ` 開頭。
  一個 commit 碰到幾個 task 時，寫主要的那個。
- **只 commit 你改的 hunk。**
  別的 session 會同時改同一些檔案。
  commit 之前，先看 `git status` 與 HEAD。
  別的 session 也在改你改過的檔案時，等它 commit。
  或是 stage 一個 blob：HEAD 的那份檔案只加上你的行，用 `git hash-object -w`，再用 `git update-index --cacheinfo`。
- **`dashboard/task-summary.md` 與有 sub task 的 task 的檔案，一律 stage 這樣的 blob。**
  不要 `git add` 整個檔案。
  別的 session 可能在你檢查之後、`git add` 之前，在檔案裡加了一列。
  這樣，你的 commit 就會帶進別的 session 加的那一列。
- **檢查 HEAD 與它後面的每個 step 放在同一個 shell 指令裡，step 之間用 `&&` 串起來。**
  這些 step 是 stage blob 的指令、`git add` 與 `git commit`。
  檢查單獨放在一行時，擋不住後面幾行的指令。
- **`git commit` 之前，確認 index 裡只有你的路徑。**
  別的 session 可能 stage 了它的檔案，你的 commit 就會帶進它們。

## Check

每次改完，都從 workspace 的根目錄執行這個指令：

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .
```

- `{skillGroups.common}` 是這個 workspace 的 skill group `common` 的根目錄。
  workspace 根目錄的 `AGENTS.md` 寫出代換好這個路徑的指令。
- `--vault` 一定要給：它給出 vault 的根目錄，wikilink 在那裡找檔。
  指令不找 vault，因為那樣可能搜尋太多目錄。
- 這個指令比對表 3 與每個 task 檔。
  它比對編號、順序、連結、標題與 Raised 日期。
  它也比對狀態圖示、Depends on 項、日期 section 與章的編號。
  它也確認表 1 與表 2 的每一列與表 3 一致。
  有不一致時，它以 exit code `1` 結束。
- 這個指令以 UTF-8 輸出，在 Windows 主控台也一樣。
