# Task Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-18`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-12-13`  `59671913bc43`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：bold、bug、build、feature、hook、icon、indent、knowledge、pull request、rendering、stale、subtable、test case、topic、tree line、URI、URL、work item。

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
  章名與 Status 項的狀態字是中文，`check_tasks.py` 照原樣讀它們。
  [check_tasks.md](../scripts/check_tasks.md) 的規則 1 與 17 給出它檢查的 term。
  它們也說明談譯法的檔或行怎麼略過這項檢查。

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
- **摘要表裡的連結不要寫別名，例如 `[[Task N|text]]`，因為 `|` 會分欄。**
  check_tasks.md 的規則 2 擋下不是五格的列。

## Numbers

- **每個新 task 與新 sub task 都用 [new_task.py](../scripts/new_task.py) 開。**
  所以沒有 clone、也沒有 session 會再用一個號碼。
  [new_task.md](../scripts/new_task.md) 寫出它怎麼取號，別的 clone 用過的號碼由 [check_tasks.md](../scripts/check_tasks.md) 的規則 23 擋下。
- **task 或 sub task 搬到別的 workspace 時，把它的號碼加進 `空號：` 那一行。**
  在這一行下面寫一句說明原因。
  這一行的格式見 check_tasks.md 的規則 1 與 24。

## Sub Tasks

- **一個 task 可以有 sub task，每個 sub task 一個 `Task N.M.md` 檔。**
  檔名與標題見 check_tasks.md 的規則 1 與 4。
- **只靠編號表示 sub task 屬於哪個 task。**
  不要為此另加一行。
  task 的 Depends on 項不列它的 sub task。
- **sub task 的格式和 task 一樣**：用 `new_task.py --parent N` 開。
- **sub task 的內容只寫在那個 sub task。**
  之後的紀錄也只寫在那裡。
  task 本身只留 sub task 清單，以及所有 sub task 共用的規則與決定。
  清單每項一行：連結、狀態圖示與標題，例如 `- [[Task 32.1]] ✅ DFD`。
- **sub task 的狀態改變時，改它自己的 Status 項與摘要表中的圖示。**
  也改它在 task 的 sub task 清單中的圖示。

## The Summary Table

- **摘要檔有三張表。**
  表 1 列圖示是 🔄 的 task，表 2 列圖示是 ⬜、🔄 或 ⏸ 的 task，表 3 列出所有 task。
  表 1 不列圖示是 ⏸ 的 task，因為現在沒有人在做它。
  各節、欄與粗體行，見 [check_tasks.md](../scripts/check_tasks.md) 的規則 2、8、9、12、14、18 與 20。
  它們也給出列的順序、圖示，以及每個 sub task 的線條。
- **狀態圖示是：⬜ 尚未開始、🔄 進行中、⏸ 等待中、✅ 完成、⊘ 取消。**
- **表 2 把 task 分組，每組一張子表。**
  sub task 放在它的 task 的子表裡。
- **在表 2 加一列時，重新檢視所有的子表。**
  可以新增、合併、拆開子表，或改它的名稱。
  然後子表從 2.1 重新編號，並把各列移到它的子表。
- **新增 task 時，在表 3 與它的狀態的每張表各加它的一列。**
  新增 sub task 時，也把原本最後一列的 `└─` 改成 `├─`。
- **改表 3 的一列時，也改表 1 與表 2 中的同一列。**
  task 的狀態改變時，改它的 Status 項與每張表中的圖示。
  每個連到它的 Depends on 格，它的圖示也要改。
  然後把它的那一列放進新狀態的每張表，並從其他的表拿掉。
- **表 2 保留完成或取消的 task 兩天：它的 `7. 日誌` 最後一個日期 section 的那一天，以及下一天。**
  在它的主題的子表中，它的列放在尚未完成的 task 的列後面。
  那張子表不在時，重新建它。
  尚未完成的 task 的 sub task，仍然放在那個 task 的正下方。
- **每次改摘要表的檔案時，拿掉過了兩天的完成或取消的 task 的列。**
  `check_tasks.py` 對這種列給一個警告。
- **task 停下來、不會完成時，用「取消」。**
  在 Status 項寫明原因，例如 `取消——改由 [[Task 7]] 處理`。
  保留這個 task 的檔案，以及它在表中的那一列。
  檢查 Depends on 項連到它的每個 task。
  那個 task 現在不能做時，改它的 Depends on 項。
- **要等別人或別的東西先有動作，這個 task 你才有能做的事時，用「等待中」。**
  例如 task 在等一個人的回答、等硬體，或等別的軟體的某個版本。
  這個 task 你還有能做的事時，它的狀態是進行中，不是等待中。
  在 Status 項寫 `等待中——等 <who>：<what>`，例如 `等待中——等 PM：新版韌體何時支援這個功能`。
  check_tasks.md 的規則 26 檢查這個格式。
  不必再等時，把狀態改成進行中。
- **task 的狀態要和它還沒完成的 sub task 一致。**
  這些 sub task 有一個是進行中時，task 是進行中。
  這些 sub task 全是等待中，而且這個 task 你沒有能做的事時，task 是等待中。
  這時它的 Status 項寫出這些 sub task 在等的每個人或每樣東西。
  script 不檢查這條規則。

## The Task File

### Template

- **每個 task 檔都用 `new_task.py` 開，它會填好 [Task-tmp.md](../templates/Task-tmp.md)。**
  再把留下的每個 `{NAME}` 換成它的值：[check_tasks.md](../scripts/check_tasks.md) 的規則 25 會找出每一個。
  template 的七個 `##` 章見 check_tasks.md 的規則 16。
  沒有內容的章，寫 `—`。

### Head

- **檔頭依序有五項：Status、Goal、Raised、Depends on 與 Related。**
  每一項寫成一行粗體，例如 `**Status**：`。
  在它下面放一個清單；Related 則放一個表格。
  每個清單與表格後面空一行。
- **Status 清單只有一項：狀態與進度，寫成一行。**
  例如 `- 進行中——「規劃」已收集資料，還沒問使用者`。
  task 完成時，工作的狀態給出簡短的結果；task 停止時，給出原因。
  其他內容寫在 `2. 結論`、`3. 規劃`、`4. 要做的` 與 `7. 日誌`。
  check_tasks.md 的規則 6 與 26 檢查 Status 這一項。
- **Goal 清單寫出 task 完成時必須有的結果。**
  每個結果寫一項。
  一個結果有幾個部分時，在它那一項底下，把每個部分寫成一個子項。
  template 的 `{GOAL_PART}` 那一行表示一個子項。
  子項底下不要再放子項。
  結果沒有部分時，刪掉它那一項底下的 `{GOAL_PART}` 那一行。
- **Raised 清單只有一項：task 的日期與提出的原因。**
  例如 `- 2026-11-18，…`。
  check_tasks.md 的規則 6 與 7 檢查日期。
- **Depends on 清單只寫這個 task 之前必須先完成的 task。**
  它們完成之前，這個 task 不能做，或做了之後還得重做。
  每個 task 寫一項，只寫它的連結，或寫一項 `- —`，如 check_tasks.md 的規則 11 所說。
  這個清單只寫同一個 workspace 的 task。
- **在 Related 表格裡，寫出只是和這個 task 有關係的 task。**
  表格有 `Task` 與 `Reason` 兩欄，每個 task 一列。
  `Task` 寫成 `[[Task N]] - <title>`，標題用摘要表的表 3 給的標題。
  `Reason` 寫它的關係。
  別的 workspace 裡必須先完成的 task，也寫在這裡，寫成 `Task N @ <workspace> - <title>`。
  沒有 task 和這個 task 有關係時，寫一項 `- —`，不放表格。

### `1. 背景`

- **在 `1. 背景` 裡，寫出這個 task 為什麼開始，以及動手之前的現況。**
  寫出這個 task 相關的檔案與數字。
  這樣，沒有開始這個 task 的 session 也能接著做。
  不要在這裡寫結果或做法：它們寫在 `2. 結論`、`3. 規劃` 與 `7. 日誌`。
- **`1. 背景` 的最後一節是 `### 白話說明`，寫給不懂這個領域的讀者。**
  用白話說這個 task 在做什麼、做到哪裡、接下來做什麼。
  每個 term 第一次出現時解釋它，例如 `BMC（主機板上管開關機、監控的小電腦）`。
  最後一行以 `一句話：` 開頭，用一句話總結。
  開 task 時寫這一節，`2. 結論` 每次改變時也改它。
  check_tasks.md 的規則 30 找出狀態是尚未開始、進行中或等待中，卻沒有這一節的 task。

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
- **要收集的資料與要問使用者的問題，每一項的開頭都寫圖示。**
  用 `4. 要做的` 的 step 所用的圖示。
  收集到它的資料，或使用者回答了它，這一項就是 ✅。
  不收集或不問了，這一項就是 ⊘，後面寫出原因。

### `4. 要做的`

- **在 `4. 要做的` 裡，每一項寫成 `- ⬜ Step N - <work>`，step 依序排列。**
  開始一個 step 但還沒完成時，把 ⬜ 改成 🔄。
  一個 step 在等時，把圖示改成 ⏸，並在 step 後面寫出它在等什麼。
  一個 step 完成時，把圖示改成 ✅。
  使用者取消一個 step 時，把圖示改成 ⊘，並在 step 後面寫出原因。
  用這些圖示，不要用 `[ ]` 或 `[x]`，如 check_tasks.md 的規則 22 所說。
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
  在 `不算知識` 裡，寫只屬於這次工作的事實，例如某一個檔案的路徑。
  該由另一個 task 修的工具問題，也寫在那裡。
- **在 `適合寫成新 topic` 裡，每個新 topic 寫一個 `#### <Title>` section。**
  標題就是 topic 的標題。
  不要把標題寫在一個項目裡，像以前的 `- 題名：<Title>` 那樣。
- **在 `適合併進現有 topic` 裡，每個現有的 topic 寫一個 `#### <Title>` section。**
  它的第一項是 `- 併進 [[<Title>]]`，後面接要補進那個 topic 的內容。
- **在 `不算知識` 裡，每件事寫一個 section `#### <Title>`。**
  同一件事的項目照原樣放在同一個 section 裡：它們不必分成 topic 的那些組。
- **在三個 `###` section 裡，每個項目都放在一個 `####` section 裡。**
  `適合寫成新 topic` 或 `適合併進現有 topic` 在第一個 `####` section 之前的項目，是 2026-12-10 以前的格式；`不算知識` 的，是 2026-12-17 以前的格式。
  check_tasks.md 的規則 31 在每個不是完成或取消的 task 檢查這一點。
- **在一個 topic 的 section 裡，依主題把項目分組。**
  每一組是一個項目，寫一個短的名稱加冒號，例如 `- 定義：`，再接它的 sub item。
  一句話有用 `；` 連起來的幾個部分時，每個部分寫成一個 sub item。
  最後一組是 `- 來源：`，一個來源一個 sub item。
- **操作的程序寫成編號的 steps，不要寫成表格。**
  steps 之前寫一行粗體，例如 `**在 FW502 燒 HPM FRU 的 steps**`。
  每個 step 寫成 `N. <動作>：<在哪裡>。`。
  一個 step 的指令放在它下面的 code block 裡，縮排和它的 sub item 一樣。
  在 code block 下面，結果寫成 sub item `結果：`，警告寫成 sub item `注意：`。
- **知道一個 code block 是哪個 shell 時，標它的語言，例如 `sh` 或 `powershell`。**
  沒有語言的命令列，例如一個裝置的 CLI，不標語言。
- **code block 的行尾不要有空格。**
  hook 的規則 14 會擋下有行尾空格的 commit，在 code block 裡也一樣。
  非要有空格時，在 block 下面寫出哪幾行有。
- **通常，事實用表格寫，解釋用文字寫。**
- **新 topic 的標題不要用 `#`、`^`、`[`、`]` 或 `|`。**
  標題就是 topic 檔的檔名。
  在 Obsidian 裡，連結找不到檔名含有其中任何一個字元的檔案。
- **把 `6. 知識` 的一個 topic 寫進 `write-topic` 之後，讓它的 section 的第一項標出來。**
  新 topic 的第一項是 `- ✅ 已寫進 [[<Title>]]`。
  現有的 topic，把 `- 併進 [[<Title>]]` 改成 `- ✅ 已併進 [[<Title>]]`。
  還沒檢視過這個 task 的這類內容時，這一章只寫 `—`。
- **為了找知識檢視過整個 task 之後，以它的檔案路徑執行 `knowledge_stamp.py stamp`。**
  沒有找到知識時也要做。
  script 寫這一章的第一行，例如 ``- 更新：2026-12-22 00:20，內容 `d1f4ea9e7cd6` ``。
  不要手工寫或改這一行。
  一章沒有這一行，表示沒有人檢視過整個 task。
- **在那個時間之後，第 1 到 5 章的文字改了，知識就是 stale。**
  這一行有這幾章的 fingerprint，`gen_task_knowledge.py` 拿它和這幾章現在的文字比。
  只改狀態圖示、空格或日誌，不會讓知識變成 stale。
  stale 的 task 要再檢視一次。
- **在那第一項裡，用 wikilink 或 Obsidian URI 連到 topic。**
  topic 在 task 檔所在的 vault 時，用 wikilink，例如 `[[<Title>]]`。
  topic 在別的 vault 時，用連到 Obsidian URI 的 Markdown 連結，例如 `[<Title>](obsidian://open?vault=<vault>&file=<path>)`。
  `<vault>` 是 vault 目錄的名稱，`<path>` 是 topic 檔從那個目錄算起的路徑。
  URI 裡的每個空格都寫成 `%20`，check_tasks.md 的規則 10 與 29 檢查這些連結。
- **一個檔案的 vault，是從它往上最近一個含有 `.obsidian` 目錄的目錄。**
  `write-topic` 的 topic，vault 就是 `config.yaml` 的 `llmWikiDir` 指定的目錄。
  在 Obsidian 與 `check_tasks.py` 中，wikilink 都只在 task 檔所在的 vault 裡找檔案。

### `7. 日誌`

- **在 `7. 日誌` 裡，照時間順序寫下做過的工作、改動與找到的事實。**
  每天寫一個 `### yyyy-mm-dd` section。
  檔案裡第一個日期 section 一定是 Raised 項的日期。
  之後的每一天都放在它後面。
  在一天的 section 裡，每個 topic 寫一個 `#### <topic>` section，照工作的順序排列。
  同一天再改這個 task，就補在那一天的 section。
- **一天結束之後，重寫那一天的 section，只留 `#### 當天摘要` 與 `#### 當天成果` 兩個 topic。**
  當天的 section 不要這樣做。
  task 的狀態改成完成或取消時，最後一個日期 section 也這樣做。
  這兩個 topic 的格式見 check_tasks.md 的規則 21。
- **在 `#### 當天成果` 裡，寫那一天結束時的成果，不寫成果之前的過程。**
  `- 狀態：<status>` 這一項的狀態，照抄那一天最後一個改到 task 檔的 commit。
  那一天沒有 commit 改到這個檔時，寫那一天的 section 所顯示的狀態。
  然後寫成果：改動、決定、commit，以及留下的問題。
  那一天的表格放在這裡，編號不變。
- **在 `#### 當天成果` 裡，commit 只在本地 repository 時，寫一次就好。**
- **在 `7. 日誌` 裡，只寫為了這個 task 的 Goal 所做的工作。**
  其他工作寫在那件工作的 task，或寫在新的 task。
- **日期只寫在 `7. 日誌` 的日期 section 標題，如 check_tasks.md 的規則 27 所說。**

### Tables and Style

- **內容在比較幾個項目、把項目分類，或列出數量時，用表格。**
  表格放在它所屬的清單之後。
  表格寫過的，清單裡不再寫一次。
  表號與表名的粗體行，見 check_tasks.md 的規則 28。
- **照 [md-style.md](md-style.md) 寫。**

## Commits

- **用 [commit_own.py](../scripts/commit_own.py) commit。**
  它只 commit 你的改動，別的 session 同時改同一些檔案時也一樣。
  [commit_own.md](../scripts/commit_own.md) 寫出它的規則。
- **`pre-commit` 與 `commit-msg` 這兩個 git hook 檢查每個 commit，例如主旨開頭的 `task N: `。**
  它們執行 `hooks.py`。
  hook 擋下 commit 時，它的訊息寫出怎麼改。

## Check

commit 改到 task 檔或摘要時，`pre-commit` hook 會執行 `check_tasks.py`，如 hook 的規則 10 所說。
[check_tasks.md](../scripts/check_tasks.md) 寫出 `check_tasks.py` 的規則，每個問題的訊息都說明怎麼改。
要在 commit 之前檢查，就從 workspace 的根目錄執行這個指令。
`AGENTS.md` 寫出代換好 workspace 路徑的指令。

```bash
python {skillGroups.common}/scripts/check_tasks.py --summary dashboard/task-summary.md --tasks-dir tasks --vault .
```
