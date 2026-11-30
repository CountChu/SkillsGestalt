# Task 182 - reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md

**Status**：
- 完成——reduce-md skill 建好：逐行標記、review page 勾選、刪行並改 twin；check-md-deps 的 `SKILL.md` 從 204 行刪到 169 行，imp-app 的從 966 行刪到 674 行，spike 找到的 L392 矛盾已改；兩次試跑找到的 5 個缺口都在 reduce-md 裡修好。

**Goal**：
- 新的 skill `reduce-md`：`/reduce-md imp-app/SKILL.md` 逐行標記一份 md 能不能刪，開一個 review page 讓使用者勾要刪的行，再刪掉、改 twin、跑檢查，問了再 commit。
  - 參數是 `<skill>/<檔名>`，從 `skillGroups` 解析，也可以是 repository 裡的路徑。
  - 做法照 Spike 261129.7：script 切行並列每行的候選出處，skill 開 subagent 分段逐行標記，結果存成 JSON，review page 讀它。
  - review page 每行給標記、出處與信心；「高」的預設勾，「中」的不勾，「低」的不能刪。
  - 照 gen-skill skill 的 step 建，SKILL pair、README pair 與 script 都有。
- 先用它跑 imp-app 的 `SKILL.md`，整份都看；spike 找到的 L392 與 L242、L761 的矛盾一起改掉。

**Raised**：
- 2026-11-29，Spike 261129.7 試出 subagent 逐行標記並附出處可行，使用者決定開成 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 180]] - 縮短 AGENTS：刪掉別處已說的行 | 同一件事做在 AGENTS 上；兩個 task 的標記與門檻可以一致。 |
| [[Task 158.17]] - 縮短 md：script 已做的規則只留一行 | 它縮了 imp-app 的 5 列規則；本 task 逐行看全檔，會碰到它改過的行。 |
| [[Task 162.1]] - imp-app 拿掉 MD report 之後，實跑 vibe 到 doc 並跑 check-skill | 它實跑 imp-app；本 task 刪掉的行若是 run 需要的，它的實跑會看到。 |

## 1. 背景

- Spike 261129.7 在 imp-app 的 `SKILL.md` 的 `# MUST FOLLOW` 試了兩種方法：
  - 字面相似度：每句與 6 份 rule doc 比字詞重疊，最高 0.55，前幾名多是誤配，找不出重述。
  - 逐行標記：subagent 標 L236 到 L262 的 27 行，可刪 21 行、留 6 行，每行附出處與信心；抽查 3 個說法都對；一行約 20 到 25 秒。
- 標記有 6 種：可刪-重述、可刪-程式保證、可刪-沒用、留-規則、留-原因、留-例子。
- 「可刪-重述」大多重述在同一份 `SKILL.md` 的 Step 裡，不是 rule doc；刪之前要決定規則留在 Step 還是 MUST FOLLOW。
- spike 順便找到的：
  - L392 說 test 不寫進 app dir，L242 與 L761 卻讓 test 往 prompt log 加一筆；該改的是 L392。
  - L250、L251「Never hardcode an app」管的是改 skill 的人，沒有 script 查它，比較該放在 README 的 When the Skill Is Changed。
- 試作的檔在 scratchpad 的 `sp7/`：`dup.py`、`imp-app.tsv` 與 `labels.md`；scratchpad 會被清掉，本 task 要時重做。

## 2. 結論

- reduce-md skill 建好：`list_lines.py` 列行，subagent 分段標記，review page 讓使用者勾，`apply_cuts.py` 刪行，chinese skill 改 twin。
- check-md-deps 的 `SKILL.md` 204 → 169 行；imp-app 的 `SKILL.md` 966 → 674 行，twin 968 → 676 行。
- 標記的時間：2 段約 1.5 分鐘；imp-app 的 12 段一次最多 8 個 subagent，約 10 分鐘標完。
- 兩次試跑找到 5 個缺口，都修好：port 衝突、刪掉還在用的粗體 term 的定義、刪行留下連續空行、互為出處的兩行都被預先勾、item 首行帶走底下的 fix-conflict 行。
- spike 找到的矛盾已改：L392 現在和 L135、L452 一樣，說 test 與 deploy 會寫 prompt log。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ imp-app 的 `SKILL.md` 與 `SKILL-tw.md` 現在的行數，與它指向的 rule doc、script。
- ✅ 每行的候選出處要從哪裡找：同檔的 Step、指向的 rule doc、grep 到的 script。
- ✅ 全檔要分幾段給 subagent，每段多大，才不會漏掉跨段的重述與矛盾。

### 收集的資料

- imp-app 的 `SKILL.md` 有 966 行，`SKILL-tw.md` 有 968 行；twin 有 frontmatter，是一節一節對應，不是逐行。
- 一行約 20 到 25 秒，全檔約 5 到 6 小時的 subagent 時間；分段並行可以縮短。
- 每行的候選出處：同一份檔的 Step 與 terminology、它指向的 rule doc（imp-app 有 `gate.md`、`lifecycle.md`、`save_step.md`、`check_rsdc.md`、`run-data-rules.md`）與 grep 到的 script。
- 現有的 review page 都是同一套，表 1：
  - `make_review.py` 從一份 JSON 做出 Working Dir 裡的 `review.html`，`selections` 讀出使用者的勾選。
  - `review_server.js` 只聽 127.0.0.1，用 Node 的 stdlib，給 Working Dir 的每一頁，並把勾選寫進同一個 Working Dir 的 status 檔；它是那個檔唯一的 writer，下一個 Step 讀它。
- gen-skill 的輸入是 skill 的名字與一句描述，或描述加一個使用的例子；它的 Step 1 問 skill 產出哪些檔。

**表 1：現有的 review page**

| skill | builder | server | port | 勾選存在 |
| --- | --- | --- | --- | --- |
| check-rsdc | `scripts/make_review.py`，637 行 | `scripts/review_server.js`，285 行 | 8791 | `review-status.json` |
| asd-ste | `scripts/make_review.py`，806 行 | `scripts/review_server.js`，288 行 | 8790 | 它自己的 status 檔 |

### 要問使用者的問題

- ✅ 範圍：做出方法，先用在 imp-app 的 `SKILL.md`，其他檔另開。
- ✅ 看哪一部分：整份 `SKILL.md`。
- ✅ task 放在哪裡：獨立的新 task。
- ✅ spike 找到的矛盾：併進本 task。
- ✅ 刪的門檻：只刪「高」，「中」給使用者看。
- ⊘ 列出處的 script 放在哪裡：改成做成 skill，script 放在 skill 的 `scripts/`。
- ✅ reduce-md 與本 task 的關係。
- ✅ page 做什麼。
- ✅ 誰逐行標記。
- ✅ 勾完之後 skill 做什麼。
- ✅ 參數怎麼寫。
- ✅ 怎麼建 skill。
- ⊘ 「中」的行用什麼形式給使用者看：review page 已回答。
- ✅ review page 的 server 怎麼做。
- ✅ 哪些行要標記。
- ✅ 刪的單位。
- ✅ subagent 怎麼分段。
- ✅ subagent 還要找什麼。
- ✅ 每次跑的資料放哪裡。

### 使用者的回答

- 範圍：做出方法，再用在 imp-app 的 `SKILL.md` 一份；其他檔之後另開。
- 整份 `SKILL.md` 都看，MUST FOLLOW 與各 Step 一起，因為重述常在兩邊之間。
- 獨立的新 task，不重開 [[Task 158]]。
- spike 找到的 L392 與 L242、L761 的矛盾，併進本 task，標記時一起找這類矛盾並改掉。
- 只刪信心「高」的，「中」的給使用者看，「低」的不動。
- 列出處的 script 先放 scratchpad，結案時再決定要不要進 repo；後來改成做成 skill，見下面。
- 本 task 改成建 `reduce-md` skill，再用它跑 imp-app 的 `SKILL.md`。
- page 是 review page：每行的標記與出處，可勾選要刪的行；「高」的預設勾，「中」的不勾。
- skill 開 subagent 分段標記，script 先列候選出處。
- 使用者勾好之後：刪掉勾的行、twin 經 chinese skill 改、跑 `run_skill_checks.py`，問了再以 `commit_own.py` commit。
- 參數是 `<skill>/<檔名>`，也可以是 repository 裡的路徑。
- 照 gen-skill skill 的 step 建。
- review server 是 reduce-md 自己的一支 `review_server.js`，port 8792，照 check-rsdc 的寫法。
- 只標文字行與清單行；標題、fence 裡的行、表格、frontmatter 與 header quote 不標，也不能刪。
- 一行一個勾；粗體行被勾時，它的續行一起勾。
- 照 `#`、`##` 標題分段，每段約 120 行，最多 8 個 subagent 並行；每個 subagent 都讀全檔找出處。
- subagent 也找矛盾，標成「改-矛盾」，附兩邊的行號；page 把它列成要改的，不是要刪的。
- Working Dir 是 Checkpoint Dir `checkpoints/reduce-md/{yymmdd}.{N}/`：候選出處、各段的標記 JSON、`review.html` 與勾選的 status 檔都在這裡；run record 由 step saver 寫。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」，再寫之後的 step。
- ✅ Step 2 - 照 gen-skill skill 建 `reduce-md`：SKILL pair、README pair、script 與 review page。
  - script：切行並列候選出處的 `list_lines.py`、從標記 JSON 做 `review.html` 並讀出勾選的 `make_review.py`、`review_server.js`（port 8792）、刪掉勾的行的 `apply_cuts.py`，各附 test。
  - SKILL.md 的 Step：Step 0 解析參數、跑 step saver；Step 1 列行與出處；Step 2 開 subagent 分段標記；Step 3 做 review page、開 server；Step 4 讀勾選、刪行、改 twin、跑檢查、問了再 commit。
  - 檢查：`run_skill_checks.py reduce-md` 0 failure，`lint_skill.py` 0 FAIL，twin 的 `check_parity.py` 0 failure；用 `commit_own.py` commit；結果寫進「7. 日誌」。
- ✅ Step 3 - 用 `/reduce-md imp-app/SKILL.md` 跑一次，使用者在 review page 勾選，刪掉並改 twin，改掉 spike 找到的矛盾。
- ✅ Step 4 - 修 Step 3 找到的 3 個 reduce-md 缺口，再驗證並結案。
  - 互為出處的兩行都被預先勾。
  - fix-conflict 表沒有對不上那行的句子，也沒有改後的句子。
  - 勾了 item 的首行，底下的 fix-conflict 行跟著刪掉。

## 5. 驗證

- `/reduce-md imp-app/SKILL.md` 開出 review page，每一行都有標記、出處與信心；刪掉的都是使用者勾的。
- `run_skill_checks.py reduce-md` 0 failure。
- 刪完之後，`run_skill_checks.py imp-app` 0 failure，twin 的 `check_parity.py` 與 `diff_md.py --verify` 0 failure。
- spike 找到的矛盾已改掉。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 分段標記看不到互為出處的兩行、item 首行會帶走底下的行：這兩點已寫進 reduce-md 的 `make_review.py` 與 SKILL pair，不必另寫 topic。

## 7. 日誌

### 2026-11-29

#### 當天摘要

- 開 task
  - Spike 261129.7 試出逐行標記可行；使用者分兩輪答了 6 題，開成本 task。
- 改成做 reduce-md skill
  - 使用者決定把逐行標記做成 skill：`/reduce-md imp-app/SKILL.md` 開一個 review page；又答了 6 題，Goal、回答與「要做的」照它改。
- Step 1 完成
  - imp-app 的 `SKILL.md` 966 行，全檔約 5 到 6 小時的 subagent 時間；現有 review page 的做法見表 1。
  - 使用者又答了 6 題：server 用 port 8792，只標文字行與清單行，粗體行連續行一起勾，照章節分段最多 8 個並行，也找矛盾，Working Dir 是 Checkpoint Dir。
- Step 2 完成
  - gen-skill run 261129.1 建出 `reduce-md`：SKILL pair、README pair、4 支 script 與 `test_reduce_md.py`，5 個 case 都過。
  - 兩個 twin 由 chinese run 261129.108 與 261129.109 翻好，parity 都是 0 failure；`run_skill_checks.py reduce-md` 0 failure。
  - `locate.py reduce-md` 找得到它，不必跑 `gen_config.py`，所以 Forge 不必做事。

#### 當天成果

- 狀態：進行中——Step 2 完成：reduce-md 建好，4 支 script 的 test 5 個 case 都過；Step 3 在 imp-app 試跑還沒開始。
- reduce-md skill 建好；在 imp-app 的 `SKILL.md` 上，`list_lines.py` 列出 709 行可標的行、12 段。

### 2026-11-30

#### 當天摘要

- 試跑 check-md-deps
  - 使用者決定先用較小、有 twin 的 check-md-deps 的 `SKILL.md` 試跑，run 261130.1：121 行、2 段，約 1.5 分鐘標完。
  - port 8792 已由 check-skill 使用，reduce-md 改用 8793；review page 的行號與出處可點，在視窗底部的面板顯示原文；頁面加上標記與信心的說明。
  - Step 4 刪出兩個問題，使用者答了 4 題：定義還在用的粗體 term 的行是 keep-rule；`apply_cuts.py` 把刪行造成的連續空行併成一個。
  - check-md-deps 的 `SKILL.md` 從 204 行變成 169 行，commit 1d28b7f5 與 c367bdec。
- 試跑 imp-app
  - run 261130.2：709 行、12 段；cut 246、keep 458、fix-conflict 5。
  - 使用者勾了 245 行，分兩輪答了 8 題，取消 14 個勾：12 對互為出處的行各留一行，L725 與 L752 不刪；L392 照 L242 改，L170 加上 C4 草稿的例外，L617 跟著 L613 的 item 刪掉。
  - chinese run 261130.9 改 twin，parity 0 failure；commit 23637a1c。
- 修 3 個缺口
  - 使用者分兩輪答了 6 題：互為出處的兩行只預先勾一行，留 MUST FOLLOW、再是術語、再是前面那行，兩行都勾時標紅並在頂端列出；fix-conflict 表照舊，Step 4 在 chat 處理；底下有 fix-conflict 的 item 首行不能勾，底下的 keep 行列出。
  - `test_reduce_md.py` 加 2 個 case，8 個都過；SKILL pair 與 README pair 一起改，chinese run 261130.10 與 261130.11；commit bad5e4a8。
- 結案
  - 「5. 驗證」4 條都過；imp-app README 的 7 個 dependency 由 subagent 逐一看過都還成立，用 `depends_on.py record` 重記；review server 停掉。

#### 當天成果

- 狀態：完成——reduce-md skill 建好：逐行標記、review page 勾選、刪行並改 twin；check-md-deps 的 `SKILL.md` 從 204 行刪到 169 行，imp-app 的從 966 行刪到 674 行，spike 找到的 L392 矛盾已改；兩次試跑找到的 5 個缺口都在 reduce-md 裡修好。
- check-md-deps 的 `SKILL.md` 204 → 169 行；imp-app 的 `SKILL.md` 966 → 674 行。
- reduce-md 修好 5 個缺口，`test_reduce_md.py` 8 個 case 都過。
