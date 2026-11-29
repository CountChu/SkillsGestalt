# New Spike Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-27`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-27`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：fetch、lock file、rule doc、rule script、spike。

這些規則說明 `new_spike.py` 怎麼把一個新 spike 的一節，加進它那一天的檔。
`new_spike.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_new_spike.py`：它照本檔的例子檢查 script。
`spike-rules.md` 叫你用 `new_spike.py` 開始每個 spike。

agency 的每個 clone 都會做 spike，別的 session 也會在同一天、同一個 working tree 做 spike。
所以新 spike 的編號，必須是那一天沒有 clone、也沒有 session 用過的編號。
script 把標題 `## {yymmdd}.{N} - <title>` 加進 `spikes/{yymmdd}.md`。
試過之後，你在標題下面寫這個 spike。
script 不寫 spike 的內容。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 停下時，寫出規則的編號，以及接下來怎麼做。
每個結果都是 FAIL：script 不加任何一節。

## 1. The Title Is on One Line

- **規則**：`--title` 給的標題不是空的，也沒有換行。
- **原因**：標題放進那一節的標題行，而標題只有一行。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：`--title "diff_md 的增量模式"`。
- **錯**：`--title "  "`。
- **訊息**：`[FAIL] rule 1: the title "  " is empty or has a line break: write a title on one line`。

## 2. The Script Fetches origin First

- **規則**：script 找編號之前，先 fetch `origin`。
- **原因**：別的 clone 可能在 `origin/main` 的一個快照裡發佈了同一天的 spike。
  沒有 fetch，本地的 `origin/main` 就沒有那個編號，新 spike 可能又拿到它。
- **例外**：`--no-fetch` 不做 fetch。
  只在 fetch 無法執行時用它。
  而且你必須知道那一天沒有別的 clone 加過 spike。
- **結果**：fetch 沒有完成時 FAIL。
- **對**：fetch 完成，script 繼續。
- **錯**：電腦沒有網路，你也沒給 `--no-fetch`。
- **訊息**：`[FAIL] rule 2: git fetch origin did not complete - <the message of git>: try again, or give --no-fetch if you know that no other clone added a spike today`。

## 3. The Number Comes after the Largest Number of the Day

- **規則**：新 spike 的編號是 `{yymmdd}.{N}`，`{N}` 是那一天最大的 `{N}` 加 1。
  script 從 `spikes/{yymmdd}.md` 的標題，以及 `origin/main` 上那個檔的標題，找出這些編號。
  那一天還沒有 spike 時，`{N}` 是 1，script 以標題 `# {yymmdd}` 建立這個檔。
- **原因**：`spike-rules.md` 叫你不要再用同一個編號。
  `origin/main` 上的編號在本地的檔沒有那一節，但有一個 spike 用了它。
- **例外**：`--dry-run` 什麼都不寫，只給出編號與路徑。
- **結果**：script 只因規則 1、2 與 4 停下。
- **對**：本地的檔有 261129.1 與 261129.2，`origin/main` 上的檔還有 261129.3，新 spike 是 261129.4。
- **錯**：script 沒有讀 `origin/main`，新 spike 又拿到 261129.3。
- **訊息**：`spike 261129.4: spikes/261129.md`。

## 4. One Session at a Time Adds a Section

- **規則**：script 讀那一天的檔之前，先建立 lock file `spikes/.{yymmdd}.lock`。
  它找出編號、加上那一節，再刪掉 lock file。
  它再讀一次檔，檔裡新的那一節的標題必須剛好出現一次。
- **原因**：兩個 session 可能同時開始一個 spike。
  沒有 lock file，兩個 session 可能找到同一個編號，或一個 session 蓋掉另一個 session 的那一節。
- **例外**：別的 session 拿著 lock file 時，script 會再試 10 秒。
  環境變數 `NEW_SPIKE_LOCK_WAIT` 給出別的時間，給 test 用。
- **結果**：lock file 在那段時間一直都在，或檔裡那一節的標題不是剛好一次時，FAIL。
- **對**：五個 session 同時開始一個 spike，拿到 1 到 5 的編號。
- **錯**：一個 session 中途停下，沒有刪掉它的 lock file。
  沒有 session 在跑時，刪掉那個 lock file。
- **訊息**：`[FAIL] rule 4: spikes/.261129.lock is there for more than 10 s: a different session adds a spike - run the script again, or remove the lock file when no session runs`。
