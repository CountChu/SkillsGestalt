# Task 137 - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主

**Status**：
- 完成——兩個 skill 的報告以中文為主並寫成條列，兩次 `/check-skill` 的 run 都已套用；item 改名為 entry，嚴重度叫 severity、拿掉 `type`，Recommended 改為 Best option，使用者的 note 改為 comment，check-rsdc 的 builder 擋下錯誤的 line reference，standard 改為 RSDC Standard。

**Goal**：
- check-skill 與 check-rsdc 的報告在有 twin 時以中文為主：引用 twin 的行、引述中文句子，Fix 先給中文新句子再給英文檔的新句子。
  - 兩個 review page 的檔案區塊 twin 在左、英文檔在右，Problem、Fix 與 option 寫成清單。
- 兩個 skill 的 twin、README 與 scripts 跟著改，跑 README 列的檢查與 `/check-skill`，套用使用者選的 item。
- 與使用者決定的改名一起做：item 改為 entry，嚴重度叫 severity，Recommended 改為 Best option，使用者的 note 改為 comment，check-rsdc 的 standard 改為 RSDC Standard。
  - check-rsdc 的 builder 擋下錯誤的 line reference。

**Raised**：
- 2026-11-17，使用者看 check-skill run 261117.7 的 review page 時說：「review page 有tw的話，說明以中文為主」。

**Depends on**：
- [[Task 132.2]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.2]] - check-rsdc 檢查讀寫表、System Context 與第 3 章的 view | 正在改 check-rsdc 的 SKILL.md，這個 task 等它完成。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 也會改 check-skill；動手前看它有沒有正在改同一個檔。；run 261117.11 的 5.1 (a)：check_rsdc.py 加 `--work-dir`，把 C4 model 的 export 寫進 Working Dir，不再用 `tempfile`；check-rsdc、gen-rsdc-app、gen-rsdc-skill 的 Step 2 傳入自己的 Working Dir，CHANGES.md 加一則。；「severity 與 type」一節表中還沒決定的撞名：fix、verdict、check／checks、choice、option／options。；check_ste.py 只比對字、不分詞性，所以 STE 只核可為形容詞的 standard 當名詞用時也 PASS；影響每個 STE 檔。 |

## 1. 背景

- [check-skill](../skill-groups/common/skills/check-skill/SKILL.md) 與 [check-rsdc](../skill-groups/common/skills/check-rsdc/SKILL.md) 的 Step 4 寫報告與 items file，review builder 再把 items file 做成 review page：每個 item 一張卡片，下方並排顯示被引用的檔與它的 twin。
- check-skill 的 review builder 把每個 line reference 和 twin 的對應行配成一對：引用 `SKILL.md:203` 顯示成「SKILL.md:203 (SKILL-tw.md:207)」，引用 twin 則顯示成「SKILL-tw.md:207 (SKILL.md:203)」。
- check-skill run 261117.6 與 261117.7 的 items 原本以英文檔為主：引用英文檔的行，引述英文句子，Fix 只給英文新句子。
- 兩個 skill 的 Step 4 都沒說報告用什麼語言，也沒說有 twin 時引用哪一份。

其他關係：

- 留給之後的 task：

## 2. 結論

使用者在兩輪 8 個問題中決定：
- 有 twin 時，說明以中文為主：
  - 引用時 twin 的行在前，例如 `{{SKILL-tw.md:207}}`；review page 會把英文檔的行放進括號。
  - 問題引述 twin 的中文句子。
  - Fix 先給 twin 要改成的中文句子；英文檔要改成的英文句子放在後面，標明「英文檔」。
- 使用者後來又決定：review page 下方並排的檔，有 twin 時一律 twin 在左、英文檔在右；check-skill 的下拉選單也寫成「SKILL-tw.md ＋ SKILL.md」。
  兩個 make_review.py 現在就改；兩支 script 的說明與 SKILL.md 的 glossary 本來只說「並排」，不寫左右。
- 使用者看 check-skill run 261117.8 的 review page 時又決定：Problem、Fix 與每個 option 的變更寫成條列。
  - items file 的字串裡，`- ` 開頭的行是一項，前面多兩格空白是上一項的子項，縮排而沒有 `- ` 的行接在上一項後面；沒有這種行的字串照舊是一段。
  - option 的代價與 Recommended 的理由仍是一段；chat 的報告也照做。
  - 兩個 make_review.py 現在就改，說明各加一句這個寫法；條列的規則和以中文為主一起寫進 Step 4。
- 沒有 twin 的檔，例如 scripts 下的 .py，說明仍用中文，引英文的行與原文。
- check-rsdc 的報告也照做：RSDC 有 twin 時以中文為主。
- chat 裡的報告與 review page 用同樣的寫法。
- 這條寫法寫進兩個 skill 的 Step 4；等 [[Task 132.2]] 完成再做，以免和它對 check-rsdc 的修改混在一起。
- check-skill run 261117.7 的 items 已照這個寫法重寫，review page 也重建了。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 使用者看了 261117.7 的 review page 後提出；動手前問了兩輪 8 個問題，範圍選「這次改好，並寫進兩個 skill」，其餘都照建議。
- check-rsdc 的 items file 以 `{{en:N}}` 與 `{{tw:N}}` 引用行；它的 review builder 是否也把兩邊配成一對，動手前要先確認。

#### twin 放左邊

- 使用者看了改寫後的 261117.7 review page，又要 twin 放左邊；動手前問了兩輪 7 個問題，都照建議。
- [check-skill 的 make_review.py](../skill-groups/common/skills/check-skill/scripts/make_review.py) 在檔有 twin 時先放 twin 的欄，選單寫成「SKILL-tw.md ＋ SKILL.md」；[check-rsdc 的 make_review.py](../skill-groups/common/skills/check-rsdc/scripts/make_review.py) 也先放 twin 的欄。
  兩支 script 的頁面程式碼都以 id 找欄與行，不看欄的順序，所以只改組欄的那幾行。
- 重建的 261117.7 頁面：左欄是 SKILL-tw.md、右欄是 SKILL.md，點 SKILL-tw.md:207 仍會標出 SKILL.md 的第 203 行；check-rsdc run 261115.5 的 items 在 scratchpad 的複本重建後，第一欄是 InvFinSight-RSDC-tw.md。
- 兩份 README 都沒有記錄 make_review.py，`depends_on.py check` 仍是 UNCHANGED。
- 使用者決定 `/check-skill check-skill` 留到把寫法寫進 Step 4 時一起跑；check-rsdc 的部分由套用 261117.7 之後重跑的 `/check-skill check-rsdc` 涵蓋。

#### 條列

- 使用者看 check-skill run 261117.8 的 review page 時說：「review page: problem 用條列式，fix 也用條列式」；動手前問了兩輪 8 個問題，都照建議選。
- 兩支 make_review.py 原本只把換行畫成 `<br>`，`- ` 會照字顯示；這次各加一個 `blocks`，把 Problem、Fix 與 option 的變更中 `- ` 開頭的行畫成清單，標題、代價與理由仍用原本的 `inline`。
- 用 HEAD 的舊 builder 與新 builder 各建一次同一份複本（check-skill run 261117.7、check-rsdc run 261115.5），兩邊的頁面只差 CSS 加的那一行，舊的 items 照舊顯示。
- run 261117.8 的 9 項改寫成條列：改寫前後的 94 個 line reference 與 73 段引文都相同；狀態檔還不存在，沒有 choice 失效。
  重建的頁面在瀏覽器上，每張卡片的 Problem 與 Fix 都是清單，子項縮排正確，4.4、4.5、5.1、6.3 的 option 也是；頁面上剩下的 `- ` 只在 Original 引的原文裡。
- 在 check-rsdc run 261115.5 的複本放一個有子項與接續行的 item，它的 builder 也畫出清單，line reference 仍可點。

#### 寫進 Step 4

- [[Task 132.2]] 完成後開始；動手前問了兩輪 7 個問題，都照建議：說明一律用中文（沒有 twin 的檔引英文原文）；check-skill 的範例改成中文為主、條列；兩份 README 的 make_review.py 那一條補上條列；不加 CHANGES.md（只改報告的寫法，Forge 不必做什麼）；改完跑 `/check-skill check-skill, check-rsdc`，那次 run 決定完就算完成；先 commit 規則，套用 run 的結果再 commit 一次。
- check-skill：Step 4 加上兩條規則（以中文為主、條列），範例改成引 SKILL-tw.md 的行、Problem 與 Fix 條列、英文檔放在後面，items file 那一句補上清單的寫法；README 的 make_review.py 那一條補上一行。
  twin 由 chinese run 261117.24（SKILL-tw.md）與 261117.25（README-tw.md，在 HEAD 的暫時 worktree 裡翻譯，保留 [[Task 135]] 的第 7–8 行）跟著改；parity 0 failure，md-style 不變。
- 同時有另一個 session 在做 [[Task 132.8]]：它改了 check_rsdc.py，也重記了 check-rsdc README 的第 12 行，接著可能改 check-rsdc 的 SKILL.md。
  使用者決定 137 先只做 check-skill：已加進 check-rsdc 的行先拿掉，等 132.8 commit 後再加回，原文如下。
  - SKILL.md 在「At the end of the report」那一條之前加：
    - `- **Write the report in 繁體中文.**`
    - `  When the RSDC has a **twin**, give each line as a line of the **twin**.`
    - `  Quote the text of the **twin**.`
    - `  The **review page** shows the line of the RSDC adjacent to it.`
    - `  Give a change of words as the new text of the **twin** first.`
    - `  Then give the new text of the RSDC, after the label 英文檔.`
    - `- **Write the Problem, the Fix and the change of each option in short items, one on each line.**`
    - `  Start each line with `- `.`
    - `  Put two more spaces before the `-` of an item that is below a different item.`
    - `  The report in the chat uses the same items.`
  - SKILL.md 在「`**bold**` and `` `code` `` stay.」之後加：`    In `problem`, `fix` and the `change` of an option, a line that starts with `- ` is one item.`
  - README.md 的 make_review.py 那一條最後加：` │     and a text of items.json is a list where its lines start with "- ", two more spaces for an item below another`
  - 這幾句已試過 STE，PASS，WARN 和改之前一樣。
- `depends_on.py check` 對 check-skill 的 README：chinese/SKILL.md 是 CHANGED，[[Task 70]] 改了它，不是這次造成的。
- check-rsdc 還在被 132.8 的 session 修改，所以這次只跑 `/check-skill check-skill`（run 261117.10，三個 subagent）：3 個 issue、6 個 recommendation，check 2、3、5 乾淨；報告與 review page 照新規則寫。
  其中一個 checker defect 是這次造成的：MUST FOLLOW 的連結規則（SKILL-tw.md:135）只說 `SKILL.md` 或 `README.md`，和新的 Step 4「先引 twin 的行」不一致。
- 使用者看了 4.3、4.4 的解釋後全照建議選（fix 1.1、4.1–4.4、6.1–6.3、6.4(a)），動手前問了兩輪 6 個問題，都照建議：
  - 1.1 用 `depends_on.py record --target` 重記 README 第 10 行的 chinese/SKILL.md，不動 [[Task 135]] 的第 7–8 行。
  - 6.1–6.4 合併套用：圖加上 `SERVER --> S4`（第 54 條，黑色），linkStyle 加上 16、23、25、48，legend 加兩句、改兩句。
  - MUST FOLLOW 的連結規則一起修：`<absolute-path>` 也可以是 twin（Step 4 先引 twin），範例改成 `SKILL-tw.md:48`。
  - twin 由 chinese run 261117.28 與 261117.29（README 在 HEAD 的暫時 worktree 裡驗）檢查，parity 0 failure，md-style 不變。
  - 照先前的決定不重跑；commit 後把 check-rsdc 的 14 行加回去（[[Task 132.8]] 已 commit）。
- [[Task 132.8]] commit 後，check-rsdc 的 14 行照原文加回：STE PASS，WARN 和改之前一樣；twin 由 chinese run 261117.30 與 261117.31（README 在 HEAD 的暫時 worktree 裡驗）檢查，parity 0 failure，md-style 不變。
  check-rsdc 的 README 記錄的 chinese/SKILL.md 也因 [[Task 70]] 而 CHANGED，留給 `/check-skill check-rsdc` 報出。
- `/check-skill check-rsdc`（run 261117.11，三個 subagent）：2 個 issue、5 個 recommendation，check 2 乾淨。
  - 4.1 是這次造成的：check-rsdc 新加的英文句子用 item 指清單的一行，而 glossary 的 item 是帶編號的條目；twin 用「項目」，沒有這個問題。
  - 5.1 來自 [[Task 132.8]] 新加的 C4 比對：check_rsdc.py 用 `tempfile` 存 export，違反 criterion 5.7。

#### item 的名稱

- run 261117.11 的 4.1 讓使用者問：`<check>.<n>` 還能叫什麼。
  下表是候選詞：中欄是這個詞在兩個 skill 裡已有的用法（skill 指 check-skill/SKILL.md，rsdc 指 check-rsdc/SKILL.md），右欄是拿它稱呼 item 時會寫出的句子。

**表 1：稱呼 item 的候選詞**

| 詞 | 已有的用法 | 拿來稱呼 item |
| --- | --- | --- |
| item（現名） | rsdc:57「one entry of the report with a number, `<check>.<n>`」 | rsdc:398 已把清單的一行也叫 item：「in short items, one on each line」；rsdc:400「an item that is below a different item」 |
| point | skill:394「one point to a line that starts with `- `」，point 是清單的一行 | 「Point 3.2 has three points」 |
| correction | rsdc:334「more than one good correction becomes a decision item」 | 「Correction 1.1 has two corrections」 |
| problem | skill:48「its Problem, then its Fix」，Problem 是卡片的標籤 | 「Problem 2.1: its Problem, then its Fix」 |
| change | rsdc:57「the change that corrects it」；rsdc:422 的 `{"letter", "change", "cost"}` | 「Change 4.1 has the change that corrects it」 |
| finding | skill:39「one defect pinned to a file and a line」 | 「finding 1.1 carries one finding」 |
| issue | skill:41「a finding that breaks a contract」，是嚴重度 | 「issue 3.1 is a recommendation」 |
| recommendation | skill:42「a finding that works as written but drifts」 | 「recommendation 5.1 is an issue」 |
| option | skill:50「one lettered way to settle a decision item」 | 「option 1.3 has options (a) and (b)」 |
| card | skill:58「one card per **item**」，card 是頁面上的外觀 | chat 的報告沒有卡片 |
| entry（選用） | 兩個 skill 沒當 term 用；別處有 AGENTS.md 的「add an entry to CHANGES.md」與 check-skill README:287 的「header quote entry」 | 「entry 1.1」讀得通；撞到的是別的脈絡 |

- checked entry 不採用：兩個 skill 的「checked X」是「這次 run 檢查的 X」（skill:29 的 **checked skill**、rsdc:31 的 **checked RSDC**），checked entry 會讀成被檢查的輸入，而 item 是檢查的輸出；task 檔的 `- [x]` 也叫 checked。
- 使用者在兩輪 8 個問題中決定：
  - item 改名為 entry，Task 137 要改完才完成。
  - 文字與程式都改：兩個 SKILL.md、twin、README、兩支 make_review.py 與 review_server.js；items file 的 `items` key 改為 `entries`，builder 仍讀得了舊的 `items`。
  - 合成的 term 跟著改：decision item 改為 decision entry，items file 改為 entries file。
  - 在 CHANGES.md 加 entry，讓 Forge 的 follow-gestalt 跟著改。
  - entry 是 term，twin 保留英文；清單的一行寫「行」。

#### severity 與 type

- 每個 item 有兩種互不相干的分類：嚴重度（issue 或 recommendation）與形式（direct fix 或 decision item）。
  check-rsdc 把兩種都叫 type，check-skill 把嚴重度叫 severity。
  - rsdc:327「its type, **issue** or **recommendation**」，twin 第 331 行「它的類型」；rsdc:382 每個 item 的標題「接著是它的類型」：type 是嚴重度。
  - rsdc:419「`type` (`fix` or `decision`)」，make_review.py 第 194 行檢查「type must be fix or decision」，第 518–519 行照它分組：type 是形式。
  - check-rsdc 的 items file 沒有放嚴重度的 key，run 261117.1 只好寫在標題的括號裡，例如「header quote 少了 [[data-types]]…（issue）」。
  - check-skill：第 323 行「its severity」，第 441 行的 items file 有 `type` 與 `severity`，make_review.py 第 249 行檢查 severity。
- 使用者在兩輪 6 個問題中決定，兩種分類都不叫 type：
  - 嚴重度叫 severity，兩個 skill 一致；check-rsdc 的 Technical words 加上 severity。
  - 形式不取名：prose 只說「它是 direct fix 或 decision item」；items file 拿掉 `type`，有 `options` 的是 decision item，沒有的是 direct fix。
  - builder 的檢查改成：direct fix 要有 `fix`，沒有 `options`；decision item 要有 `original`、`options`、`recommended` 與 `why`；舊的 items file 留著 `type` 也能重建，builder 忽略它，舊的 check-rsdc items 沒有 `severity` 也不要求。
  - check-rsdc 的 review page 照 check-skill 的樣式顯示 severity，標題不再帶括號。
  - 和 entry 改名一起做，CHANGES.md 只加一則；改完 Task 137 才完成。
- 其他撞名先記下，還沒決定要不要改（skill 指 check-skill/SKILL.md，rsdc 指 check-rsdc/SKILL.md）：

**表 2：其他撞名**

| 詞 | term 的用法 | 另一種用法 |
| --- | --- | --- |
| recommendation／recommended（已決定，見「Recommended 改為 Best option」） | skill:42 嚴重度「a finding that works as written but drifts」 | skill:380「Then **Recommended**: the **option** you would pick」；skill:443 的 `recommended` key 是選項字母；skill:235「Six options, all marked recommended」 |
| note／Notes（已決定，見「使用者的 note 改為 comment」） | skill:61 使用者寫在卡片上的「a card can also carry a note」 | skill:353 報告每個 check 的「**verdict → notes → items**」，也是 items file 的 `notes` key |
| fix | skill:48「**direct fix** — … its Problem, then its Fix」 | skill:436 的指令「`fix 1.2(a)`」也用在 decision item；skill:110「no auto-fix」 |
| verdict | rsdc:56 一個 check 對一個 RSDC 的結果「✅ no finding, ⚠️ … ➖ not applicable」 | rsdc:283 checker 的「`verdict: PASS` or `verdict: FAIL`」；rsdc:365 整份 RSDC 的「total **verdict**」 |
| check／checks | rsdc:48「**check** — one of the seven tests of this skill」 | rsdc:46「the checks of an RSDC that a program can do」，是 checker 的條件；skill:63「the script that checks the **items file**」 |
| choice | skill:60 卡片上的值：`apply`、option 的字母、`skip` 或 `?` | skill:49「an item whose settlement is the user's choice」；skill:232「multiple-choice question」 |
| option／options | skill:50「one lettered way to settle a decision item」 | skill:235 check 選單的「Six options」 |
| line reference（已決定，見「line reference 不改名，修 check-rsdc 的 builder」） | skill:56「`{{<file>:N}}` … such as `{{SKILL.md:44}}`」 | rsdc:68「`{{en:N}}` … and `{{tw:N}}`」：兩個 skill 同名，定義不同 |
| standard（已決定，見「check-rsdc 的 standard 改為 RSDC Standard」） | rsdc:34「**standard** — `RSDC-Standard.md`」 | skill:22「the standard header」：只在對照兩個 skill 時會混淆 |

#### Recommended 改為 Best option

- 嚴重度的 recommendation 與選項的 **Recommended** 撞名：一張卡片上兩個字會一起出現，讀起來像同一件事。
  - check-skill run 261117.11 的 3.2：`"severity": "recommendation"`、`"recommended": "a"`，卡片上是嚴重度 recommendation，選項下是「**Recommended** (a)」。
  - 5.1 是 `"severity": "issue"`，也有 `"recommended": "a"`：Recommended 與嚴重度無關。
- 使用者選了改選項的標籤，不改嚴重度的 term，並在兩輪 6 個問題中決定：
  - 標籤 **Recommended** 改為 **Best option**，twin 與卡片也保留英文，和 Problem、Fix、Options 一樣。
  - items file 的 key `recommended` 改為 `best`；builder 只讀 `best`，舊的 items file 要重建就先改 key。
  - Step 1 check 選單的「Six options, all marked recommended」不改：那是 AskUserQuestion 的 (Recommended)，不在卡片上。
  - 和 entry 改名一起做，CHANGES.md 只加一則；改完 Task 137 才完成。

#### 使用者的 note 改為 comment

- note 有兩種寫的人不同的意思：
  - 使用者寫在卡片上的留言：skill:61「a card can also carry a note」，rsdc:77「A card also has a note, which the user can write」；存在 status file 的 `note`，Step 6 要讀（skill:510「Read each chosen item's note」）。
  - skill 寫的每個 check 的通過說明：skill:356「**Notes** — one or two unnumbered sentences on what was checked and found clean」，rsdc:369；存在 items file 每個 check 的 `notes`。
  - 另有 skill:247 Step 1 的 **Notes** 與 skill:328 Step 3「for the report's notes」，也是 skill 寫的說明。
  - run 261117.11 裡 check 1 的 `notes` 與 item 1.1 的 `note` 會同時存在，key 只差一個 s。
- 使用者選了改使用者的留言，報告的 Notes 不改，並在兩輪 6 個問題中決定：
  - 使用者的留言叫 **comment**，兩個 skill 的 glossary 都加上這個 term，prose 用加粗的 **comment**。
  - status file 的 key `note` 改為 `comment`，兩支 make_review.py 與 review_server.js 跟著改。
  - 卡片輸入框的 placeholder 從「備註（選填）」改為「Comment (optional)」。
  - check-rsdc 的 Technical words 用 comment 取代 note；改的時候跑 check_ste.py，若報告的 **Notes** 被標出，再問使用者要留 note 還是把 Notes 改名。
  - 和 entry 改名一起做，CHANGES.md 只加一則；改完 Task 137 才完成。

#### line reference 不改名，修 check-rsdc 的 builder

- 兩個 skill 都有 term **line reference**，格式不同：check-skill 是 `{{<file>:N}}`（skill:56，例如 `{{SKILL.md:44}}`），因為 skill 目錄有很多檔；check-rsdc 是 `{{en:N}}` 與 `{{tw:N}}`（rsdc:68），因為只有 RSDC 與它的 twin。
  各自一致，只在對照兩個 skill 時會混淆。
- 對照時發現 check-rsdc 的 builder 有缺陷：
  - check-skill 的 make_review.py 第 277–278 行把每個 `{{…}}` 都比對一次，不符合就 FAIL：「is not a line reference such as {{SKILL.md:44}}」。
  - check-rsdc 的 make_review.py 第 219–226 行只檢查符合 `{{en|tw:N}}` 的字串；`{{SKILL.md:44}}` 這種寫錯的格式不報錯，卡片上顯示原樣的文字，build 仍然 PASS。
- 使用者選了不改名、只修 builder，並在兩輪 6 個問題中決定：
  - check-rsdc 的 make_review.py 照 check-skill 檢查每個 `{{…}}`，訊息是「{token} is not a line reference such as {{en:4}} or {{tw:4}}」。
  - make_review.py 開頭說明 line reference 的那段補上這一句；README 的 make_review.py 那一條照「When the Skill Is Changed」跟著改。
  - check-rsdc 的 SKILL.md 在 builder 的 Exit 1 列的錯誤裡加上這一種，和 check-skill 一致，twin 跟著改。
  - glossary 不提另一個 skill 的格式。
  - 用複本驗證：一份 items.json 的複本放 `{{SKILL.md:44}}`，舊 builder PASS、新 builder FAIL；run 261117.1 的舊檔照樣通過。
  - 和 entry 改名一起做；改完 Task 137 才完成。

#### check-rsdc 的 standard 改為 RSDC Standard

- check-rsdc 的 term **standard** 是名詞，指 `RSDC-Standard.md`（rsdc:34），用了 16 次；check-skill 的 standard 是一般形容詞，只有 skill:22「the standard header」。
  對照兩個 skill 時會混淆；check-rsdc 內部 rsdc:140、142、274 也沒加粗。
- STE 字典只把 standard 列為形容詞；check-rsdc 的 Technical words 與 ste-custom.md 都沒有它，check_ste.py 卻 PASS，因為它只比對字，不分詞性。
- 使用者選了改名，並在兩輪 6 個問題中決定：
  - check-rsdc 的 term 改為 **RSDC Standard**，當專有名稱，對應檔名 `RSDC-Standard.md`；Technical words 加上 RSDC Standard。
  - 每一處指 RSDC-Standard.md 的 standard 都改為加粗的 **RSDC Standard**，包括 rsdc:140、142、274；rsdc:177 的 Prompt Example 是使用者的話，不改。
  - 只改 check-rsdc 的 SKILL.md、twin、README 與它的 scripts，其他 skill 不動；check-skill 的「the standard header」不改。
  - 和 entry 改名一起做；改完 Task 137 才完成。
  - check_ste.py 不分詞性是 asd-ste 的 checker defect，影響每個 STE 檔，不在 Task 137 的範圍，之後另開 task。

#### 套用 run 261117.11

- 使用者在 review page 選了 1.1 apply、3.1 apply、3.2 (a)；在兩輪 6 個問題中把其餘的定為 4.1、4.2、6.1 apply，5.1 (a)，並決定：
  - 分兩次 commit：先套用這次 run，再做改名，改名那次 commit 時 Task 137 完成。
  - 改名後只跑 script 的檢查，不再跑 `/check-skill`。
  - 改名時只搬 run 261117.11 的舊 key；items.json 的檔名改為 entries.json。
  - 5.1 (a) 記在Related，留給之後的 task。
- 套用的內容：
  - 1.1：`depends_on.py record --target ../chinese/SKILL.md` 重記 README.md 與 README-tw.md 的第 9 行；[[Task 135]] 已 commit，不必排除第 7–8 行。
  - 3.1、3.2 (a)：description 改為「the C4 model and its diagrams」，刪掉「that a person wrote」，結尾加上「The chinese skill can add a term to the keep-English list.」。
    只刪那幾個字仍超過 1024 字元，所以「It writes the checker output, the report data and the review page in its Working Dir」也改為「It writes its working data in its Working Dir」，working data 是 glossary 已有的說法；改完 1023 字元。
  - 4.1：Step 4 與 items file 的那幾句改用 list 與 line，twin 改用「清單」與「行」，README 那一行改為「for a line below another」。
    STE 因此多了 list (v) 與 lists 兩個 warning；Technical words 加上 list（STE 把 LIST 列為 technical noun）後，WARN 和改之前一樣是 8 個。
  - 4.2：verdict 的 glossary 拿掉「(check 7 on an RSDC that has no **twin**)」。
  - 6.1：Dataflow 的 linkStyle 加上 6（RSDC 進 Step 1 的箭頭），legend 加一句。
- 檢查：
  - STE：SKILL.md PASS，WARN 8 個，和 HEAD 一樣；README.md PASS，WARN 2 個，和 HEAD 一樣。
  - parity：SKILL 0 failure、1 warning（standard 有沒加粗的用法，改名時處理），README 0 failure；`diff_md.py --verify` 兩份都 PASS。
  - md-style 四份都不變；`depends_on.py check` 15 個 UNCHANGED。
  - run record 加上 Step 6；Skills Dashboard 的 check-rsdc 標上 needs check。
- 確認 builder 會把 twin 的 line reference 和英文檔的行配成一對：run 261117.11 的頁面顯示「SKILL-tw.md:402 (SKILL.md:398)」。

#### 改名與 builder 的修正

- 照「item 的名稱」到「check-rsdc 的 standard 改為 RSDC Standard」五節的決定，一次改兩個 skill：
  - term：item、decision item、items file 改為 entry、decision entry、entries file；Step 6（check-skill）與 Step 5（check-rsdc）的標題改為 Apply the Named Entries 與 Apply the Selected Entries；glossary 的 entry 定義改為「報告中帶編號的一個部分」，免得用 entry 定義 entry。
    一般用法的 item 不改：check-skill 的「find these items」「item 6」，check-rsdc 的「find this item」、README 的「these items」與「adds its item to the run record」。
  - entries file 是 `entries.json`：`items` 改為 `entries`，拿掉 `type`，`recommended` 改為 `best`，check-rsdc 加上 `severity`；兩支 make_review.py 以有沒有 `options` 分 direct fix 與 decision entry，decision entry 少了 `why` 也報 FAIL。
  - **Best option** 取代 **Recommended**，包括 check-skill 報告範例的那一行；**comment** 加進兩個 glossary，status file 的 `note` 改為 `comment`、`items` 改為 `entries`、`version` 改為 2，placeholder 改為「Comment (optional)」；status file 的 `items` 原本沒有決定，為了和 entries file 一致一起改。
  - check-rsdc 的 builder 照 check-skill 檢查每個 `{{…}}`；SKILL.md 的 Exit 1 與 README 的 make_review.py 那一條補上這一種。
  - check-rsdc 的 **RSDC Standard**：SKILL.md 13 處、README 5 處與兩份 twin；Technical words 加上 comment、severity 與 RSDC Standard。
    Technical words 拿掉 note 後，STE 把報告的 Notes 標成不在字典裡（WARN 8 個變 9 個）；使用者決定 note 留在 Technical words，comment 一起列，WARN 回到 8 個。
  - check-rsdc 的 description 因 items 改為 entries 變成 1027 字元，把「for the entries that the user selects」縮成「for the selected entries」，1014 字元。
  - CHANGES.md 加一則，寫出 Forge 要重建舊 run 的頁面就得先改格式，並重啟 review server。
- run 261117.11 用遷移的 script 改成 `entries.json`，status file 的 key 照新的內容重算，3 個 choice 都留著；8792 的 review server 以新程式重啟，8791 本來就沒在跑。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 兩個 review page 的檔案區塊改成 twin 在左、英文檔在右。
- ✅ Step 2 - 兩個 review builder 把 Problem、Fix 與 option 的變更中 `- ` 開頭的行畫成清單。

- ✅ Step 3 - check-skill 的 Step 4 加上這個寫法：有 twin 時，引用 twin 的行、引述 twin 的中文句子、Fix 先給中文新句子再給英文檔的新句子；沒有 twin 的檔，引英文的行與原文；Problem、Fix 與 option 的變更寫成條列；chat 的報告也照做。
- ✅ Step 4 - check-rsdc 的 Step 4 加上同樣的寫法，以 `{{tw:N}}` 為主，也寫成條列：等 [[Task 132.8]] 的 session commit 後，加回「寫進 Step 4」一節列的原文，SKILL-tw.md 與 README-tw.md 用 chinese skill 跟著改。
- ✅ Step 5 - 確認兩個 review builder 對 twin 的 line reference 會顯示另一份的對應行。
- ✅ Step 6 - 兩個 skill 的 SKILL-tw.md 用 chinese skill 跟著改；照各自 README 的「When the Skill Is Changed」改其他檔，跑它們列的檢查，包括 `/check-skill`。
- ✅ Step 7 - 看這個修改會不會讓 Forge 要做什麼，或讓 Forge 的檢查 FAIL；會的話，在 CHANGES.md 加 entry：只改報告的寫法，不加。
- ✅ Step 8 - 跑 `/check-skill check-skill`，也涵蓋這次 check-skill 的 make_review.py 把 twin 放左邊與畫清單的修改：run 261117.10 的 9 項都已套用。
- ✅ Step 9 - 套用 `/check-skill check-rsdc`（run 261117.11）使用者選的項：1.1、3.1、3.2 (a)、4.1、4.2、6.1；5.1 (a) 留給之後的 task。
- ✅ Step 10 - 把 item 改名為 entry，照「item 的名稱」一節的決定：兩個 skill、twin、README、兩支 make_review.py、review_server.js 與 items file 的 key；decision item、items file 跟著改；CHANGES.md 加 entry；跑各自 README 列的檢查。
- ✅ Step 11 - 和 entry 改名一起做，照「severity 與 type」一節的決定：嚴重度叫 severity（check-rsdc 的 Technical words 加上它），items file 拿掉 `type`，兩支 make_review.py 改檢查與分組並忽略舊 key，check-rsdc 的 review page 照 check-skill 顯示 severity。
- ✅ Step 12 - 和 entry 改名一起做，照「Recommended 改為 Best option」一節的決定：兩個 skill 與 twin 的 **Recommended** 改為 **Best option**，items file 的 `recommended` 改為 `best`，兩支 make_review.py 只讀 `best`、卡片顯示 Best option。
- ✅ Step 13 - 和 entry 改名一起做，照「使用者的 note 改為 comment」一節的決定：glossary 加 **comment**，status file 的 `note` 改為 `comment`，兩支 make_review.py 與 review_server.js 跟著改，placeholder 改為「Comment (optional)」，check-rsdc 的 Technical words 用 comment 取代 note 並跑 check_ste.py。
- ✅ Step 14 - 和 entry 改名一起做，照「line reference 不改名，修 check-rsdc 的 builder」一節的決定：check-rsdc 的 make_review.py 對不是 `{{en:N}}` 或 `{{tw:N}}` 的 `{{…}}` 報 FAIL，說明、README 與 SKILL.md 的 Exit 1 跟著改，用複本驗證。
- ✅ Step 15 - 和 entry 改名一起做，照「check-rsdc 的 standard 改為 RSDC Standard」一節的決定：check-rsdc 的 SKILL.md、twin、README 與 scripts 裡指 RSDC-Standard.md 的 standard 改為 **RSDC Standard**（rsdc:177 不改），Technical words 加上 RSDC Standard。
- ⊘ Step 16 - 逐一決定「severity 與 type」一節表中其他撞名要不要改；不影響 Task 137 何時完成。
  （交給 [[Task 139]]）

## 5. 驗證

- review page 的檔案區塊 twin 在左：check-skill run 261117.7 的頁面與 check-rsdc run 261115.5 的複本都是。
  結果：通過。
- review page 的 Problem、Fix 與 option 是清單，舊的 items 照舊顯示：check-skill run 261117.8 的頁面、check-rsdc 的複本，以及新舊 builder 對同一份複本的比對。
  結果：通過。

- 對一個有 twin 的 skill 跑 `/check-skill`：review page 的每張卡片都是 twin 的行在前、引述中文句子、Fix 先中文後英文檔。
- 對一份有 twin 的 RSDC 跑 `/check-rsdc`：review page 也一樣。

- 改名之後的檢查：
  - 兩支 make_review.py：run 261117.11 遷移後的複本 build 成功，`selections` 讀回 3 個 choice；check-rsdc run 261117.1 的複本，舊 builder 對 `{{SKILL.md:44}}` 仍 PASS，新 builder 報「is not a line reference such as {{en:4}} or {{tw:4}}」；沒有 `severity` 的 entry 報 FAIL，加上之後卡片顯示 severity。
  - review_server.js：PUT `entries` 寫出 `comment` 與 `version: 2`，舊的 `items` body 被拒。
  - STE：check-rsdc 的 SKILL.md 8 個 WARN、README 2 個，都和改之前一樣，PASS。
  - parity 四對都 0 failure；check-skill 的 SKILL 有 1 個 warning：comment 在 Step 2 的「whether the line is a comment」是一般用法，twin 譯成中文是對的。
  - `diff_md.py --verify` 四對都 PASS；md-style 八份都不變；`depends_on.py check` 兩份 README 都 UNCHANGED；`scan_skill.py` 對兩個 skill 都沒有缺標題，Step Purposes 與 Files Each Step Uses 沒有缺 step，description 986 與 1014 字元。
  - 照使用者的決定，不再跑 `/check-skill`。
  結果：通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-17

#### 當天摘要

- 提出
  - 建立 task：使用者看 check-skill run 261117.7 的 review page 時，要求有 twin 時說明以中文為主；261117.7 的 items 已照這個寫法重寫，規則等 [[Task 132.2]] 完成後寫進兩個 skill。
- twin 在左
  - 兩個 review page 改成 twin 在左、英文檔在右，check-skill 的選單也是 twin 在前；改成進行中。
- 畫成清單
  - 兩個 review builder 把 Problem、Fix 與 option 的變更畫成清單；check-skill run 261117.8 的 items 改寫成條列並重建。
- check-skill 的 Step 4
  - check-skill 的 Step 4 寫進以中文為主與條列（chinese run 261117.24、261117.25）；check-rsdc 的部分等 [[Task 132.8]] 的 session commit 後再加。
- /check-skill check-skill
  - `/check-skill check-skill`（run 261117.10）報出 9 項，等使用者選。
  - 套用 check-skill run 261117.10 的 9 項，並修 MUST FOLLOW 的連結規則（chinese run 261117.28、261117.29）。
- check-rsdc 的 Step 4
  - check-rsdc 的 Step 4 寫進以中文為主與條列（chinese run 261117.30、261117.31）。

#### 當天成果

- 狀態：進行中——兩個 skill 的 Step 4 都已寫進以中文為主與條列，check-skill 的 run 已套用；還要跑 `/check-skill check-rsdc`，那次 run 決定完就完成。

### 2026-11-18

#### 當天摘要

- /check-skill check-rsdc
  - `/check-skill check-rsdc`（run 261117.11）報出 7 項，等使用者選。
  - 套用 `/check-skill check-rsdc`（run 261117.11）的 1.1、3.1、3.2 (a)、4.1、4.2、6.1；5.1 (a) 留給之後的 task。
- item 改名為 entry
  - 記下 item 的候選名稱與撞名的例句；使用者決定改名為 entry，改完 Task 137 才完成。
- 記下一起改的名稱
  - 記下 type 的撞名：嚴重度叫 severity，形式不取名、拿掉 `type`，和 entry 改名一起做；其他撞名記成表，未決定。
  - 記下 Recommended 改為 Best option、`recommended` 改為 `best`，和 entry 改名一起做。
  - 記下使用者的 note 改為 comment、status file 的 `note` 改為 `comment`，和 entry 改名一起做。
  - 記下 line reference 不改名；check-rsdc 的 builder 放過錯誤格式的 `{{…}}`，和 entry 改名一起修。
  - 記下 check-rsdc 的 standard 改為 RSDC Standard，和 entry 改名一起做；check_ste.py 不分詞性留給之後另開的 task。
- 結案
  - 完成：item 改名為 entry、severity、Best option、comment、check-rsdc builder 的 line reference 檢查與 RSDC Standard 一起改好，run 261117.11 遷移成 `entries.json`，CHANGES.md 加一則。

#### 當天成果

- 狀態：完成——兩個 skill 的報告以中文為主並寫成條列，兩次 `/check-skill` 的 run 都已套用；item 改名為 entry，嚴重度叫 severity、拿掉 `type`，Recommended 改為 Best option，使用者的 note 改為 comment，check-rsdc 的 builder 擋下錯誤的 line reference，standard 改為 RSDC Standard。

### 2026-11-19

#### 當天摘要

- 跟上 Task 146
  - run 261117.11 的 5.1 (a) 留給之後的那一項，由 [[Task 146]] 做完：`check_rsdc.py` 加了 `--work-dir`，C4 model 的 export 寫進 caller 的 Working Dir，不再用 `tempfile`。

#### 當天成果

- 狀態：完成——兩個 skill 的報告以中文為主並寫成條列，兩次 `/check-skill` 的 run 都已套用；item 改名為 entry，嚴重度叫 severity、拿掉 `type`，Recommended 改為 Best option，使用者的 note 改為 comment，check-rsdc 的 builder 擋下錯誤的 line reference，standard 改為 RSDC Standard。

### 2026-11-27

#### 當天摘要

- 改格式
  - 2 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——兩個 skill 的報告以中文為主並寫成條列，兩次 `/check-skill` 的 run 都已套用；item 改名為 entry，嚴重度叫 severity、拿掉 `type`，Recommended 改為 Best option，使用者的 note 改為 comment，check-rsdc 的 builder 擋下錯誤的 line reference，standard 改為 RSDC Standard。
