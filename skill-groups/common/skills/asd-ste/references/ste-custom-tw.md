# Project-Approved Words and Rules

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-12`  `d1f4ea9e7cd6`

本專案在 ASD-STE100 Simplified Technical English 的 Issue 9 之外另行核准的詞與寫作規則。
asd-ste skill 使用這些詞，就像使用 [ste-dictionary.json](ste-dictionary.json) 的核准詞一樣；遵守這些規則，就像遵守 [ste-rules.md](ste-rules.md) 的 House Rules 一樣。
`check_ste.py --custom` 會讀取詞的表格，規則表格中標為會檢查的每一條規則，則由 `check_ste.py` 檢查。
每份 STE file 都在它的 header quote 中宣告本檔：`> [[ste-custom]]`，照 [ste-rules.md](ste-rules.md) 的 House Rule 5，再由 `depends_on.py record` 記錄它的指紋。
本檔一改，`depends_on.py check` 就會回報每一份 STE file 為 CHANGED，但不必每改一次就重新檢查一次。
當天最後一次修改之後，從 workspace 根目錄執行一次 [draft.py](../scripts/draft.py) `recheck`，每個 workspace 資料夾各給一個 `--root`，並把它重記的結果單獨 commit。
它以 `draft` command 的 Step 3 的方式重新檢查草稿、以 `check_ste.py --ste` 重新檢查草稿取代過的檔案，在通過的每一份中重記本檔，沒通過的則連同它的 `[FAIL]` 一一列出，交給你修正。
正在處理的那份草稿是例外：立刻以 Step 3 的指令檢查它；本檔在它上次檢查之後改過時，Step 6 與 Step 7 會自己先重跑。

## Words

- 每個詞只在它那一列給出的詞性與詞形中、以它的意思獲得核准。
- `check_ste.py` 把每一個都當成核准詞，並以一行 `[INFO]` 列出檔案用到的每一個，讓審核的人看到每一個 Issue 9 不核准的詞。
- 一個詞只有在使用者決定之後才加進表格，它的 Why 欄寫明何時、為什麼。
- `check_ste.py` 以標題列找到這張表格：標題列的五個儲存格要維持原樣。
  詞性照字典的寫法——`n`、`v`、`adj`、`adv`、`prep`、`conj`、`pron`——以逗號分隔。
  詞形以逗號分隔；沒有詞形時寫 `—`。

| Word | Part of speech | Forms | Meaning | Why |
|---|---|---|---|---|
| current | adj | — | 現在這個時候的，例如「the current date and time」 | 2026-10-12，使用者在以 STE 改寫 report-md-rules.md 時（Task 31 第 2.5 步）核准：Issue 9 沒有收錄這個詞，而「current local date-time」沒有同樣簡短、清楚的 STE 寫法。 |
| now | adv | — | 在這個時候 | 2026-10-12，使用者與 current 一起核准：Issue 9 不核准這個詞，並以 AT THIS TIME 取代。 |
| message | n | — | 程式顯示給人看、告知某種狀況的文字，例如「no error message」 | 2026-10-12，使用者在以 STE 改寫 md-style.md 時（Task 31 第 2.6 步）核准：Issue 9 沒有收錄這個詞，而「and no message tells you」說出了 silently 的意思；report-md-rules-ste.md 原本把它列為 technical word。 |
| translate | v | translates, translated, translating | 把一段文字用另一種語言重新寫出，就像 twin 對它的英文檔所做的 | 2026-10-13，使用者在以 STE 改寫 tw-keep-english.md 時（Task 31 第 3 步）核准：Issue 9 沒有收錄這個詞，而那份檔案講的就是翻譯。 |
| translator | n | — | 翻譯文字的人或 agent | 2026-10-13，使用者與 translate 一起核准：Issue 9 沒有收錄這個詞。 |
| warning | n | — | 檢查針對可能的問題所顯示、不會中止執行的一行，例如一行 `[WARN]` | 2026-10-13，使用者與 translate 一起核准：Issue 9 只把 WARNING 列為 technical noun。 |
| state | n | — | system 的某個部分可能處於的狀況之一，例如 stale 就是一種 state | 2026-10-13，使用者在以 STE 改寫 tw-keep-english.md 時（Task 31 第 3 步）核准：Issue 9 以 CONDITION 取代這個詞，但那份檔案的規則把 type、state、outcome 與 role 當成 system 裡的四種東西。 |
| outcome | n | — | 一次執行或一個 step 交回的結果，例如 verdict 或 handoff | 2026-10-13，使用者與 state 一起核准：Issue 9 沒有收錄這個詞，而 outcome 本身就是 keep-English list 上的詞。 |
| role | n | — | 一個人或一個程式在一次執行中所擔任的 role，例如使用者、agent 或 caller | 2026-10-13，使用者與 state 一起核准：Issue 9 沒有收錄這個詞；DFD-ste.md 與 RSDC-Standard-ste.md 原本把它列為 technical word。 |
| depend | v | depends, depended, depending | 依賴另一份檔案：那份檔案一改，這裡就可能必須跟著改，例如 README 依賴它的檔頭引用區所宣告的每一份檔案 | 2026-10-13，使用者在以 STE 改寫 README-tmp.md 時（Task 31 第 4 步）核准：Issue 9 對這個詞只給了 IF，而檔頭引用區與 depends_on.py 都以它命名。 |
| interact | v | interacts, interacted, interacting | 彼此作用，例如 role 向 system 提供資料、或從 system 讀取資料 | 2026-10-13，使用者在審核 DFD-ste.md 時（Task 32）核准：Issue 9 沒有收錄這個詞，而「does work with the system」說不出「interacts with the system」的意思。 |
| purpose | n | — | 一個東西存在或被做的原因，或拿來做什麼，例如一種資料或一個 step 的 purpose | 2026-10-14，使用者在審核 RSDC-Standard.md 時（Task 32）核准：Issue 9 把這個詞從字表中移除，只把它列為法律與規範類的 technical noun；最接近的核准詞 FUNCTION 說的是一個東西做什麼，不是拿來做什麼。 |
| capability | n | — | 規格要求 system 要能做到的一件事，例如 RSDC-Standard.md 對照表的每一列 | 2026-10-14，使用者與 purpose 一起核准：Issue 9 以 FUNCTION 與 CAN 取代這個詞，但 RSDC-Standard.md 有一條規則名為「Not every control is a capability」，這種粗體標籤要維持原樣，而內文必須用同一個名稱稱呼那件事。 |
| create | v | creates, created, creating | 建立新的檔案、新的目錄或新的資料，例如 skill 建立它的 MD report 檔案 | 2026-10-14，使用者在審核 report-md-rules.md 時（Task 32）核准：Issue 9 以 MAKE 與 CAUSE 取代這個詞，但 report-md-rules.md 的第一節名為「Create MD report file」，這個標題要維持原樣，而內文必須用同一個詞稱呼這個動作。2026-10-18，使用者在審核 scratch-rules.md 時（Task 32.7）加上新的目錄，例如「Create the directory if it is not there」。 |
| rule | n | — | 說明該做什麼、不該做什麼的一條規定，例如 report-yaml-rules.md 的每一項 | 2026-10-16，使用者在審核 report-yaml-rules.md 時（Task 32 第 2.6 步）核准：Issue 9 沒有收錄這個詞，而本專案的每一份 rule doc 都用到它，例如標題「YAML Checkpoint Rules」；原本有 10 份 STE 檔把它列為 technical word。 |
| phrase | n | — | 合在一起使用的一組詞，例如「a word or a phrase」 | 2026-10-16，使用者在審核 tw-keep-english.md 時（Task 32 第 2.3 步）核准：Issue 9 沒有收錄這個詞，而 term 的定義說的是「a word or a phrase」；原本有 2 份 STE 檔把它列為 technical word。 |
| false | adj | — | 不真實或不正確的，例如 false alarm 就是對正確事物發出的警告 | 2026-10-17，使用者在審核 tw-keep-english.md 時（Task 32 第 2.3 步）核准：Issue 9 不核准這個詞，並以 INCORRECT 取代，但原文寫的是「without false alarms」。 |
| false alarm | n | false alarms | 對正確事物發出的警告，例如工具在正確的句子裡找到某個譯法 | 2026-10-17，使用者與 false 一起核准：Issue 9 沒有收錄 alarm，而原文寫的是「without false alarms」。 |
| update | v | updates, updated, updating | 修改檔案或其中的資料，讓它成為最新的狀態，例如 skill 更新它的 MD report 檔案 | 2026-10-18，使用者在審核 report-md-rules.md 時（Task 32.5）核准：Issue 9 沒有收錄這個詞，而 report-md-rules.md 的第二節名為「Update MD report file」，這個標題要維持原樣，而內文必須用同一個詞稱呼這個動作；report-md-rules-ste.md 原本把它列為 technical word。 |
| merge | v | merges, merged, merging | 把新的值併進既有的檔案或群組，沒有改的值照舊，例如 step 把它的群組合併進 YAML checkpoint | 2026-10-18，使用者在審核 report-yaml-rules.md 時（Task 32.6）核准：Issue 9 沒有收錄這個詞，而 report-yaml-rules.md 寫的是「merge/update only the relevant `step_{number}` group」；草稿原本寫的 change 說不出沒有改的值會照舊。 |
| own | adj, pron, v | owns, owned, owning | 屬於前面提到的那一個、不屬於別的，例如「each output has its own path」；當代名詞時，指屬於它的那一個，例如「a path of its own」；當動詞時，指是唯一存放某樣東西、並由它決定那樣東西的地方，例如 standard own 它的規則、template own 形狀 | 2026-10-18，使用者在審核 scratch-rules.md 時（Task 32.7）核准：Issue 9 沒有收錄這個詞，而「has its own path」說出了「has a different path」沒說出的意思：這個路徑只給那一種輸出用。2026-11-15，使用者在審核 check-rsdc 的 SKILL.md 時（Task 119）加入動詞：「It owns the rules」說出規則只在那份檔案裡、而且由那份檔案決定，「The rules are in this file only」沒說出後半。 |
| program | n | — | 電腦執行的一組指令，例如 script 或 `check_ste.py` | 2026-10-18，使用者在審核 skill-writing.md 時（Task 32.8）核准：Issue 9 不核准這個名詞，並以 SEQUENCE 取代，但 sequence 是 step 的順序，不是電腦執行的一組指令，例如「A step that a program can do deterministically runs a script」；原本有 3 份 STE 檔把它列為 technical word。 |
| programming | n | — | 寫程式這件工作，例如「the programming style」 | 2026-10-18，使用者與 program 一起核准：Issue 9 沒有收錄這個詞；RSDC-Standard.md 原本把它列為 technical word。 |
| deterministic | adj | — | 同樣的輸入總是得到同樣的輸出，例如 script 能做的 step | 2026-10-18，使用者在審核 skill-writing.md 時（Task 32.8）核准：Issue 9 沒有收錄這個詞，而 skill-writing.md 寫的是「A step that a program can do deterministically runs a script」；它是 keep-English list 上的 term，tw-keep-english.md 原本把它列為 technical word。 |
| deterministically | adv | — | 以同樣的輸入總是得到同樣輸出的方式 | 2026-10-18，使用者與 deterministic 一起核准：Issue 9 沒有收錄這個詞。 |
| search | v, n | searches, searched, searching | 在檔案或文字中找一個 pattern，就像 `rg` 所做的；當名詞時，指這樣做一次，例如「a verification search」 | 2026-10-18，使用者在審核 tools.md 時（Task 32.9）核准：Issue 9 以 EXAMINE 取代這個詞，但 tools.md 的第一節名為「Search with `rg`」，這個標題要維持原樣，而內文必須用同一個詞稱呼這個動作；tools-ste.md 與 DFD.md 原本把它列為 technical word。 |
| need | v | needs, needed, needing | 處於某樣東西對你是必要的狀況，例如「the range you need」 | 2026-10-18，使用者在審核 tools.md 時（Task 32.9）核准：Issue 9 以 NECESSARY 取代這個詞，但 tools.md 在兩個標題「Pick the flag by what you need to know」與「Read only the range you need」中用到它，這兩個標題要維持原樣，表格的標題列「What you need」也用到它。 |
| exception | n | — | 規則或預設做法不涵蓋的情況，例如「Exception: if rg cannot isolate the one range that you want」 | 2026-10-18，使用者在審核 tools.md 時（Task 32.9）核准：Issue 9 不核准這個詞，也沒有給替代的詞，而 tools.md 的一條規則用「Default:」與「Exception —」開頭兩個項目，草稿保留這一對。 |
| run | v, n | runs, ran, running | 讓程式、script、skill 或 step 做它的工作，例如「When the Skill Runs」；當名詞時，指這樣做一次，例如「each run of the skill」 | 2026-10-18，使用者在審核 README-tmp.md 時（Task 32.10）核准：Issue 9 以 OPERATE 取代這個詞，但 README-tmp.md 有一節名為「When the Skill Runs」，每一份 README 都要維持這個標題原樣，而 STE 檔也用這個名詞稱呼 skill 執行的一次；原本有 10 份 STE 檔與 2 份草稿把它列為 technical word。 |
| prompt | n | — | 使用者給 agent 的文字，例如啟動 skill 的指令與它的輸入，如「Prompt Examples」 | 2026-10-19，使用者在審核 SKILL-tmp.md 時（Task 32.11）核准：Issue 9 只把這個詞列為形容詞，而且不核准，但 SKILL-tmp.md 有一節名為「Prompt Examples」，另有「Prompt 1」到「Prompt 3」三節，每一份 SKILL.md 都要維持這些標題原樣；它是 keep-English list 上的 term，tw-keep-english.md、README-tmp.md 與 SKILL-tmp 的草稿原本把它列為 technical word。 |
| activity | n | — | 系統做的一項工作，例如 RSDC 的 Dataflow 畫出的 activity | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 以 TASK、PROCEDURE 與 WORK 取代，但 RSDC-Standard.md 以 activity 為 Dataflow 的每個 stage 命名。 |
| event | n | — | 發生了、而且程式會回應的事，例如一次點擊 | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 對這個詞只給 IF，而 tw-keep-english.md 以它稱呼 handler 的輸入。 |
| partial | n | — | 存放一次執行輸出的一個章節的檔案，例如 section partial | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 只把這個詞當形容詞，並以 NOT FULLY 取代，但 report-yaml-rules.md 與 tw-keep-english.md 把這種檔案稱為 section partial。 |
| process | n | — | DFD 畫出的一個工作單位，它讀資料也寫資料；不是作業系統的 process | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 以 PROCEDURE 取代，但 DFD.md 以這個詞稱呼圖裡的每個工作單位，每份 RSDC 也一樣。 |
| request | n | — | caller 為一次執行提供的資料，例如 app 的 route 收到的資料 | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 以 TELL 與 WRITE 取代，但 DFD.md 以這個詞稱呼一種資料。 |
| route | n | — | app 的 HTTP API 的一個路徑，app 會回應它，例如 `/healthz` | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 以 ROUTING 取代，而 tw-keep-english.md 把它當成 app 的 term、保留英文。 |
| stage | n | — | RSDC 的 Dataflow 裡的一個 process，以它的 activity 命名 | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 以 STEP 取代，但 RSDC-Standard.md 以這個詞稱呼 Dataflow 的 process，而 step 是程序的一部分。 |
| variable | n | — | 程式或 shell 裡存放一個值的名稱 | 2026-11-02，使用者在處理各 STE 檔的警告時（Task 41.1）核准：Issue 9 只把這個詞當形容詞，並以 CHANGE 取代，而 tw-keep-english.md 把它當 shell 的名詞用。 |
| responsibility | n | responsibilities | 文件或系統的某一部分必須做或存放、而且沒有別的部分做的事，例如 RSDC 四章各自的 responsibility | 2026-11-15，使用者在審核 check-rsdc 的 SKILL.md 時（Task 119）核准：Issue 9 沒有收錄這個詞，而 RSDC-Standard.md 的標題是「The Responsibilities of the Four RSDC Chapters」；FUNCTION 只說一個部分做什麼，沒說它必須做、而且沒有別的部分做。 |
| absolute path | n | absolute paths | 從檔案系統的根開始、而不是從某次執行的目錄開始的路徑 | 2026-11-26，使用者在審核 RSDC-App-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。這六份 RSDC 檔是 app 的 RSDC template、skill system 的 RSDC template，以及本專案的四份 RSDC；使用者把這個詞與它之後的各個詞，從 RSDC-App-tmp.md 的 STE 草稿的 technical word 移進這張表格。 |
| address | n | addresses | server 回應的位置，例如 `127.0.0.1:8080`，或一個頁面的 URL | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| answer | n, v | answers, answered, answering | app 或 server 針對一個 request 送回的資料；當動詞時，指送回這份資料，例如 app 回應一個 route | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| app | n | apps | 人或 agent 透過它的頁面或 route 使用的程式，例如 RSDC 所寫的每一個 app | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| architecture | n | architectures | 系統各部分的結構，以及它們怎麼連接 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| argument | n | arguments | 程式啟動時，command line 交給程式的一個值 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| backtick | n | backticks | 字元 `，Markdown 把它放在一行文字中程式碼的開頭與結尾 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| batch | n | batches | 一個 step 一起處理的一組項目 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| block | n | blocks | 文件當成一個部分顯示的一組行，例如 code block 或 block quote | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔都用到這個名詞。 |
| boundary | n | boundaries | system 的一個部分與不在它裡面的部分之間的界線，例如一個 component 的 boundary | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| bracket | n | brackets | 文字放在它某一部分兩側的字元之一，例如 `[` 與 `]` | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| branch | n | branches | 程式在一個決定之後可以走的路徑之一，例如 `if` 的兩個 branch | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔都用到這個名詞。 |
| call | n, v | calls, called, calling | 讓程式、route 或函式做它的工作、並交回它的結果，例如 caller 呼叫一個 route；當名詞時，指程式這樣做一次 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 TELL，但六份 RSDC 檔都用到它，當成 caller 的動詞。 |
| chapter | n | chapters | 文件的主要部分之一，從一個第 2 層標題開始，例如 RSDC 的四章 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| character | n | characters | 文字中的一個符號，例如 `a`、`7` 或一個空格 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它，STE 草稿也用到它。 |
| check | n, v | checks, checked, checking | 確認一件東西是否正確的檢查，例如 script 的一項檢查；當動詞時，指做這樣的檢查 | 2026-12-13，使用者在 Task 208 核准：Issue 9 對這個動詞給的是 MAKE SURE 與 EXAMINE，但本專案的檢查與 script 的名稱都有這個詞，例如 check_ste.py。 |
| column | n | columns | 表格的直向部分之一，在每一列都有一個儲存格 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| command | n | commands | 人或程式為了啟動程式而輸入的文字，或程式收到的一個指令 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| command line | n | command lines | 在 shell 中啟動一個程式的那一行文字，以及它交給那個程式的值 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| computer | n | computers | 執行程式的機器，例如使用者的電腦 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，六份 RSDC 檔中只有一份用到它，但 app 的 RSDC template 需要它。 |
| configuration | n | — | 告訴程式如何運作的值，例如設定檔裡的值 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| constant | n | constants | 程式碼中有名稱、在程式執行時不會改變的值 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| constraint | n | constraints | 一個值或一個欄位對另一個值或欄位所加的規則 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它。 |
| content | n | contents | 檔案、章節或頁面所存放的文字與資料 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| contract | n | contracts | 程式交給其他程式、而且必須維持不變的名稱或形狀，例如 route 或 code label | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| copy | n, v | copies, copied, copying | 和另一個檔或文字相同的檔或文字；當動詞時，指做出這樣的檔或文字 | 2026-12-13，使用者在 Task 208 核准：Issue 9 對這個動詞給的是 WRITE 與 RECORD，但它們沒有說出新檔和舊檔相同。 |
| dash | n | dashes | 一行中兩個部分之間的字元 — 或 - | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| default | n | defaults | 沒有人、也沒有檔案給出別的值或做法時，程式所用的值或做法 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| defect | n | defects | 文件或程式中不正確的部分，例如檢查找到的 defect | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| design | n | — | system 的各部分如何構成、如何一起運作，例如 RSDC 第 3 章所寫的 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔都用到這個名詞。 |
| diagram | n | diagrams | 畫出 system 各部分以及它們如何相連的圖，例如 DFD | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| directory | n | directories | 檔案系統中存放檔案與其他目錄的位置 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| display | n, v | displays, displayed, displaying | 程式給人看的文字或結果；當動詞時，指顯示這樣的文字或結果 | 2026-12-13，使用者在 Task 208 核准：Issue 9 對這個動詞給的是 SHOW，但各 skill 用這個詞指一個 step 在 chat 裡顯示的東西。 |
| document | n | documents | 人或 agent 會讀的文字檔，例如 RSDC 或 SKILL.md | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| download | v | downloads, downloaded, downloading | 透過網路從 server 取得檔案，例如頁面下載字型 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有一份用到它，STE 草稿也用到它。 |
| dynamic view | n | dynamic views | 畫出 system 各部分彼此傳送資料的先後順序的 C4 圖 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| edit | n, v | edits, edited, editing | 修改檔案的文字；當名詞時，指這樣的一次修改 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| embed | v | embeds, embedded, embedding | 把一個部分，例如一張 view 或一個字型，放進文件或頁面，讓它在那裡顯示 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| environment | n | environments | 程式運作所在的電腦、其他程式與 variable | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| exit status | n | exit statuses | 程式停止時給出的數字，表示程式是否正確完成工作 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| export | n, v | exports, exported, exporting | 把 module 的一個部分交給其他 module，或把程式的資料寫進檔案；當名詞時，指程式匯出的部分或檔案 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| field | n | fields | 一筆資料中有名稱、存放一個值的部分 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| file | n | files | 電腦保存、有名稱的一組資料，例如文件或 script | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔都用到這個名詞。 |
| fingerprint | n | fingerprints | 程式從檔案內容算出的一個短值，內容一改它就跟著改，例如 header quote 所記錄的 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| font | n | fonts | 同一種設計的一組字元，頁面用它來顯示文字 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| format | n | formats | 值或檔案寫出來的形狀，例如日期格式 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| goal | n | goals | system 必須為人達成的結果，例如 RSDC 第 1 章的每一個 goal | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| guard | n | guards | 程式在使用一個輸入之前對它做的檢查，會擋下不正確的值 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔中有五份用到這個名詞。 |
| guideline | n | guidelines | 為一項工作給出好做法的敘述，例如 RSDC 第 4 章的 guideline | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| handler | n | handlers | 程式中接收一個 request 或 event、並為它做工作的部分，例如 server 掛載的 handler | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| identifier | n | identifiers | 程式原始碼中的一個名稱，例如函式或 variable 的名稱 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| import | n, v | imports, imported, importing | 讓一個 module 可以使用另一個 module 的部分；當名詞時，指 module 這樣做一次 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| label | n | labels | 識別一個項目的短文字，例如 code label 或控制項的 label | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔都用到這個名詞。 |
| layout | n | layouts | 頁面或圖中各部分的位置 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| library | n | libraries | 其他程式使用的一組程式碼，例如 app 載入的 library | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| line | n | lines | 檔案中的一行文字，以換行結束 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| link | n, v | links, linked, linking | 文字中指向另一份檔案或另一個頁面的部分，例如 `[[RSDC-Standard]]`；當動詞時，指給出這樣的部分 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 CONNECT 與 ATTACH，但六份 RSDC 檔中有五份用到這個詞。 |
| list | n, v | lists, listed, listing | 依序排列的一組項目，例如 Markdown 清單的項目；當動詞時，指給出這樣一組項目 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 RECORD 與 SHOW，但六份 RSDC 檔都用到這個詞。 |
| load | v | loads, loaded, loading | 把檔案或 module 讀進程式，讓程式可以使用它，例如 app 載入一個 library | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 INSTALL，但六份 RSDC 檔都用到它。 |
| logic | n | — | 程式中做決定的部分，例如設定檔所控制的 logic | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| markup | n | — | 頁面中說明它結構的文字，例如 HTML | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| module | n | modules | 程式碼中的一個檔案，其他檔案可以 import 它 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| mount | n, v | mounts, mounted, mounting | 把 app 掛到 server 的一個路徑下，讓 server 把那個路徑的 request 送給這個 app，例如 server 掛載一個 app；當名詞時，指 server 這樣掛上的路徑與 app | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 INSTALL、ATTACH 與 PUT，但六份 RSDC 檔中有四份用到它。 |
| network | n | networks | 程式彼此傳送資料所經過的連線 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| Node | n | — | Node.js，運作 app 的 server 的 JavaScript runtime | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| noun | n | nouns | 作為人或物的名稱的詞，例如 RSDC 的定義章節所寫的每一個名詞 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| page | n | pages | 人打開一個 URL 時，程式在螢幕上顯示的文件，例如 app 的每一個頁面 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| paragraph | n | paragraphs | 文件中前後各有一個空行的一組行 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| parse | v | parses, parsed, parsing | 讀一段文字，找出它的各部分與結構，例如 server 解析一個 request | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它，STE 草稿也用到它。 |
| path | n | paths | 標出檔案系統中一個位置的各目錄與檔案的名稱，或 URL 中標出一個頁面或 route 的部分 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| plan | n | plans | 寫出要做的工作與順序的文件 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| platform | n | platforms | 程式在上面運作的作業系統 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| print | v | prints, printed, printing | 把文字寫到程式的輸出，例如 script 印出它的結果 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| promise | n | promises | JavaScript 程式中的一種物件，在值可以取得時給出那個值 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它。沒有核准的詞能說出 JavaScript 的 promise 是什麼。 |
| prose | n | — | 文件中段落的文字，不包括表格、程式碼與標題 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| question | n | questions | 人或 agent 必須給出回答的句子，例如 RSDC 的檢查中的每一個問題 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| quote | n | quotes | Markdown 文件中每一行都以 `>` 開頭的區塊，例如 header quote | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而六份 RSDC 檔中有五份用到這個名詞。 |
| require | v | requires, required, requiring | 在 Node 程式中以函式 `require` 載入一個 module，或讓一件事成為必要 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 對這個動詞給的是 NECESSARY，但六份 RSDC 檔中有五份用到它。 |
| retrieval | n | retrievals | 程式從一個來源取得資料的一次，例如一個取資料的 request | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| retry | n | retries | 對沒有成功的 step 再做一次嘗試 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，六份 RSDC 檔中只有一份用到它，但 app 的 RSDC template 需要它。 |
| root | n | roots | 一組目錄或一組 route 開始的目錄或路徑，例如 workspace 的根 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| runtime | n | runtimes | 運作某種語言的程式碼的程式，例如 Node 或 Python | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| screen | n | screens | 電腦上顯示頁面的表面 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| script | n | scripts | runtime 運作的程式碼檔案，例如 `check_ste.py` | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| section | n | sections | 文件中從一個標題開始的部分 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| separator | n | separators | 名稱或一行文字中，兩個部分之間的字元或文字 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它。 |
| serve | v | serves, served, serving | 把頁面、檔案或回應送給要求它的程式，例如 server 提供 app 的頁面 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 不核准這個動詞，也沒有給替代的詞，但六份 RSDC 檔中有四份用到它。 |
| server | n | servers | 透過網路接收 request 並回應它們的程式，例如 app 的 server | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| shortcut | n | shortcuts | 人一起按下、用來代替控制項啟動一項操作的按鍵 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| spawn | v | spawns, spawned, spawning | 從一個程式啟動另一個程式，例如 server 啟動一個 script | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有三份用到它，STE 草稿也用到它。 |
| specification | n | specifications | 說明 system 必須是什麼樣子、如何運作的文件，例如 RSDC | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| style | n | styles | 頁面如何顯示它的各部分，例如文字的顏色與字型，或文字的寫法，例如程式風格 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| table | n | tables | 文件中由列與欄組成的一組資料 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| technology | n | technologies | 人用來建立系統的一組工具或方法 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| term | n | terms | 在一份文件或一個專案中只有一個意思的詞或片語，例如 keep-English list 上的 term | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有五份用到它。 |
| test | n, v | tests, tested, testing | 確認一件東西是否正確運作的程序，例如 test script 的一個案例；當動詞時，指做這樣的程序 | 2026-12-13，使用者在 Task 208 核准：Issue 9 沒有給動詞，只有 TEST (n)，而 "do a test of" 讓每一句指令變長。 |
| text | n | texts | 文件、頁面或值的字與字元 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| token | n | tokens | AI agent 讀寫的文字單位，agent 的一次 run 會計算它 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| twin | n | twins | 與一份英文 Markdown 檔逐行對應、行數相同的繁體中文檔，例如 `-tw.md` 檔 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔中有四份用到它。 |
| user | n | users | 使用 system 的人，或把 request 交給 agent 的人 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| version | n | versions | 檔案或程式的一連串狀態之一，以一個編號或日期識別 | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| workspace | n | workspaces | 專案的根目錄，含有它的設定與檔案 | 2026-11-26，使用者在審核 RSDC-Skill-System-tmp.md 時（Task 161.3）核准：Issue 9 沒有收錄這個詞，而 skill system 的 RSDC template 用到它。 |
| writer | n | writers | 寫出一份資料的 stage、role 或程式，例如 RSDC 的 Dataflow 所寫的每一個 writer | 2026-11-26，使用者與 absolute path 一起核准：Issue 9 沒有收錄這個詞，而六份 RSDC 檔都用到它。 |
| agency | n | agencies | 一起工作的一組 skill 與 agent，連同那些工作的檔案與 wiki | 2026-11-26，使用者在統計各 STE 檔的 technical word 時（Task 161.6）核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份把它列為 technical word。使用者把這個詞與它之後的各個詞移進這張表格：三份以上 STE 檔所列的每個詞，以及 C4 model 與 AI model。有些詞使用者留作 technical word，例如 DFD 形狀的詞。 |
| AI model | n | AI models | 執行一次 run 中一個 step 的 AI 程式，例如 Claude Opus | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而每份 STE 檔都寫這個全名，而不是 `model` 這個字。 |
| analysis | n | analyses | 為了得到一個結果而檢查資料的程序，例如 skill 效率的 analysis | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| C4 model | n | C4 models | 以 C4 方法寫出系統各部分與其連接的檔案，例如 `c4/workspace.dsl`，工具由它畫出圖 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而每份 STE 檔都寫這個全名，而不是 `model` 這個字。 |
| caller | n | callers | 啟動一個系統並提供它輸入的人或系統 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| canonical skill invocation | n | canonical skill invocations | 啟動一個 skill 的文字，採 Step 0 保存的標準形狀，例如 `/check-skill asd-ste 5.6` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| cell | n | cells | 表格中位於某一列、也位於某一欄的部分 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| chat | n | chats | 人與 agent 互相傳送的 message | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| chore | n | chores | 每次某個條件發生時，agent 都必須再做一次的工作 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| citation | n | citations | 指向文件另一部分或指向來源的文字，例如「chapter 3」 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| clock | n | clocks | 電腦中提供日期與時間的部分 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| clone | n | clones | 一台電腦上的 git repository 複本，有它自己的 work branch | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| commit | n, v | commits, committed, committing | git 在 repository 中記錄的一組變更；當動詞時，是把一組變更記錄成一個 commit | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有八份列出它。 |
| data file | n | data files | 保存程式或 step 所用資料的檔案，而不是文件的內文 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| day | n | days | 從一個日期到下一個日期的時間 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| definition | n | definitions | 說明一個字、一個 term 或一個項目意思的文字 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有八份列出它。 |
| design document | n | design documents | 說明一個 app 或一個系統設計的文件，例如 RSDC | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| efficiency | n | — | 一個 skill 做它的工作用了多少時間與多少 token | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| fence | n | fences, fenced | Markdown 中開始或結束一個 code block 的三個 backtick 那一行 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。同一天加上 fenced 這個形式，例如「a fenced code block」，所以 md-style.md 不必把 fence 列為 technical word。 |
| Forge | n | Forges | 以一個工作領域為主題、而不是以 skill 為主題的 agency | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| frontmatter | n | — | Markdown 檔開頭、兩行 `---` 之間的 YAML 區塊 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| Gestalt | n | — | 以 skill 本身為主題的 agency，例如 SkillsGestalt | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| git | n | — | 記錄一個 repository 中檔案各版本的程式 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| glossary | n | glossaries | 一份列出 term 與其意思的清單 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| hash | n | hashes | 一個 commit 的 identifier，由 git 從它的內容算出 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| header | n | headers | 檔案或報告開頭、提供關於它的資料的部分 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| header quote | n | header quotes | 檔案開頭的 block quote，給出它所依循的檔案的連結，以及那些檔案的日期與 fingerprint | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| heading | n | headings | 以 `#` 開頭、給出 Markdown 檔一個 section 名稱的行 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有八份列出它。 |
| hunk | n | hunks | diff 的一部分：一組改過的行，連同它們前後的行 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| inline code | n | — | Markdown 一行中兩個 backtick 之間、顯示為程式碼的文字 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| key | n | keys | 設定檔中一個值的名稱，例如 `config.yaml` 中的 `workBranch` | 2026-11-26，使用者與 agency 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而 21 份 STE 檔中有四份用到這個名詞。 |
| legend | n | legends | 說明圖或表格中每個符號、形狀或圖示代表什麼的文字 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| link target | n | link targets | Markdown 連結所指向的路徑或 URL | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| macOS | n | — | Apple 電腦的作業系統 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| MD report | n | MD reports | skill 寫進 wiki vault 的 Markdown 報告，放在與那個 skill 同名的目錄中 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| metadata | n | — | 提供其他資料相關資訊的資料，例如檔案修改的日期 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| note | n | notes | Obsidian vault 中的一個 Markdown 檔 | 2026-11-26，使用者與 agency 一起核准：Issue 9 只把這個詞列為它不核准的動詞，而 21 份 STE 檔中有四份用到這個名詞。 |
| operating system | n | operating systems | 控制電腦並執行其他程式的程式，例如 macOS 或 Windows | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| pattern | n | patterns | 含有符號、由搜尋工具拿來與檔案文字比對的文字，例如 `*.md` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| placeholder | n | placeholders | 位於 `{` 與 `}` 之間、由人或程式換成一個值的名稱，例如 `{wikiDir}` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| prefix | n | prefixes | 一個字、一個名稱或一行開頭的部分，例如 commit subject 開頭的 `task N: ` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| project | n | projects | 為了一個目的而有的一組工作、檔案與程式，例如這個 repository 或 Azure DevOps 的一個 project | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| query | n | queries | 人或程式向搜尋工具提出的資料請求 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| repository | n | repositories | 由 git 記錄的目錄，連同其中檔案的所有版本 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有九份列出它。 |
| scope | n | scopes | 一個操作或一次搜尋所包含的項目 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| second | n | seconds | 時間單位，一分鐘的 1/60 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| sentence | n | sentences | 以一個結尾標點（例如句號）結束的一組字 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有九份列出它。 |
| session | n | sessions | agent 從開始到停止的這段時間，連同它的 message，例如 Claude Code 的一個 session | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有九份列出它。 |
| shell | n | shells | 讀入人所輸入的命令並執行它們的程式，例如 PowerShell | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| skill | n | skills | `SKILL.md` 檔中一組 agent 照著做某一類工作的指示，連同它的 script 與其他檔案 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有十七份列出它。 |
| spelling | n | spellings | 一個字的字元順序 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| standard | n | standards | 文件或系統必須符合的一組規則或品質，例如 RSDC-Standard.md 所寫的 | 2026-11-26，使用者在再次檢查各 STE 檔的 technical word 時（Task 161.6）核准：Issue 9 只把這個詞核准為形容詞，而 RSDC-Standard.md 用到它的名詞，例如「the standards and the limits of the system」。 |
| status | n | statuses | 一個項目在某個時候的狀況，例如 task 的 ⬜ 或 ✅，或 `git status` 所顯示的內容 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| string | n | strings | 程式當成一個值使用的一串字元 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| subject | n | subjects | agency 或文字所談的項目，或 commit message 的第一行 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| summary | n | summaries | 給出一篇較長文字重點的短文，或每個項目一列的表格，例如 `task-summary.md` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| template | n | templates | 給出另一份檔案形狀的檔案，含有由人或程式替換的 placeholder | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有十一份列出它。 |
| title | n | titles | 文件、task 或 chore 的名稱，如它的第一個 heading 所寫 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有九份列出它。 |
| vault | n | vaults | Obsidian 開啟的目錄，存放一個 wiki 的 note | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有六份列出它。 |
| verdict | n | verdicts | 一項檢查的結果，例如 PASS 或 FAIL | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| wiki | n | wikis | agency 的 Obsidian vault，它的 skill 在其中寫 note 與報告 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| wikilink | n | wikilinks | 指向 wiki 中一個 note 的連結，例如 `[[name]]` | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |
| word | n | words | 位於兩個空格或符號之間的文字單位 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有八份列出它。 |
| workflow | n | workflows | skill 所做的一連串 step，如 `SKILL.md` 的 Workflow section 所寫 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有五份列出它。 |
| working data | n | — | 一次 run 為它後續的 step 寫出的資料：它的 step 檔、data file 與暫存檔 | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有四份列出它。 |
| Working Dir | n | Working Dirs | 一次 run 的目錄，存放那次 run 的所有 working data | 2026-11-26，使用者與 agency 一起核准：Issue 9 沒有收錄這個詞，而 21 份 STE 檔中有三份列出它。 |

## Words Not Approved

- 下表的每個字原本是專案核准字，使用者已把它從 Words 表拿掉。
- `check_ste.py` 不讀這張表，因此會把表中的每個字當成 Issue 9 不核准的字回報。
- 沒有使用者新的決定，不要把這張表的字再加回 Words 表。

| Word | Use instead | Why |
|---|---|---|
| reader | 執行 skill 的 agent 寫 the agent；讀報告的人寫 the user；只有人會讀的文件，讀它的人寫 the person who reads the document；人或 agent 都可能讀的文件，寫 the person or the agent that reads the document；讀資料的程式寫 the program that reads it | 2026-11-15，使用者在審核 check-rsdc 的 SKILL.md 時（Task 119）拿掉：同一份檔案用這個字指執行 skill 的 agent，也指讀報告的使用者，而 RSDC 還有讀文件的人；一個字指三個不同的 role，違反 STE 規則 1.11。用到它的 STE 檔在 Task 123 改寫。2026-11-15，使用者在開始 Task 123 時補上：本專案大部分的文件人或 agent 都可能讀，因此表中也列出 the person or the agent that reads the document。 |

## Rules

- 每一條規則，都是使用者在 Issue 9 的規則與 ste-rules.md 的 House Rules 之外，為本專案加上的寫作規則；草稿要遵守每一條。
- 一條規則只有在使用者決定之後才加進表格，它的 Why 欄寫明何時、為什麼。
- Checked 欄寫出這條規則怎麼檢查：`check_ste.py` 在正文可能違反它的地方發出一行 `[WARN]`，由人逐一讀過再決定；寫 `—` 表示只由審核的人檢查。

| Rule | Example | Checked | Why |
|---|---|---|---|
| 不要用兩個否定表達一個肯定的意思：改寫成肯定句。 | 「Do not write a command incorrectly.」改成「Write each command correctly.」 | `check_ste.py` 發出一行 `[WARN]`「double negative?」：否定詞之後，在同一個子句中接著一個由否定字首加上核准詞所構成的詞 | 2026-10-17，使用者在審核 tw-keep-english.md 時（Task 32 第 2.3 步）決定：Issue 9 沒有關於雙重否定的規則，而兩個否定會讓讀文件的人停下來，才找得到肯定的意思。 |
| 原文替一樣東西取的名稱，例如一條規則的名稱，要照原樣保留，寫在引號裡。 | 「The scripted-versus-not rule of skill-writing.md」寫成「the "scripted-versus-not" rule of skill-writing.md」，不寫成「the rule of skill-writing.md about scripts」。 | — | 2026-10-18，使用者在審核 README-tmp.md 時（Task 32.10）決定：草稿把 scripted-versus-not 規則寫成「the rule of skill-writing.md about scripts」，但 check-skill、gen-skill 與三份 README 都用這個名稱稱呼它，而 STE 規定一樣東西只用一個名稱（規則 1.11）；skill-writing-ste.md 也因同樣的理由把「no forward-reference」寫在引號裡。 |
