# Task 232 - explain-findings 加上選項：把要問使用者的問題做成可回答的 review page

**Status**：
- 完成——explain-findings 能把問題做成可回答的 review page：每題有選項、白話解釋與補充欄，`review_server.js` 存 `answers.json`，Step 4 讀回答；Task 184 第一批 9 題已在頁面上答完。

**Goal**：
- explain-findings 能把 agent 要問使用者的問題做成 review page，使用者在頁面上選，agent 讀回答。
  - 頁面的選擇由本機 server 寫回 Working Dir；server 沒開時，使用者在 chat 說出選擇。

**Raised**：
- 2026-12-10，Task 184 第一批 9 題用臨時寫的 HTML 問；使用者要一個通用的「問題 review page」

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 184]] - 修正 Task 181 的試跑與 check-skill 找到的既有問題 | 它第一批的 9 題是本 task Step 4 的試用題目。 |
| [[Task 151]] - check-skill 的 review page 加「白話解釋」按鈕 | check-skill 的 review page 與 review server 是本 task 的 server 的參考。 |
| [[Task 220]] - 建立 explain-findings skill：把找到的問題白話解釋，附上有格式的原文，產生 HTML | 本 task 在它做的 skill 上加選項與讀回答。 |

## 1. 背景

- Task 184 的第一批 9 題，使用者不用問答框，要 review page；本 session 在 scratchpad 臨時寫了 HTML，使用者選完後複製貼回 chat。
- repo 裡有 review page 的 skill 只有 check-skill、check-rsdc、asd-ste 與 reduce-md，各有自己的 `make_review.py` 與 `review_server.js`，都只放檢查結果，不能放問題。

### 白話說明

agent 動手前要先問使用者好幾題，題目多時用問答框要分好幾輪，也看不到每題的背景。
這個 task 讓已有的 explain-findings skill 也能問問題：agent 把題目與選項寫進它的檔，skill 把它做成網頁，使用者在網頁上一題一題選，選完 agent 直接讀回答。
做好之後，先拿 Task 184 還沒答的 9 題試用。
一句話：讓 explain-findings 把問題變成可勾選的網頁。

## 2. 結論

- explain-findings 的 finding 可以有 `options` 與 `explain`，頁面把它畫成可回答的問題；做法見「2026-12-10」。
  - 不另做 ask-page：逐 step 比較後，只有讀回答與 server 要分兩路，所以合併進 explain-findings。
  - AGENTS-tmp.md 的 Questions 加一句：使用者要 review page 時，用 explain-findings 問。
- 試用 run 261210.1 問了 Task 184 第一批 9 題，使用者都選建議；試用時找到並修好 3 件事，見表 2。
- 留下的問題：沒有。

**表 1：改動與 commit**

| Step | 改動 | Commit |
| --- | --- | --- |
| Step 1 | 刪掉先做的 ask-page；AGENTS-tmp.md 那一句改指 explain-findings | 87fb6ca1、301a88b8 |
| Step 2 | `render_findings.py` 畫選項、`--answers` 讀回答；`review_server.js`（port 8793）存 `answers.json`；test | c3a81827 |
| Step 3 | SKILL.md 加 Step 4 - Read the answers；README.md 與 CHANGES.md | c4162315 |
| Step 3.1 | `explain` 欄位與「白話解釋」按鈕 | 710de569 |
| Step 4、4.1 | 試用 9 題；「尚未儲存」與「存下目前的選擇」按鈕 | 30e76348 |
| Step 4.2 | 拿掉「回答的文字」與「複製」 | fd5d1652 |

**表 2：試用時找到的問題**

| 問題 | 修法 |
| --- | --- |
| 只有 2–3 句的說明，看不懂每題的背景 | 每題加四段的白話解釋，收在按鈕下；有選項的題目一定要寫 |
| 頁面只在改動時存檔；留著預先勾的建議時一次也沒存 | 還沒存時狀態列寫「尚未儲存」，並加存檔按鈕；不把預先勾的當回答 |
| 「回答的文字」與「複製」用不到 | 拿掉；不能存時請使用者在 chat 說出選擇 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 現有的 review page 與 review server 怎麼做。

### 收集的資料

- check-skill 的 `make_review.py` 有 797 行，`review_server.js` 有 286 行：loopback、只用 Node stdlib、`/healthz` 給 pid、`--probe` 問 port 上是不是它、`PUT /<dir>/status` 寫 `review-status.json`。
- 4 個 review server 用 port 8790 到 8792。

### 要問使用者的問題

- ✅ 第一輪 8 題：形式、何時用、存選擇、server、位置、每題內容、task、試用。
- ✅ 第二輪 8 題：名字、step、step file、twin、AGENTS、server 的程式、task 的 step、CHANGES.md。
- ✅ 改成合併的 8 題：ask-page 怎麼處理、task、資料、Step 4、server、頁面、AGENTS、step 與 commit。

### 使用者的回答

- 第一輪：
  - 形式：新的 skill，用 gen-skill 寫。
  - 何時用：使用者要時才用。
  - 存選擇：server 寫回檔，頁面也能複製。
  - server：新開一個，port 8793。
  - 位置：`checkpoints/ask-page/{yymmdd}.{N}/`。
  - 每題內容：現況摘錄、選項（建議在前）與說明、補充欄，再加 file:line 連結、總覽與「全部選建議」。
  - task：開新 task，一步一個 commit。
  - 試用：用 Task 184 第一批 9 題。
- 第二輪：
  - 名字：ask-page。
  - step：3 步——寫 `questions.yaml`；做 `review.html` 並確認 server；使用者說選好了，讀 `answers.json`（沒有就讀貼上的文字），在 chat 列出回答。
  - 輸出：只有 step files，沒有 MD report，沒有 `run step N`。
  - twin：不要。
  - AGENTS：AGENTS-tmp.md 的 Questions 一節加一句。
  - server 的程式：新寫，參考 check-skill 的 review server。
  - task 的 step：4 步，每步完成就 commit，不再問。
  - CHANGES.md：加一則。
- 改成合併（Step 1 之後，使用者問 ask-page 與 explain-findings 是不是同一件事；8 題都選建議）：
  - ask-page 刪掉；`ask_server.js` 搬成 explain-findings 的 `review_server.js`，頁面的部分併進 `render_findings.py`。
  - 繼續用 Task 232，改標題與 step。
  - findings.yaml 的 finding 加選填的 `options`，第一個是建議；`where` 與 `fix` 改成選填。
  - 加 Step 4 - Read the answers：沒有選項就跳過；隔一陣子再回來用 `run step 4` 接續。
  - server 的 port 是 8793，root 是 `checkpoints/explain-findings`。
  - 有選項時頁面多：選項、補充欄、全部選建議、複製文字、總表的「目前選的」。
  - AGENTS-tmp.md 那一句改指 explain-findings。
  - 4 步，每步 commit，中途不問。
- 白話解釋按鈕（試用頁開好後，使用者要每題加一個「白話解釋」按鈕；8 題都選建議）：
  - 新欄位 `explain`，照 check-skill 的四段：這題在問什麼、背景、問題在哪裡、選項表；原本的 `plain` 照舊顯示。
  - 有 `explain` 的 finding 都有按鈕；有選項的 finding 一定要寫。
  - 格式跟 check-skill 一樣：`####` 小標題、表格、清單、code block、粗體與 inline code。
  - 在卡片裡展開，再按收起。
  - Markdown 的轉法 explain-findings 自己寫一份，不動 check-skill。
  - 試用頁的 9 題寫上解釋並重畫。
  - 記成 Task 232 的一個 step，一個 commit。
  - 用使用者的語言。
- 拿掉「回答的文字」與「複製」（使用者說不需要；5 題都選建議）：
  - 頁尾的「存下目前的選擇」按鈕留著。
  - 不能存時，狀態列請使用者在 chat 告訴 agent 選擇，例如「全部建議」或「3 選 B」。
  - SKILL.md 與 README.md 的「貼上頁面的文字」改成「在 chat 說出選擇」。
  - labels 拿掉 `text` 與 `copy`。
  - 記成 Step 4.2，一個 commit。
- 存檔的缺陷（試用時找到；使用者選修法 1）：頁面還沒存時，狀態列寫「尚未儲存」，並加「存下目前的選擇」按鈕；不在打開時自動存預先勾的選項，因為那等於替使用者選。

## 4. 要做的

- ✅ Step 1 - 刪掉 ask-page（87fb6ca1 加的），AGENTS-tmp.md 那一句改指 explain-findings，跑 gen_config.py；Task 232 改標題與 step。
- ✅ Step 2 - `render_findings.py` 與 `render_findings.md` 加選項；`review_server.js` 搬入 explain-findings；`render_findings.py answers` 讀 `answers.json`；寫 test。
- ✅ Step 3 - 改 explain-findings 的 SKILL.md 與 README.md（Step 4 - Read the answers、server）；跑 `run_skill_checks.py` 與 test；加 CHANGES.md 的一則。
- ✅ Step 3.1 - 每個 finding 可加 `explain`，頁面收在「白話解釋」按鈕下；有選項的 finding 必須有；試用頁的 9 題寫上解釋並重畫。
- ✅ Step 4 - 用 Task 184 第一批 9 題試用，使用者在頁面上回答。
- ✅ Step 4.1 - 頁面打開還沒存時，狀態列寫「尚未儲存」，並加「存下目前的選擇」按鈕。
- ✅ Step 4.2 - 頁面拿掉「回答的文字」與「複製」；不能存時請使用者在 chat 說出選擇。

## 5. 驗證

- test 與 `run_skill_checks.py explain-findings` 都 PASS；Task 184 第一批 9 題在頁面上答完，agent 讀得到 `answers.json`。
  - 結果：test 20 個都 PASS；`run_skill_checks.py` 0 FAIL；`--answers` 讀到 9 題都是 A，exit 0。

## 6. 知識

### 適合寫成新 topic

#### 用 review page 問使用者問題

- 定義：
  - agent 要問的題目多時，做成網頁，每題有背景、選項與補充欄，使用者在網頁上選。
- 做法：
  - 每題的第一個選項是建議，頁面打開時預先勾好。
  - 本機 server 只聽 loopback，把選擇存成 Working Dir 裡的一個 JSON 檔，agent 讀這個檔。
  - 每題附一段收起來的白話解釋，分四段：這題在問什麼、背景、問題在哪裡、選項表。
- 注意：
  - 預先勾的建議不等於回答：只有使用者存下或在 chat 說出的才算。
  - 只在改動時存檔，使用者全選建議時就一次也不存；頁面要說「尚未儲存」，並有存檔按鈕。
  - server 沒開時，請使用者在 chat 說出選擇，不必做可複製的文字。
- 來源：
  - [[Task 232]] 的試用 run 261210.1。

### 適合併進現有 topic

—

### 不算知識

- explain-findings 的 server 用 port 8793，Working Dir 是 `checkpoints/explain-findings/{yymmdd}.{N}`。

## 7. 日誌

### 2026-12-10

#### 當天摘要

- 建立與問做法
  - 使用者問有沒有做 review page 的 skill；沒有，使用者要做一個通用的。
  - 用 review page 問了兩輪 16 題，決定做新 skill ask-page。
- Step 1：gen-skill 寫 ask-page
  - gen-skill run 261210.1 寫了 ask-page 的 SKILL.md 與 README.md，script 是 stub；AGENTS-tmp.md 的 Questions 加一句。
- 改成合併進 explain-findings
  - 使用者問 ask-page 與 explain-findings 是不是同一件事；逐 step 比較後，只有讀回答與 server 要分兩路，改建議為合併，8 題都選建議。
  - 新的 Step 1 刪掉 ask-page，AGENTS-tmp.md 那一句改指 explain-findings。
- Step 2 與 Step 3：explain-findings 加上選項
  - `render_findings.py` 畫選項、`--answers` 讀回答；`review_server.js` 在 port 8793 存 `answers.json`；test 17 個都 PASS。
  - SKILL.md 加 Prompt 4、Prompt 5 與 Step 4 - Read the answers；README.md 與 CHANGES.md 跟著改。
- Step 4 開始
  - explain-findings run 261210.1 寫了 Task 184 第一批 9 題，畫好頁面，`review_server.js` 在背景跑。

#### 當天成果

- 狀態：進行中——Step 3 完成：explain-findings 的 SKILL.md 與 README.md 有了問題、server 與 Step 4，CHANGES.md 加了一則；下一步是 Step 4，用 Task 184 第一批 9 題試用。
- commit：ab7e8c0e（開 task）、87fb6ca1（ask-page）、301a88b8（刪 ask-page）、c3a81827（Step 2）、c4162315（Step 3）。

### 2026-12-11

#### 當天摘要

- Step 3.1：白話解釋
  - 使用者要每題加「白話解釋」按鈕；問了 8 題，都選建議。
  - 加了 `explain` 欄位與按鈕；試用頁 9 題寫上四段的解釋；file:line 連結移到標籤下。
- Step 4：試用
  - 使用者說選好了，`answers.json` 卻不在：頁面只在改動時存檔；使用者在 chat 回「全部建議」。
- Step 4.1 與 4.2：存檔與文字框
  - 加「尚未儲存」與「存下目前的選擇」按鈕；按下後 `--answers` 讀到 9 題都是 A。
  - 使用者說不需要「回答的文字」與「複製」，拿掉；不能存時請使用者在 chat 說出選擇。
- 結案
  - 問了 5 題：結論加兩張表、Goal 改成現在的做法、寫一個新 topic 但先不寫進 write-topic、server 留著、試用 run 照慣例不 commit。

#### 當天成果

- 狀態：完成——explain-findings 能把問題做成可回答的 review page：每題有選項、白話解釋與補充欄，`review_server.js` 存 `answers.json`，Step 4 讀回答；Task 184 第一批 9 題已在頁面上答完。
- commit：710de569（Step 3.1）、30e76348（Step 4、4.1）、fd5d1652（Step 4.2），與結案的 commit。
- `review_server.js`（pid 4759）照使用者的選擇留著，給 Task 184 下一批用。

### 2026-12-12

#### 當天摘要

- 改號
  - [[pull-gestalt]] 拿進 `countdell` 的快照 `9bbd4f7`，它也開了 [[Task 230]]（check_tasks 的 rule 10），號碼和本 task 撞號。
  - 本 task 從 Task 230 改成 Task 232：檔名、標題、摘要表、CHANGES.md 與 [[Task 184]] 的連結都改了；commit 訊息的 `task 230:` 不改。
  - 改號前 `m1` 的歷史在 `archive/m1-261212-pull`，上面的 commit hash 在那裡找得到。

#### 當天成果

- 狀態：完成，只有號碼改了。
- commit：`chore pull-gestalt:` 的 commit。
