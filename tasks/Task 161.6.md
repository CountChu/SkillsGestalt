# Task 161.6 - 整理各 STE 檔的 Technical words 與 ste-custom

**Status**：
- 完成——ste-custom.md 多 66 個字，21 份 STE 檔的 Technical words 拿掉已核准與沒用到的字，單獨的 model 改成全名；4 份 RSDC 的重記留給 Task 161.5

**Goal**：
- 出現在 3 份以上 STE 檔 `Technical words:` 行、還沒核准的字，照「使用者的回答」收進 ste-custom.md。
- 每一份 STE 檔的 `Technical words:` 行，不再列出 ste-custom.md 已核准的字：
  - `check_ste.py` 對它們不再報「technical words the dictionary approves anyway」的 INFO。
  - 拿掉之後，每一份的 `check_ste.py` 結果不變差。
- 每一份 STE 檔照 ste-custom.md 的說明，以 `draft.py recheck` 重新檢查並重記 ste-custom.md。
- 有中文版的檔，中文版的 `技術用字：` 行跟著改。

**Raised**：
- 2026-11-26，[[Task 161.3]] 的第二次審核之後，使用者決定把 RSDC 常用的約 80 個字收進 ste-custom.md，並另開本 sub task 整理其他 STE 檔。

**Depends on**：
- [[Task 161.3]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 57]] - 擴充 Chore 1：列出已是核准詞的技術用字，並在拼法清單改了之後重查 | 也處理「已是核准詞的技術用字」；本 task 可以順便看它的做法。 |

## 1. 背景

- [[Task 161.3]] 審核 RSDC-App-tmp 的 STE 草稿時，使用者決定：Technical words 中出現在 6 份 RSDC 檔裡 4 份以上的字，以及 12 個動詞（call、download、edit、embed、export、import、load、mount、parse、require、serve、spawn），收進 ste-custom.md 的專案核准字。
- ste-custom.md 一改，記錄它的約 67 份 STE 檔，`depends_on.py check` 都報 CHANGED。
- 不少 STE 檔的 `Technical words:` 行列了這些字，例如 task-rules.md 的 chapter、file、line、path、user；收進 ste-custom.md 之後，`check_ste.py` 會以 INFO 說它們是已核准的字，不必再列。
- 同一個字若在多份 STE 檔的 `Technical words:` 行各列一次，它的意思就分散在多處；收進 ste-custom.md 之後，它只有一個定義。
  所以出現在 3 份以上 STE 檔的字，也收進 ste-custom.md。

## 2. 結論

- ste-custom.md 與中文版多了 66 個專案核准字：21 份 STE 檔中 3 份以上列為 technical word 的 63 個字，加上 C4 model 與 AI model，以及之後補的 standard 名詞；commit 收名詞與動詞，其他只收名詞；fence 多了 fenced 這個形式。
  - 留在各檔 Technical words 的：DFD 形狀的 hexagon、parallelogram、cylinder、blue、black、two-headed arrow、box、external input、one-run data，以及 header note、subsection、technical word、flag。
  - 16 列的 Meaning 改用核准的字；ste-custom.md 仍是之前的 4 個 FAIL。
- 單獨的 model 一律寫成 C4 model 或 AI model：7 份 STE 檔，以及 common 的 skill 照抄 README-tmp.md、SKILL-tmp.md 的句子，共 43 份英文檔、28 份中文版、53 句。
- 21 份 STE 檔的 `Technical words:` 行拿掉已核准與沒用到的字，18 份中文版跟著改；AGENTS.shared.md 以合起來的 AGENTS.md 判斷。
  - Step 4 曾把 standard 與 fence 放回 Technical words，只為了不多 WARN，違反 ste-rules.md 的 House Rule 6；之後照使用者的決定，ste-custom.md 收 standard 的名詞、fence 加 fenced，再從兩份檔拿掉。
  - DFD-tw.md、RSDC-Standard-tw.md、tw-keep-english-tw.md 多列了 12 個 2026-11-02 就收進 ste-custom.md 的字（activity、event、process、request、route、stage、variable），英文版早已拿掉；也拿掉了，現在每份中文版的 `技術用字：` 行與英文版的字相同。
- 記錄 ste-custom.md 的 39 份檔都以 `draft.py recheck` 重記，照 chore [[rerecord-ste-custom]] 補上執行紀錄；task-rules.md 一句 21 個字的指示句照使用者的決定拆成兩句之後才通過。
- 161.6 造成的 CHANGED 都已重記；4 份 RSDC 的重記留給 [[Task 161.5]]，checking-criteria.md 記錄的 README-tmp 是之前就有的 CHANGED。
- 各 skill 的 README 要求的 `/check-skill` 沒有跑：改動只是在 model 前加 AI。
- CHANGES.md 加了一筆 2026-11-26 的條目。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 哪些 STE 檔的 `Technical words:` 行列了 ste-custom.md 已核准的字，各有幾個。
- ✅ 每個字被幾份 STE 檔列出、在各檔用了幾次。
- ✅ 這些檔的中文版。
- ✅ 記錄這些檔的檔：Step 6 查了。
- ✅ 要收的字逐字的詞性與 Forms：Step 1 的審核表寫出來。

### 收集的資料

- 2026-11-26，[[Task 161.3]] 完成之後，掃描 21 份 STE 檔（不含中文版、`tasks/`、`checkpoints/`），`Technical words:` 行共有 446 個不同的字：

**表 1：Technical words 的字的狀態**

| 狀態 | 字數 |
| --- | --- |
| 已在 ste-custom.md | 84 |
| 字典本來就核准 | 13 |
| 字典明列不核准 | 17 |
| 字典沒有 | 332 |

- 被 3 份以上的檔列出的字有 122 個：已核准的 45 個，還沒核准的 77 個（字典沒有的 75 個，加上 note、key）。
- 和 [[Task 161.3]] 完成之前的掃描相比：argument、command、token、workspace 已由 [[Task 161.3]] 收進 ste-custom.md；RSDC-Skill-System-tmp.md 改成 STE 之後，header note、subsection、technical word 到了 3 份。
- 77 個候選字，依列出的檔數分組；10 份以上的字，括號內是列出的檔數與合計使用次數：
  - 10 份以上：skill（17／478）、template（11／140）。
  - 6 到 9 份：model、sentence、title、repository、session、word、commit、definition、heading、flag、summary、vault、header quote、git、shell、canonical skill invocation。
  - 5 份：chore、status、agency、day、header、glossary、cell、wiki、placeholder、workflow、prefix。
  - 4 份：Forge、caller、pattern、scope、inline code、string、chat、legend、working data、data file、note、key、design document、hexagon、parallelogram。
  - 3 份：working dir、MD report、blue、fence、query、verdict、wikilink、spelling、project、citation、black、Gestalt、clone、hash、box、technical word、link target、two-headed arrow、subsection、subject、analysis、operating system、header note、one-run data、clock、external input、second、macOS、cylinder、metadata、frontmatter、hunk、efficiency。
- 照「使用者的回答」，6 個 DFD 的字留在 Technical words，要收進 ste-custom.md 的是 71 個字。
- commit 在 4 處當動詞用，例如 AGENTS.shared.md 的「Do not commit on it.」；clone、hash、query、flag、note、key、prefix 只當名詞用。
- 列了卻沒用到的字：AGENTS.shared.md 的 11 個（chat、clone、git、horizontal rule、message、reply、report、subagent、task、title、word），forge-setup.md 的 quote，check-rsdc/README.md 的 chat。

### 要問使用者的問題

- ✅ 一次改完，或分批改。
- ✅ header note、subsection、technical word 這 3 個新到門檻的字，是否照門檻收。
- ✅ 改完之後要不要 commit 成一個 commit。
- ✅ box、external input、one-run data 這些 DFD 的用詞怎麼處理。
- ✅ flag 與 model 各有兩個意思，怎麼收。
- ✅ 新列怎麼審。

### 使用者的回答

- 範圍：其他 STE 檔的 `Technical words:` 行，另開本 sub task，不在 [[Task 161.3]] 做。
- 2026-11-26，門檻：被 3 份以上 STE 檔列出的字，收進 ste-custom.md。
- 2026-11-26，名稱 git、Forge、Gestalt、macOS、wiki：收進 ste-custom.md。
- 2026-11-26，只用來描述 DFD 圖形的 hexagon、parallelogram、cylinder、blue、black、two-headed arrow：留在各檔的 Technical words。
- 2026-11-26，12 個多字的詞（canonical skill invocation、header quote、inline code、data file、working data、design document、working dir、md report、link target、one-run data、external input、operating system）：收進 ste-custom.md。
- 2026-11-26，commit 收名詞和動詞，那 4 句不改；其他 7 個字只收名詞。
- 2026-11-26，列了卻沒用到的字一併拿掉；AGENTS.shared.md 先確認 `gen_config.py` 怎麼用這一行再拿。
- 2026-11-26，box、external input、one-run data 也只用於 DFD：和 6 個 DFD 的字一起留在各檔的 Technical words。
- 2026-11-26，header note、subsection、technical word：不收，留在各檔的 Technical words。
- 2026-11-26，flag：不收。
  它常用的意思是 DFD 的旗形，命令列選項的意思只有 2 份檔用。
- 2026-11-26，model：不單獨用 model，一律寫全名 C4 model 或 AI model；ste-custom.md 收這兩個全名。
- 2026-11-26，新列先寫成審核表給使用者看，核可之後才改 ste-custom.md 與各檔。
- 2026-11-26，分三個 commit：ste-custom.md 與中文版收字；各 STE 檔與中文版的 Technical words；`draft.py recheck` 的重記。
- 2026-11-26，Step 3 的範圍：README-tmp.md 與 SKILL-tmp.md 的「the time and the model of each step」「adds its time and model」，common 的 skill 照抄的句子也一起改，archived 的 skill 不動；寫法是在 model 前加 AI 或 C4，中文版寫 AI model、C4 model；check-rsdc/README.md 的 mermaid 節點 `MODEL` 不改。

## 4. 要做的

- ✅ Step 1 - 寫 ste-custom.md 新列的審核表：每個要收的字的 Word、Part of speech、Forms、Meaning、Why，給使用者核可。
- ✅ Step 2 - ste-custom.md 與 ste-custom-tw.md 加入核可的列：ste-custom.md 的 `check_ste.py` 不多 FAIL，`check_parity.py` 是 0 failure；commit。
- ✅ Step 3 - 各 STE 檔單獨寫 model 的句子，改用 C4 model 或 AI model，中文版跟著改；照抄 README-tmp.md 與 SKILL-tmp.md 那兩句的 common skill 也改。
- ✅ Step 4 - 21 份 STE 檔的 `Technical words:` 行拿掉已核准的字與沒用到的字，中文版的 `技術用字：` 行跟著改；每份的 `check_ste.py` 不變差，`check_parity.py` 是 0 failure；commit。
- ✅ Step 5 - 照 ste-custom.md 的說明跑 `draft.py recheck`，重記 ste-custom.md；單獨 commit。
- ✅ Step 6 - 查記錄 Step 3、Step 4 改過的檔的檔，`depends_on.py check` 報 CHANGED 的，重記或交給記錄它的 task。

## 5. 驗證

- 每一份改過的 STE 檔，`check_ste.py --ste` 沒有 FAIL，也沒有「approves anyway」的 INFO。
- 中文版的 `check_parity.py` 都是 0 failure。
- 記錄 ste-custom.md 的檔，`depends_on.py check` 都是 UNCHANGED。

## 6. 知識

- `check_ste.py` 把 ste-custom.md 的多字詞整個從句子拿掉再檢查，所以收了 C4 model 與 AI model 之後，單獨的 model 會被報成字典沒有的字。
- `check_ste.py` 把 first 到 tenth 當數字接受，序數的 second 不必收。
- AGENTS.shared.md 的 Technical words 併進 AGENTS-tmp.md 那一行；它是否用到某個字，要看 `gen_agents_md.py --ste` 寫出的 AGENTS.md。
- template 的 header quote 有 `{COMMON_PATH}` 的連結時，`depends_on.py check` 報錯並停下；整批檢查要逐檔跑。
- 字典核准的字拿掉之後，它的 Forms 若不是核准的形式（如 standards、fenced），會多一個 WARN；照 House Rule 6，不可為了停掉警告而列 technical word，要收進 ste-custom.md 或改寫句子。
- 「Technical words 與 ste-custom 是否重複」沒有會擋下的檢查：`check_ste.py` 只對英文版印 INFO，中文版的 `技術用字：` 行沒有任何檢查；Task 57 想做這項核對。
- 改了 ste-custom.md 的那天，要照 chore [[rerecord-ste-custom]] 做：commit 前綴、執行紀錄與「上次執行」。
- 找記錄某份檔的檔時，header quote 有 `[[名稱]]` 與 `[檔名](路徑)` 兩種連結；Step 6 只找了前一種，漏了各 skill 的 README，由 [[Task 168]] 補上重記。

## 7. 日誌

### 2026-11-26

#### 當天摘要

- 提出
  - [[Task 161.3]] 的第二次審核之後，使用者決定把 RSDC 常用的字收進 ste-custom.md，其他 STE 檔的整理另開本 sub task。
- 統計與問使用者
  - 統計 21 份 STE 檔 `Technical words:` 行的 446 個字；使用者把門檻定在 3 份，並決定名稱、DFD 的字、多字詞、flag 與 model 的處理。
  - [[Task 161.3]] 完成之後重新統計；範圍多了收字，標題改為「整理各 STE 檔的 Technical words 與 ste-custom」。
- 收字（Step 1、2）
  - 使用者核可 65 列的審核表；ste-custom.md 與中文版收了 65 個字，16 列的 Meaning 改用核准的字。
- 改寫與整理（Step 3、4）
  - 53 句單獨的 model 改成 C4 model 或 AI model，common 的 skill 照抄的句子也改。
  - 21 份 STE 檔與 18 份中文版的 Technical words 拿掉已核准與沒用到的字；standard 與 fence 放回；兩份 RSDC template 重記 RSDC-Standard.md 與 data-types.md。
- 重記（Step 5、6）
  - `draft.py recheck` 重記 39 份檔；task-rules.md 的長句拆成兩句。
  - 161.6 造成的 CHANGED 都已重記，4 份 RSDC 留給 [[Task 161.5]]；CHANGES.md 加一筆。
- 補做
  - 查出 Technical words 與 ste-custom.md 仍重複 14 處，以及 Step 5 沒照 chore rerecord-ste-custom 做。
  - ste-custom.md 收 standard 的名詞、fence 加 fenced；md-style.md、RSDC-Standard.md 拿掉 fence、standard；3 份中文版拿掉多列的 12 個字。
  - 再跑一次 recheck，39 份重記；RSDC template 與 check-rsdc 的 README 重記 RSDC-Standard.md 與 md-style.md；chore 摘要表補上執行紀錄。

#### 當天成果

- 狀態：完成——ste-custom.md 多 66 個字，21 份 STE 檔的 Technical words 拿掉已核准與沒用到的字，單獨的 model 改成全名；4 份 RSDC 的重記留給 Task 161.5
- 結果見「2. 結論」。
- 這天的 commit 只在本機的 repository。

### 2026-11-27

#### 當天摘要

- 改格式
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。
  - 表格從清單的縮排移到左邊界（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——ste-custom.md 多 66 個字，21 份 STE 檔的 Technical words 拿掉已核准與沒用到的字，單獨的 model 改成全名；4 份 RSDC 的重記留給 Task 161.5
