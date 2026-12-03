# RSDC Check Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-28`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-28`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：bullet、byte-order mark、design pair、fence、flag、frontmatter、hash、index、mermaid、rule doc、rule script、suffix、twin。

這些規則說明 `check_rsdc.py` 怎麼檢查一份 RSDC。
`check_rsdc.py` 是這些規則的 rule script，本檔是它的 rule doc。
只在改規則或改 script 時，才讀本檔。
改了規則或 script 之後，執行 `test_check_rsdc.py`：它照本檔的例子檢查 script。

script 的每個檢查都有編號，本檔寫出每個檢查。

每條規則寫出編號、規則、原因、例外、結果與例子。
script 對每條規則給一行：`[PASS]` 加上那條規則，或一則訊息。
`[FAIL]` 訊息寫出問題，冒號之後寫出怎麼改正。
最後一行是 verdict。
WARN 不改 exit status，FAIL 讓它成為 1。

## 1. A Design Pair Has No Name That --forbid Gives

- **規則**：你給 `--forbid NAME` 時，英文 RSDC，以及有 `--tw` 時它的 twin，都沒有 NAME。
  你可以給不只一次 `--forbid`。
  script 把 NAME 當成完整的字找，大寫與小寫都算。
- **原因**：app 的 RSDC 寫的是 app。
  它不寫寫出它的 skill、執行那個 skill 的 skill，也不寫工具。
  這些改了的時候，RSDC 仍要是對的。
  指名寫出它的程序的 RSDC 是循環定義，這時 RSDC 就不是設計唯一的來源。
- **例外**：
  - script 只檢查 app 的 RSDC：RSDC 的 header quote 指名 `RSDC-App-tmp`。
    別的 RSDC，它給一行 WARN，不檢查這些名稱。
  - script 不檢查 fence 裡的行，也不檢查路徑裡的 NAME，例如 `checkpoints/asd-ste/`。
  - 不要把擁有這個 app 的 skill 給 `--forbid`，例如 `ReviewPage-RSDC.md` 的 `asd-ste`。
- **結果**：FAIL。
- **對**：`--forbid gen-rsdc-app`，RSDC 沒有 `gen-rsdc-app`。
- **錯**：`--forbid gen-rsdc-app`，twin 有 `由 gen-rsdc-app 寫出。` 這一行。
- **訊息**：`[FAIL] rule 1: the design pair names gen-rsdc-app: remove each name, and tell what the app itself does`。

## 2. The RSDC Does Not Change before Step 5

- **規則**：`--record-hash FILE` 把英文 RSDC，以及有 `--tw` 時它的 twin，的 SHA-256 hash 寫進 FILE。
  `--verify-hash FILE` 再算一次 hash，與 FILE 比對。
  兩個都不做別的檢查。
- **原因**：check-rsdc skill 在 Step 1 記下 hash，在 Step 4 比對。
  它在 Step 5 之前的 step 不改 RSDC 與它的 twin，連一個空白都不改。
- **例外**：`--record-hash` 或 `--verify-hash` 只和 `--rsdc` 與 `--tw` 一起給。
  給了別的參數時，script 以 exit status 2 停下。
- **結果**：記錄之後改過的每個檔都 FAIL。
- **對**：Step 4 給 `--verify-hash`，沒有檔改過。
- **錯**：一個 step 在 Step 5 之前，在 twin 加了一個空白。
- **訊息**：`[FAIL] rule 2: X-RSDC-tw.md changed after the record: undo each change, because the steps before Step 5 do not change the checked RSDC or its twin`。

## 3. Chapter 2 Gives Each Name That the Skill Uses

- **規則**：有 `--skill SKILL.md` 時，`SKILL.md` 的 inline code 裡每個程式檔名與每個 flag，都在 RSDC 的第 2 章。
  程式檔名以 `.py`、`.js` 或 `.mjs` 結尾，flag 以 `--` 開頭。
- **原因**：gen-rsdc-skill skill 說第 2 章定義 skill 用到的每個名稱。
  這樣讀 skill 的人在 RSDC 找得到每個名稱。
  RSDC 沒有給出某個名稱時，skill 可能用不同的字給它，而沒有文件讓兩邊一致。
- **例外**：script 不檢查 `SKILL.md` 的 fence 裡的行。
  script 不檢查寫出 `{skillGroups.common}/scripts` 的 script 的 inline code，例如 `save_step.py --new-run`。
  這種 script 記錄 skill 的進度，不是 system 的一部分。
- **結果**：WARN，因為一個名稱可能用別的字寫在第 2 章。
- **對**：`SKILL.md` 給 `build.py --out x`，第 2 章給 `build.py` 與 `--out`。
- **錯**：`SKILL.md` 給 `--force`，只有第 3 章給它。
- **訊息**：`[WARN] rule 3: chapter 2 of the RSDC does not give 1 name(s) that SKILL.md uses: define each one in chapter 2, or write it as a word that chapter 2 defines`。

## 4. The Template Records the Version of the Standard

- **規則**：有 `--standard RSDC-Standard.md` 時，RSDC template 與它的 twin 都在 `**Version**` 之後記下 standard 的版本。
  兩個檔也都以自己的版本開始 header quote，寫成 `> Version: yymmdd` 這一行。
- **原因**：寫的人找得到 template 遵守的是哪一版 standard。
- **例外**：standard 沒有版本，或 template 沒有記下 `**Version**` 時，script 以 exit status 2 停下。
- **結果**：FAIL。
- **對**：standard 給 `> Version: 261121`，template 與它的 twin 記下 `**Version** 261121`。
- **錯**：twin 記下 `**版本** 261116`。
- **訊息**：`[FAIL] rule 4: the template's twin records the standard's version, 261121: bring the template's twin in line with the standard, then write 261121 after its **Version**`。

## 5. The Template Records the Standard as It Is Now

- **規則**：有 `--standard` 時，template 的 header quote 連到的每個 standard 的檔，都記下這個檔現在的 fingerprint。
  template 與它的 twin 都遵守這條規則。
- **原因**：同一天的所有改動，版本都一樣。
  檔改了，fingerprint 就會變。
- **例外**：template 沒有連到 standard，或連結之後沒有記下 fingerprint 時，script 以 exit status 2 停下。
- **結果**：FAIL。
- **對**：template 記下的 `RSDC-Standard.md` 的 fingerprint，就是 `depends_on.py` 現在算出的。
- **錯**：你改了 `RSDC-Standard.md` 的一個字，template 沒有記下新的 fingerprint。
- **訊息**：`[FAIL] rule 5: the RSDC template records RSDC-Standard.md at its content now, 1a2b3c4d5e6f: bring it in line with what changed in RSDC-Standard.md, then record it anew - depends_on.py record - in both the template and its twin`。

## 6. The Script Can Read Each File

- **規則**：沒有 `--tw` 時，英文 RSDC 是沒有 byte-order mark 的 UTF-8，它的每個 fence 都有關上。
  它沒有舊格式的 placeholder，也就是名稱前後各有三個底線的寫法。
- **有 --tw 時的規則**：英文 RSDC 與它的 twin 都是沒有 byte-order mark 的 UTF-8。
  兩個檔都沒有舊格式的 placeholder。
  twin 的每個 fence 都有關上。
  兩個檔的行尾相同。
- **原因**：之後的規則逐行讀每個檔，有 `--tw` 時還比對兩個檔。
  byte-order mark、沒關上的 fence 或不同的行尾，都會讓行不一樣。
- **例外**：script 把 CRLF 當成 LF 讀。
- **結果**：FAIL。
  行尾不同是 WARN，因為 script 把 CRLF 當成 LF 讀。
- **對**：兩個檔都是 UTF-8，沒有 byte-order mark，每行都以 LF 結尾。
- **錯**：twin 以 byte-order mark 開頭。
- **訊息**：`[FAIL] rule 6: both files are UTF-8 without a byte-order mark: save each file as UTF-8 without a byte-order mark`。

## 7. The Twin Agrees with the English File Line for Line

- **規則**：有 `--tw` 時，twin 的行數與英文檔相同。
  twin 的每一行與英文的那一行是同一種。
  種類有：每一層的標題、每一種縮排的 bullet 與編號項目、每一種格數的表格列。
  其他種類有：引用、fence 裡的行、文字行與空行。
- **原因**：chinese skill 逐行翻譯。
  讀的人在同一個行號找得到一行的翻譯。
  兩份檔不一致時，它們寫的就不是同一個系統。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：英文檔的第 12 行是 bullet，twin 的第 12 行也是 bullet。
- **錯**：twin 比英文檔少一行。
- **訊息**：`[FAIL] rule 7: the twin has as many lines as the English file (120 / 119): translate the English file line for line, with one twin line for each English line`。

## 8. The Two Files Have the Same Headings

- **規則**：有 `--tw` 時，twin 的每個標題都與英文的標題相同，title 也相同。
- **原因**：章節引用，例如 `§2.3 *Dataflow*`，用英文寫出標題。
  引用要在兩個檔都找得到那一節。
- **例外**：twin 的 title 還以舊的 suffix ` (繁體中文)` 結尾時，是 WARN，不是 FAIL。
- **結果**：FAIL。
  舊的 suffix 是 WARN。
- **對**：兩個檔都有 `## 2.3 Dataflow` 這個標題。
- **錯**：twin 的標題是 `## 2.3 資料流`。
- **訊息**：`[FAIL] rule 8: headings are identical, the title included: copy each heading of the English file into the twin as it is`。

## 9. The Two Files Have the Same Code

- **規則**：有 `--tw` 時，twin 的每個 fence 都與英文的 fence 相同，一點都沒改。
  twin 的每一節，章節引用都與英文的那一節相同。
  它也含有英文那一節的每一個 inline code，次數不少於英文。
- **原因**：chinese skill 不翻譯程式碼、名稱與引用。
- **例外**：script 不算 inline code 裡的章節引用。
  twin 可以比英文那一節更多次寫出某個 inline code，因為英文用「which」的地方，中文可以再寫一次名稱。
- **結果**：FAIL。
- **對**：英文的一節有 `check_rsdc.py` 與 `§2.3`，twin 的那一節也有這兩個。
- **錯**：twin 翻譯了 fence 裡的一則註解。
- **訊息**：`[FAIL] rule 9: fenced blocks are byte-identical: copy each fenced block of the English file into the twin as it is`。

## 10. The Two Files Have the Same Links

- **規則**：有 `--tw` 時，twin 的每個連結都連到英文連結的同一個檔，順序也相同。
  兩個檔不互相連結。
- **原因**：兩個檔寫的是同一件事，參照同樣的檔。
  讀的人從檔案清單打開 twin，不是從連結。
- **例外**：script 不檢查 fence 裡的連結。
- **結果**：FAIL。
- **對**：兩個檔都連到 `RSDC-Standard.md`。
- **錯**：英文檔連到 `X-RSDC-tw.md`。
- **訊息**：`[FAIL] rule 10: neither file links to the other: remove each link between the two files`。

## 11. The Twin Uses the Shared Sentences of the Template

- **規則**：有 `--tw` 時，英文檔的一行可能與 template 的一行相同。
  這時 twin 的那一行與 template 的 twin 的那一行相同。
- **原因**：所有的 twin 都用同樣的字寫共用的事。
- **例外**：script 不檢查空行、標題、引用、表格的分隔列、fence，也不檢查有 placeholder 的行。
- **結果**：WARN，因為 twin 可能有好的原因用不同的字。
  template 與 template 的 twin 行數不同時是 FAIL，因為這時 script 找不到共用的句子。
- **對**：英文檔照抄 template 的一句，twin 照抄 template 的 twin 的同一行。
- **錯**：twin 用不同的字把那一句再翻譯一次。
- **訊息**：`[WARN] rule 11: shared sentences the twin words otherwise than the template's twin`。

## 12. The Twin Keeps the Terms

- **規則**：有 `--tw` 與 `--keep tw-keep-english.md` 時，twin 的文字沒有 keep-English 清單標出的譯法。
  有 `--tw` 時，英文檔的每個 term 在 twin 那一行出現的次數，與在英文那一行一樣多。
  term 是 Terminology、Artifact Types 與 Naming and Data Structures 給的名稱，以及 stage 的名稱。
- **原因**：term 是名稱，twin 保留它的英文。
- **例外**：script 不檢查 fence、inline code 與標題。
  兩個檔的行數不同時，script 比對整個檔的次數。
  有些行照抄 template 的一句，而它們的 twin 那一行與 template 的 twin 的那一行相同。
  script 不檢查這些行。
  template 的 twin 選了這些字，規則 11 會檢查它們。
- **結果**：WARN，因為一個字也可能是別的意思。
- **對**：英文那一行與 twin 那一行，都有一次 term `caller`。
- **錯**：twin 那一行把 `caller` 譯成中文。
- **訊息**：`[WARN] rule 12: terms the twin uses less often than the English file (English / twin) - a term rendered in Chinese, or the same word in another sense`。

## 13. The Twin Is Written in the Form of the Template's Twin

- **規則**：有 `--tw` 時，twin 的英文與中文之間有空格，粗體字的前後也有。
  twin 的 bullet 用 `- **名稱** —— 說明` 的寫法。
- **原因**：所有的 twin 看起來都一樣。
- **例外**：script 不檢查 fence、inline code、連結目標與標題。
- **結果**：WARN。
- **對**：`執行 check-rsdc 之後`。
- **錯**：`執行check-rsdc之後`。
- **訊息**：`[WARN] rule 13: English run into Chinese with no space between them`。

## 14. The RSDC Does Not Name the Skill

- **規則**：有 `--skill SKILL.md` 時，`SKILL.md` 的 frontmatter 有一個名稱，RSDC 沒有這個名稱。
  有 `--skill-name NAME` 時，RSDC 沒有 NAME。
  script 找這個名稱時，大寫與小寫都算。
- **原因**：RSDC 寫的是系統，不是用它的 skill。
  skill 的名稱改了的時候，RSDC 仍要是對的。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：skill 是 `compile-skill`，RSDC 寫的是 Skill Compiler。
- **錯**：RSDC 有 `compile-skill runs this system` 這一行。
- **訊息**：`[FAIL] rule 14: the RSDC never names the skill "compile-skill": remove each name, and tell what the system itself does`。

## 15. Each Section Citation of the Skill Is Correct

- **規則**：有 `--skill` 時，`SKILL.md` 的每個章節引用，例如 `§2.3 *Dataflow*`，都符合這些條件：
  - 它引用第 1 章或第 2 章，不引用第 3 章或第 4 章。
  - 它在編號之後寫出那一節的標題。
  - RSDC 有這個編號的一節。
  - 這一節或它的一個小節的標題，以引用寫出的標題開頭。
- **原因**：skill 寫的是系統做什麼，這由第 1 章與第 2 章寫出。
  各節換了編號時，標題指出正確的那一節。
  第 3 章與第 4 章寫系統的設計與程式碼。
  改設計或程式碼，可能改掉它們的文字與編號。
  這時引用它們的地方會指到錯的那一節，而且沒有錯誤顯示出來。
- **例外**：script 不檢查 fence 或 inline code 裡的引用，也不檢查別的檔的引用。
- **結果**：FAIL。
- **對**：`SKILL.md` 給 `§2.3 *Dataflow*`，RSDC 有 `## 2.3 Dataflow`。
- **錯**：`SKILL.md` 給 `§2.3`，沒有標題。
- **訊息**：`[FAIL] rule 15: every § citation names the heading of the section it cites - a number alone lands on whatever section takes that number once the sections are renumbered: add the heading of each cited section after its number`。

## 16. The Skill Has Its Dataflow in Its README

- **規則**：有 `--skill` 時，`SKILL.md` 沒有 `# Dataflow` 這一節。
  `SKILL.md` 旁邊的 `README.md` 有 `## Dataflow` 這一節，裡面有一張 mermaid 圖。
  `SKILL.md` 的 Workflow 的每個 step，都是圖上的一個 node，用 step 的完整名稱。
  圖上每個 `linkStyle` 的 index，都是圖上一條邊的 index。
- **原因**：skill 的每次執行都讀整份 `SKILL.md`，但用不到 Dataflow。
  改 skill 的人在 README 讀 Dataflow。
- **例外**：沒有。
- **結果**：FAIL。
  README 沒有 `## Dataflow` 是 WARN。
- **對**：圖上有 `Step 2 - Run the RSDC Checker` 這個 node。
- **錯**：圖上有 12 條邊，一個 `linkStyle` 給 index 12。
- **訊息**：`[FAIL] rule 16: every linkStyle index of the skill's DFD names an edge that exists: remove each index that has no edge, or correct it`。

## 17. The Skill Links to Its RSDC

- **規則**：有 `--skill` 時，`SKILL.md` 有一個連到 RSDC 的連結。
  `SKILL.md` 連到 RSDC 檔的每個連結，從 skill 的目錄或它上面的目錄，都找得到那個檔。
- **原因**：執行 skill 的 agent 從這個連結打開 RSDC。
- **例外**：script 不檢查 fence 裡的連結，也不檢查有 placeholder 的連結，例如 `{skillGroups.common}`。
- **結果**：FAIL。
- **對**：`SKILL.md` 連到 `references/SkillCompiler-RSDC.md`，這個檔也在。
- **錯**：`SKILL.md` 寫出 RSDC 的名稱，但沒有連到它。
- **訊息**：`[FAIL] rule 17: the skill links to SkillCompiler-RSDC.md: link SkillCompiler-RSDC.md from SKILL.md, where it names the RSDC`。

## 18. No Text of the Template Stays

- **規則**：沒有 `--tw` 時，RSDC 沒有 template 的 placeholder，例如 `{SYSTEM}`。
  它也沒有 template 的說明行：template 的引用行，或以 `> **Optional.**` 開頭的行。
- **原因**：placeholder 與說明是告訴寫的人要寫什麼。
  讀 RSDC 的人不應看到它們。
- **例外**：header quote、STE 的說明與連到 standard 的連結不是說明行，RSDC 保留它們。
- **結果**：FAIL。
- **對**：寫的人把 `{SYSTEM}` 換成 `Skill Compiler`。
- **錯**：RSDC 留著 template 一行以 `> **Optional.**` 開頭的說明。
- **訊息**：`[FAIL] rule 18: no placeholder of the template is left: replace each placeholder with the text that it stands for`。

## 19. The Header Quote Links the Standard and the Template

- **規則**：沒有 `--tw` 時，RSDC 的 header quote 保留 template 連到 standard 的每個連結，例如 `> [[RSDC-Standard]]`。
  它也連到寫出這份 RSDC 的 template，例如 `> [[RSDC-Skill-System-tmp]]`。
- **原因**：`depends_on.py` 從這些連結找到 RSDC 遵守的檔。
  twin 的檢查從連到 template 的連結，找到 template 的 twin。
- **例外**：連結之後的日期與 fingerprint 改了，連結仍然是對的。
- **結果**：FAIL。
- **對**：header quote 有 `> [[RSDC-Standard]]`、`> [[data-types]]` 與 `> [[RSDC-Skill-System-tmp]]`。
- **錯**：寫的人拿掉了 `> [[data-types]]` 這一行。
- **訊息**：`[FAIL] rule 19: the links to the standard are kept: put each link back into the header quote, as the template gives it`。

## 20. Line 1 Is the Title, and No Line Links to the Twin

- **規則**：沒有 `--tw` 時，RSDC 的第 1 行是第 1 層的標題，照 template 的 title 的寫法。
  RSDC 沒有一行連到它的 twin。
- **原因**：每份 RSDC 都以同一種行開始。
  讀 twin 的人從檔案清單打開它，RSDC 不提它。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：第 1 行是 `# Skill Compiler - RSDC`，template 給 `# {SYSTEM} - RSDC`。
- **錯**：RSDC 有 `The Chinese version is in [the twin](SkillCompiler-RSDC-tw.md).` 這一行。
- **訊息**：`[FAIL] rule 20: no line links to the twin, SkillCompiler-RSDC-tw.md: remove each link to the twin`。

## 21. The Chapters and the Numbers of the Sections

- **規則**：沒有 `--tw` 時，RSDC 有 template 的四個章標題，字一樣，順序也一樣。
  每一章的節編成 N.M，從 1 開始，沒有缺號。
- **原因**：章節引用以編號找到一節。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：第 2 章有 2.1、2.2 與 2.3 三節。
- **錯**：第 2 章有 2.1 與 2.3 兩節。
- **訊息**：`[FAIL] rule 21: sections are numbered N.M within their chapter, from 1, with no gap: number the sections again - renumber_rsdc.py renumbers them and their citations`。

## 22. The RSDC Has the Sections of the Template

- **規則**：沒有 `--tw` 時，RSDC 有 template 沒有標成 Optional 的每一節。
  各節照 template 的順序。
  skill 系統的 template 沒有 Directory Structure 與 Presentation Form，這時 RSDC 也沒有這兩節。
- **原因**：standard 定出 RSDC 的各節，template 照 standard 的順序寫出它們。
- **例外**：template 沒有的一節是 WARN，不是 FAIL。
  只有 standard 要你保留時才保留它。
- **結果**：FAIL。
  template 沒有的一節是 WARN。
- **對**：RSDC 有 template 的每一節，順序也一樣。
- **錯**：skill 系統的 RSDC 有 `## 3.5 Directory Structure` 這一節。
- **訊息**：`[FAIL] rule 22: no Directory Structure section: where the programs sit is the skill's to say: remove the section`。

## 23. The Headings and the Bullets Have the Form of the Template

- **規則**：沒有 `--tw` 時，每個標題前有一個空行。
  metadata 之後的 bullet 用 `- **Name** — what it is` 的寫法，不用 `* `，名稱之後也不用冒號。
- **原因**：所有的 RSDC 看起來都一樣。
- **例外**：script 不檢查 fence 裡的行。
- **結果**：WARN。
- **對**：`- **Stage** — what it does`。
- **錯**：`* **Stage**: what it does`。
- **訊息**：`[WARN] rule 23: headings with no blank line before them`。

## 24. Chapter 1 Does Not Tell How the System Works

- **規則**：沒有 `--tw` 時，第 1 章沒有 inline code、URL 路徑、檔名與 flag。
- **原因**：第 1 章寫的是問題與需求。
  第 3 章與第 4 章才寫系統怎麼運作。
- **例外**：script 不檢查標題、fence 與連結目標。
- **結果**：WARN，因為問題可能需要一個名稱，只有讀的人看得出差別。
- **對**：第 1 章寫系統檢查一份 RSDC。
- **錯**：第 1 章寫 `check_rsdc.py --rsdc` 檢查一份 RSDC。
- **訊息**：`[WARN] rule 24: chapter 1 names the code - inline code, a URL path, a file name or a flag; chapter 1 must not tell how the system does its work`。

## 25. No Citation Goes Forward

- **規則**：沒有 `--tw` 時，每個章節引用，例如 `2.3` 或 `(2.3)`，都引用它前面的一節。
  每個章的引用，例如 `chapter 2`，都引用它前面的一章。
- **原因**：讀的人從頭讀 RSDC，只知道前面寫過的。
- **例外**：script 從標題的編號讀出一行在哪一章、哪一節。
  它不檢查標題、fence 與 inline code。
  `§` 之後的編號是引用別的檔，例如 `SKILL.md` 裡的，script 不檢查它。
- **結果**：FAIL。
  這些是 WARN：
  - 一節引用自己。
  - 一個看起來像引用、但 RSDC 沒有那一節的編號。
  - Dataflow 列出之前就用到的 stage 名稱，因為那個字可能是別的意思。
- **對**：2.5 節引用 `2.3`。
- **錯**：1.2 節引用 `2.3`。
- **訊息**：`[FAIL] rule 25: no forward reference: every citation is of a chapter or section numbered before it: cite only a chapter or a section before this one, or move the text after what it cites`。

## 26. The System Context Is the View of the C4 Model

- **規則**：沒有 `--tw` 時，System Context 這一節有一張 mermaid 圖，就是 `structurizr export -f mermaid` 寫出的 C4 model 的 System Context view。
  view 上的每個人與每個外部系統，Terminology 或 Artifact Types 都以同一個名稱寫出。
- **原因**：人畫的圖不會跟著程式碼一起改。
  同一個東西有兩個名稱，看不出它是同一個。
- **例外**：RSDC 沒有 System Context 這一節時，script 不檢查。
- **結果**：FAIL。
- **對**：view 有 `Caller` 這個人，Terminology 也寫 `Caller`。
- **錯**：view 有 `Caller` 這個人，Terminology 卻寫 `Requester`。
- **訊息**：`[FAIL] rule 26: every person and every external system of the System Context view is named as Terminology or Artifact Types names it - settle each other name with the user, then change the model or those sections: name each one as Terminology or Artifact Types names it`。

## 27. The RSDC Is in STE

- **規則**：沒有 `--tw` 時，`check_ste.py --ste` 對 RSDC 給 PASS。
- **原因**：standard 要你以 STE 寫 RSDC。
- **例外**：script 可能找不到 `check_ste.py`，或 `check_ste.py` 以 0 或 1 以外的 exit status 停下。
  這時 script 給一行 WARN，不做這個檢查。
  有 `--work-dir` 時，script 把 `check_ste.py` 的完整輸出寫進 Working Dir 的 `ste/`。
- **結果**：FAIL，因為 `STE_FAILS` 是 `True`。
  你把 `STE_FAILS` 設成 `False` 時，結果是 WARN。
- **對**：RSDC 的每一句都遵守 STE 的規則。
- **錯**：RSDC 有一句 40 個字的句子。
- **訊息**：`[FAIL] rule 27: the RSDC is in STE (the RSDC Standard: Write the RSDC in STE): check_ste.py --ste gives PASS: correct the RSDC for each [FAIL] line of check_ste.py`。

## 28. The Goals Table Has One Row for Each Goal

- **規則**：沒有 `--tw` 時，Invariants 這一節以 goals 表 `| Goal | Carried by |` 結尾。
  1.4 節的每個 goal 在表裡都有一列，用 goal 的名稱。
- **原因**：這張表寫出每個 goal 由哪些 invariant 維持。
- **例外**：RSDC 沒有 1.4 節或沒有 Invariants 這一節時，script 不檢查。
- **結果**：FAIL。
- **對**：1.4 節有 A 與 B 兩個 goal，表也有 A 與 B 兩列。
- **錯**：1.4 節有 goal C，表沒有 C 這一列。
- **訊息**：`[FAIL] rule 28: the goals table has one row for each goal of 1.4, by its name: give each goal of 1.4 one row, with the name that 1.4 gives it`。

## 29. A Component Does Each Stage

- **規則**：沒有 `--tw` 時，Dataflow 列出的每個 stage，CLI 或 Core Component Responsibilities 都寫出做它的 component。
  下面這些也是這條規則的一部分，但結果是 WARN：
  - CLI 的每個 invocation 都以 `python ` 開頭。
  - CLI 以 `- **Component Name**, the program` 的寫法寫出每個 component。
  - Core Component Responsibilities 拆解 CLI 寫出的每個 component。
- **原因**：沒有 component 做的 stage，系統就沒有做這件工作。
- **例外**：app 沒有 CLI，這時 script 只在 Core Component Responsibilities 找 component。
- **結果**：FAIL。
  其他部分是 WARN。
- **對**：Dataflow 列出 stage Compile，CLI 寫出 Compile 是 component Compiler 的工作。
- **錯**：Dataflow 列出 stage Publish，沒有 component 寫出它。
- **訊息**：`[FAIL] rule 29: every stage of the Dataflow has a component that performs it - one with none is an activity nobody implemented: name the component that performs each stage, in CLI or in Core Component Responsibilities`。

## 30. Verification Obligations Names Each Component

- **規則**：沒有 `--tw` 時，Verification Obligations 這一節有 `| Claim | Rule | Proven by | Performed by |` 這張表。
  Core Component Responsibilities 的每個 component 都在表的一列裡。
- **原因**：standard 要你寫出怎麼證明每個 component 能運作。
- **例外**：RSDC 沒有 Verification Obligations 這一節時，script 不檢查。
- **結果**：WARN。
- **對**：每個 component 都在一列的 Performed by 格裡。
- **錯**：component Publisher 不在任何一列。
- **訊息**：`[WARN] rule 30: components no row of Verification Obligations names - nothing shows they work`。

## 31. The Dataflow Has the Parts of the Template

- **規則**：沒有 `--tw` 時，Dataflow 這一節以它的 stage 清單開始，每個 stage 一個 `- **Stage** what it does` 的 bullet。
  它有 template 的 Dataflow 的各個小節，順序一樣，沒有別的小節。
  它有 read/write 表 `| Data | Type | Written by | Made from | Read by |`，沒有圖。
- **原因**：read/write 表是唯一寫出誰寫、誰讀每份資料的地方。
  圖是第二份，不會跟著表一起改。
  stage 裡面怎麼做，寫在 Execution Flow，不寫在 Dataflow。
- **例外**：script 以表頭在整個 Dataflow 裡找這張表，不以它小節的名稱找。
- **結果**：FAIL。
- **對**：Dataflow 有 Read/Write Table、Data Read/Write Rules、Order Imposed by the Data 與 Exception Paths。
- **錯**：Dataflow 有一張 mermaid 圖。
- **訊息**：`[FAIL] rule 31: the Dataflow draws no diagram - its read/write table is the one place that says who writes and who reads each piece of data, and a second copy drifts from it: remove the diagram from the Dataflow`。

## 32. The Cells of the Read/Write Table Have Correct Names

- **規則**：沒有 `--tw` 時，read/write 表的每一列有五格。
  每個 Type 格是 `external input`、`one-run data` 或 `record`。
  Written by 與 Read by 裡的每個名稱，是 Dataflow 的一個 stage，或 Terminology 或 Artifact Types 寫出的一個 role。
  Data 格裡的每個名稱，Terminology 或 Artifact Types 都有寫出。
  Dataflow 的每個 stage，都在某一列的 Written by 或 Read by 裡。
- **原因**：這張表用 RSDC 定的名稱，寫出每個 stage 讀什麼、寫什麼。
- **例外**：Written by 裡括號中的 role，是用手改 external input 的人。
- **結果**：FAIL。
- **對**：一列寫 `| Skill Source | external input | (Skill Author) | | Compile |`。
- **錯**：一個 Type 格寫 `input`。
- **訊息**：`[FAIL] rule 32: every Type is external input, one-run data or record: write one of these types in each Type cell`。

## 33. The Writers and the Sources Agree with the Type

- **規則**：沒有 `--tw` 時，沒有 stage 寫 external input。
  只有 record 有 Made from。
  Made from 寫出的每份資料，都是表的一列。
  寫 record 的 stage，讀過它的 Made from 寫出的每份資料。
- **原因**：external input 來自系統之外。
  寫 record 的 stage 沒讀它的來源時，record 有一個表沒寫出的來源。
- **例外**：沒有。
- **結果**：FAIL。
- **對**：record Compiled Script 的 Made from 寫 Skill Source，Compile 寫這份 record，也讀 Skill Source。
- **錯**：stage Compile 寫 Skill Source，而 Skill Source 是 external input。
- **訊息**：`[FAIL] rule 33: no stage writes an external input - a role that changes one by hand is in brackets: remove the stage from Written by, or make the data one-run data or a record`。

## 34. The RSDC Tells the Defects That the Table Shows

- **規則**：沒有 `--tw` 時，script 在 read/write 表找 `data-types.md` 的兩種 defect：
  - 一份 record 有不只一個寫入者，而第一個之後的寫入者沒有讀它。
  - 一個 stage 讀的資料，沒有人寫它。
- **每種 defect 的規則**：Data Read/Write Rules 有 template 為這種 defect 寫的那一段，這一段寫出資料的名稱。
  表沒有這種 defect 時，就沒有這一段。
- **原因**：表的 defect 就是系統的 defect，RSDC 要寫出它。
- **例外**：第二種 defect，script 不檢查 external input。
- **結果**：這一段有寫出的 defect 是 WARN。
  這一段沒寫出的 defect 是 FAIL；表沒有 defect 卻有這一段，也是 FAIL。
- **對**：表沒有 defect，Data Read/Write Rules 也沒有寫 defect 的那一段。
- **錯**：沒有人寫 one-run data decisions，Compile 卻讀它，也沒有一段寫出它。
- **訊息**：`[FAIL] rule 34: the read/write table shows data with no source, and the Data Read/Write Rules do not name it under **A defect by the has-a-source rule.**: correct the table, or name each piece of data in that paragraph of the template`。

## 35. The Order and the Exception Paths

- **規則**：沒有 `--tw` 時，Order Imposed by the Data 這一小節有 `No stage reads what a later stage writes.` 這一句。
  Exception Paths 這一小節以粗體寫出三種路徑：Ending with nothing written、Stopping midway、Re-entering midway。
- **原因**：standard 定出每個 Dataflow 的這些部分。
- **例外**：RSDC 沒有這些小節時，script 不檢查。
- **結果**：FAIL。
- **對**：Exception Paths 有 `**Stopping midway**`。
- **錯**：Exception Paths 沒有 `**Re-entering midway**`。
- **訊息**：`[FAIL] rule 35: the exception paths are Ending with nothing written, Stopping midway, Re-entering midway: give each exception path in bold, as the template gives it`。

## 36. Each linkStyle Index Has an Edge

- **規則**：沒有 `--tw` 時，RSDC 每張 mermaid 圖的每個 `linkStyle` index，都是圖上一條邊的 index。
- **原因**：index 沒有對應的邊時，mermaid 不畫出這張圖。
- **例外**：script 從 0 開始數邊，看不見的邊 `~~~` 也算。
- **結果**：FAIL。
- **對**：圖有 12 條邊，最大的 index 是 11。
- **錯**：圖有 12 條邊，一個 `linkStyle` 給 index 12。
- **訊息**：`[FAIL] rule 36: every linkStyle index names an edge that exists: remove each index that has no edge, or correct it`。

## 37. The Containers and the Components Embed the Views of the Model

- **規則**：沒有 `--tw` 時，Containers 這一節嵌入 C4 model 的 Container view，照 `structurizr export -f mermaid` 寫出的樣子。
  Components 的每個小節寫出它的 view 名稱，例如 `Components-x`，並嵌入那張 Component view。
  Core Component Responsibilities 的每個 component，都寫出 Components 嵌入的一張 view。
- **原因**：人畫的圖不會跟著程式碼一起改。
- **例外**：RSDC 沒有這些節時，script 不檢查。
- **結果**：FAIL。
- **對**：Python scripts 這個小節寫出 view `Components-Scripts`，並嵌入那張 view 的匯出。
- **錯**：Core Component Responsibilities 的一個 component 沒有寫出 view。
- **訊息**：`[FAIL] rule 37: every component of the Core Component Responsibilities names the view of the Components that draws it: name, in each component, the view of the Components that draws it`。

## 38. The Components Are the Components of the Model

- **規則**：沒有 `--tw` 時，Core Component Responsibilities 的每個 component 寫出的檔，與 `workspace.dsl` 某個 component 的 `source` property 相同。
  `workspace.dsl` 裡每個有檔的 component，都是 Core Component Responsibilities 的一個 component。
- **原因**：檔可以看出兩個名稱是同一個 component。
- **例外**：規則 42 給 WARN 時，script 不檢查這條規則。
- **結果**：FAIL。
- **對**：component Compiler 寫 `compile.py`，model 某個 component 的 `source` 是 `compile.py`。
- **錯**：Core Component Responsibilities 的一個 component 寫 `scripts/publish.py`，model 沒有 component 有這個檔。
- **訊息**：`[FAIL] rule 38: every component of the Core Component Responsibilities is a component of workspace.dsl with the same files: give each component the files that its source property gives in the model, or correct the model`。

## 39. The Views That the RSDC Gives Are in the Model

- **規則**：沒有 `--tw` 時，Components 與 Core Component Responsibilities 寫出的每張 view，都是 `workspace.dsl` 的 Component view。
  一個 component 寫出的 view，也畫出那個 component。
  Execution Flow 的表寫出的每張 dynamic view，都是 `workspace.dsl` 的 dynamic view。
- **原因**：讀的人打開 RSDC 寫出的 view，要在裡面找到那個 component。
- **例外**：規則 42 給 WARN 時，script 不檢查這條規則。
- **結果**：FAIL。
- **對**：component Compiler 寫出 view `Components-Scripts`，那張 view 畫出 Compiler。
- **錯**：Execution Flow 寫出 dynamic view `Publish`，model 沒有這張 view。
- **訊息**：`[FAIL] rule 39: every dynamic view of the Execution Flow is a dynamic view of workspace.dsl: name only a dynamic view of the model, or add the view to the model`。

## 40. Each Embedded Diagram Is the Export of Now

- **規則**：沒有 `--tw` 時，System Context、Containers 與 Components 嵌入一些圖。
  每張圖都與 `structurizr export -format mermaid` 現在寫出的 view 逐行相同。
- **原因**：model 最後一次改動之前的匯出，寫的不是 model 現在的內容。
- **例外**：script 不管行尾的空白。
  規則 42 給 WARN 時，script 不檢查這條規則。
- **結果**：FAIL。
- **對**：你改了 model，再匯出一次 view，並嵌入它。
- **錯**：你改了 model，RSDC 還留著之前的匯出。
- **訊息**：`[FAIL] rule 40: every embedded diagram is the view workspace.dsl exports now, as `structurizr export -format mermaid` writes it: export each view again, and embed it`。

## 41. The Read/Write Table Agrees with the Relationships of the Model

- **規則**：沒有 `--tw` 時，read/write 表的每個 external input 與每份 record，在 `workspace.dsl` 都有一個同名的元素。
  一個 stage 讀或寫這份資料時，做這個 stage 的一個 component 與這個元素有一條關係。
  一個 component 與這種元素的每條關係，都是這個 component 做的某個 stage 的一次讀或寫。
- **原因**：表與 model 寫的是同一件事，一邊不能寫得比另一邊多。
- **例外**：script 不檢查 one-run data，也不檢查一個 component 只做了一部分的 stage。
  一條關係的方向可以是兩邊。
  規則 42 給 WARN 時，script 不檢查這條規則。
  keeper 用手寫、寫在括號中的 external input，不必有同名的元素。
  template 以這種寫法給出規則的副本，而這些副本是程式裡的常數，model 不畫它們。
- **結果**：FAIL。
  external input 或 record 沒有同名的元素時，是 WARN。
  原因是兩個名稱可能是同一個東西的不同寫法。
- **對**：Compile 讀 Skill Source，model 有 Compiler 與 Skill Source 之間的一條關係。
- **錯**：model 有 Source Scanner 與 Workspace configuration 之間的一條關係，表裡 Source Scanner 的 stage 卻沒有讀 Workspace configuration。
- **訊息**：`[FAIL] rule 41: every relationship of workspace.dsl between a component and an external input or a record is a read or a write of the read/write table, by a stage the component performs: add the read or the write to the table, or remove the relationship from the model`。

## 42. The Script Can Read the C4 Model

- **規則**：沒有 `--tw` 時，C4 model 是 RSDC 旁邊的 `c4/workspace.dsl`，或 `--c4` 給的檔。
  script 能以 `structurizr` 匯出這個 model。
  model 的 component 在 `source` property 寫出它們的檔。
- **原因**：規則 38 到 41 把 RSDC 與 model 比對。
  script 讀不到 model 時，就不能比對。
- **例外**：沒有。
- **結果**：WARN，script 不檢查需要 model 的規則。
  caller，例如 imp-app，記下 script 沒有比對。
- **對**：RSDC 旁邊有 `c4/workspace.dsl`，它的每個 component 都有 `source` property。
- **錯**：RSDC 沒有 `c4/workspace.dsl`。
- **訊息**：`[WARN] rule 42: no C4 model beside the RSDC - the comparison with c4/workspace.dsl is skipped`。

## 43. Each Line of the Interface Runs Stages of the Dataflow

- **規則**：沒有 `--tw` 時，介面那一節是第 2 章標題為 `CLI` 或 `HTTP API` 的那一節；兩個標題都沒有時是 2.9。
  那一節每一行有 `— runs X`、`— it calculates the results of X` 或 `These stages are X` 的，`X` 寫的是 Dataflow 的 stage，或 `no stage`。
  app 寫 `— runs X`，skill 寫 `— it calculates the results of X`。
  stage 太多、一句寫不下時，下一行寫成 `These stages are X`。
  `X` 可以寫不只一個 stage，中間用 `,`、`and` 或 `or`，每個 stage 名稱都可以加上引號。
  `X` 裡以小寫的字開頭的一段是條件，例如 `when the store does not have the filing`，script 不檢查它。
- **原因**：介面那一節寫出系統的每個 route、每個呼叫或每支程式做哪些 stage。
  stage 在 Dataflow 改了名稱，而介面那一節還是之前的名稱時，讀者找不到那個 stage。
  這一節照標題找，因為照較早的 template 寫的 skill RSDC 把 CLI 放在 2.8。
  規則 29 檢查的是另一個方向：Dataflow 的每個 stage 都有做它的 component。
- **例外**：介面那一節沒有這種行的 RSDC，得到 `[PASS]`。
- **結果**：FAIL。
- **對**：Dataflow 列出 stage Relay 與 Decide，HTTP API 那一節有 `` - `POST /api/convert` — runs Relay and Decide `` 這一行。
  Dataflow 列出 stage Check freshness、Introspect 與 Run a step。
  CLI 那一節有一行以 `— it calculates the results of three stages.` 結尾，下一行是 `These stages are Check freshness, Introspect and Run a step.`
- **錯**：Dataflow 列出 stage Relay 與 Decide，HTTP API 那一節有 `` - `POST /api/convert` — runs Convert `` 這一行。
- **訊息**：`[FAIL] rule 43: each stage that a "runs", "it calculates the results of" or "These stages are" line of the CLI or the HTTP API names is a stage of the Dataflow, or "no stage": give the name of the stage as the Dataflow lists it, or correct the Dataflow`，它下面對每個不是 stage 的名稱給一行 `line N: Convert`。
