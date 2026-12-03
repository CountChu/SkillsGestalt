# Task 209 - 修 reduce-md 三個缺陷並放回它誤刪的規則

**Status**：
- 完成——reduce-md 不再刪掉一條規則的所有出處，imp-app 放回 104 行，check-md-deps 放回 8 行，run_skill_checks.py 0 個 FAIL

**Goal**：
- reduce-md 不再刪掉一條規則的所有出處、不再刪 keep 的子項，刪掉編號項後會重新編號。
  - 測試對三個缺陷各有 case，突變抓得到；重播 run 261130.2 會拒絕當時的勾。
- 放回 run 261130.1 與 261130.2 誤刪、使用者選要放回的行。

**Raised**：
- 2026-12-02，Task 197 找到 reduce-md run 261130.2 的三個缺陷，留給 follow-up

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 197]] - 放回 reduce-md 誤刪的 imp-app Step 1 內容 | 它放回了 Step 1 的 7 處，並把三個缺陷與 MUST FOLLOW 的損失留給本 task。 |
| [[Task 182]] - reduce-md skill：逐行標記 md 能不能刪，先用在 imp-app 的 SKILL.md | 它做出 reduce-md 與 run 261130.2；它已完成，所以缺陷記在本 task。 |
| [[Task 177]] - AppDock：把 imp-home 的 seed 做成所有 Forge 共用的 home app | 它的 vibe 先發現 Step 1 跳號；本 task 不改它。 |

## 1. 背景

- 快照 `0e746427` 帶進 reduce-md run 261130.1（check-md-deps 的 SKILL.md）與 261130.2（imp-app 的 SKILL.md）的刪除。
- [[Task 197]] 放回 imp-app Step 1 的 7 處，並找到三個缺陷：
  - (a) 一行 cut-restated 的出處行自己也被刪，規則就從檔裡消失。
  - (b) 勾了清單項的第一行，底下標 keep 的子項也一起刪。
  - (c) 刪掉編號清單的中間項，沒有重新編號。
- 那兩次 run 時 review page 還沒有「勾了會一起刪」的警告與「互為出處」的檢查；run 261130.3 與 261130.4 已經有。

### 白話說明

reduce-md 幫忙刪掉 Markdown 裡重複的句子：它標出「別處已說過」的行，使用者勾選後刪掉。
問題是「別處」那一行也可能被勾掉，或因為它是某一項底下的子項而跟著被刪，結果這條規則兩處都不見。
這個 task 讓工具在刪之前發現這種情形並拒絕，也把以前因此誤刪的規則放回去。
一句話：讓 reduce-md 不再把一條規則的每一處都刪掉，並放回已經誤刪的規則。

## 2. 結論

- Step 1：reduce-md 的三個缺陷已修，測試 13 個 case 全過，三個突變都被抓到。
- 重播 run 261130.2：新程式拒絕當時 14 個帶走 keep 行的勾，並因 37 行出處鏈斷掉而拒絕整個刪除；run 261130.1 拒絕 1 個勾與 1 對互為出處的行。
- Step 2 與 Step 3：照表 1 放回 imp-app 的 104 行與 check-md-deps 的 8 行，twin 用當時的譯文。

**表 1：稽核到的損失與使用者的決定**

| 組 | 行（`0e746427` 之前的檔） | 內容 | 決定 |
| --- | --- | --- | --- |
| G1 | imp-app L44、387–389、502–503、568–569、638–639、704、778、801、859–860 | command 路由：每次 run 只跑一個 step | 放回 |
| G2 | imp-app L227–230、662 | 改動要有同輪寫的 unit test，沒有就記 unproven | 放回 |
| G3 | imp-app L85、231–237、711、739–744 | test 的兩半，UI test 要在瀏覽器驅動 | 放回 |
| G4 | imp-app L244–245、393–394 | 寫與驗分開，結束時說沒觀察到什麼 | 放回 |
| G5 | imp-app L253、676–677 | 除 test 與 start 外都 append lifecycle record | 放回 |
| G6 | imp-app L249、439 | 一次一個 app dir，沒指名就問 | 不放回 |
| G7 | imp-app L164、448–449 | referenced notes | 放回 |
| G8 | imp-app L103、110、154、168、179、273、283、495 | 路徑與說明句 | 放回；L543 照 Task 197 不放 |
| G9 | imp-app L186、194–197、889–891 | doc 先寫目的與代價；placeholder 行與 STE | 放回 |
| G10 | imp-app L218–222 | mountable 的理由 | 放回 |
| G11 | imp-app L587–588、613–617 | Step 2 讀 handoff file 與 Say what comes next | 放回；L617 加條件改寫 |
| G12 | imp-app L417、822–825、830 | deploy 的憑證與 `--force` | 放回 |
| G13 | imp-app L868–871 | code hasher 的 diff 說明 | 放回 |
| G14 | check-md-deps L39、142–147 | It writes nothing，與 script 的 1–5 清單 | 放回 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ reduce-md 的 README.md、SKILL.md、四個 script 與測試。
- ✅ 四次 run 的標記、勾與 `step_4.yaml`：每一行是否因三個缺陷被刪，現在的檔裡還有沒有。

### 收集的資料

- 稽核沿著出處鏈追：同一份檔的出處要有一行留下，出處是別的檔才算還在。
- imp-app 有 88 行因 (a) 或 (b) 被刪，16 行已由 [[Task 197]] 放回，72 行還不在；check-md-deps 3 行；兩份 template 沒有。
- (c) 只有 imp-app Step 1 一處，Task 197 已放回。
- 完整的行列在 session 筆記 `reduce-md-lost-lines.txt`；分組見表 1。

### 要問使用者的問題

- ✅ (a) 怎麼修。
- ✅ (b) 怎麼修。
- ✅ (c) 怎麼修。
- ✅ 放回的範圍。
- ✅ G1 到 G14 各組放不放。
- ✅ 被刪的父項怎麼處理。
- ✅ L543 放不放。
- ✅ L617 怎麼放。
- ✅ 怎麼 commit。
- ✅ 怎麼驗證。
- ✅ 出處鏈只算同一份檔。
- ✅ Forge 怎麼處理。
- ✅ selections 要不要也檢查舊的 run。

### 使用者的回答

- (a)：頁面即時標紅並列在頂端，`apply_cuts.py` 拒絕。
- (b)：底下有 keep 行的第一行不能勾。
- (c)：`apply_cuts.py` 自動重新編號。
- 範圍：先列表，逐組決定；結果見表 1。
- 父項：連父項一起照原文放回。
- L543：維持 Task 197 的決定，不放。
- L617：加條件改寫後放回。
- commit：分三個，reduce-md、imp-app、check-md-deps 各一個，做完就 commit。
- 驗證：加測試與突變，再重播 run 261130.2。
- 出處鏈：只算同一份檔，別的檔算還在；cut-idle 不需要出處。
- Forge：CHANGES.md 加一條。
- selections：要，印出三類。

## 4. 要做的

- ✅ Step 1 - 修 reduce-md：`make_review.py` 加出處鏈、keep 子項的拒絕與 selections 的三類，`apply_cuts.py` 拒絕出處鏈並重新編號，`list_lines.py` 加 `renumber()`；測試加 4 個 case 並做突變；重播 run 261130.2；SKILL.md 與 README.md 照改，twin 經 chinese run 261202.31 與 261202.32；CHANGES.md 加一條；commit。
- ✅ Step 2 - imp-app 的 SKILL.md 照表 1 放回 G1 到 G5 與 G7 到 G13，原文放回原位，父項一起放；L617 加條件改寫；twin 經 chinese run 261202.33；跑 `run_skill_checks.py imp-app`；commit。
- ✅ Step 3 - check-md-deps 的 SKILL.md 放回 G14；twin 經 chinese run 261202.34；跑 `run_skill_checks.py check-md-deps`；commit。

## 5. 驗證

- `test_reduce_md.py` 每個 case 都過，三個突變各被一個 case 抓到。
  ——結果：13 個 case 全過；拿掉出處鏈、拿掉 keep 的拒絕、拿掉重新編號，各讓 1 到 3 個 case 失敗。
- 對 run 261130.2 的資料跑新的 `selections` 與 `apply_cuts.py --dry-run`，當時的刪除被拒絕。
  ——結果：14 個勾被拒，37 行 `rule lost`，`apply_cuts.py` 什麼都不刪；頁面自己的 `lostLines` 也算出 37 行，預設的勾算出 0 行。
- `run_skill_checks.py` 對 reduce-md、imp-app 與 check-md-deps 都沒有 FAIL。
  ——結果：reduce-md 0 failure；imp-app 與 check-md-deps 都 0 failure；imp-app 的 3 個 WARN 是 twin 的 4 個一般用字、README.md 的 3 個既有相依，與 change-tree 在 commit message 以 `No change:` 說明的檔，check-md-deps 的 2 個 WARN 是 README.md 的 3 個既有相依與 change-tree。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- 出處鏈只追同一份檔；出處是別的檔、那個檔也被 reduce-md 刪過時，這次不查。

## 7. 日誌

### 2026-12-02

#### 當天摘要

- 稽核與問題
  - 用 [[Task 197]] 的 follow-up 開本 task；稽核四次 run，問使用者 4 輪共 16 個問題。
- Step 1 修 reduce-md
  - `make_review.py` 的 `refusal()` 讓底下有 keep 行的第一行不能勾，`lost()` 沿出處鏈找出規則會消失的行，`settle()` 讓預設的勾不留下這種行，頁面用 `lostLines()` 即時標紅，`selections` 印出被拒的勾、`rule lost` 與 `renumber`。
  - `apply_cuts.py` 遇到 `rule lost` 就拒絕，刪除之後用 `list_lines.py` 的 `renumber()` 重新編號。
  - 測試從 9 個 case 增為 13 個，範本的 L10 改成 cut-idle，因為 L9 底下有 keep 行就不能勾。
- Step 2 放回 imp-app
  - `SKILL.md` 照 `0e746427` 之前的原文放回 104 行；L617 改寫成「除了使用者同意 commit 的 design pair 之外沒有 commit」。
  - twin 經 chinese run 261202.33，也補回 [[Task 197]] 在 Step 1 結尾漏掉的一個空行。
- Step 3 放回 check-md-deps
  - `SKILL.md` 放回 L39 的「It writes nothing.」與 Step 1 的 script 1 到 5 清單；twin 經 chinese run 261202.34。

#### 當天成果

- 狀態：完成——reduce-md 不再刪掉一條規則的所有出處，imp-app 放回 104 行，check-md-deps 放回 8 行，run_skill_checks.py 0 個 FAIL
- reduce-md 的三個缺陷已修，13 個 case 全過，三個突變都被抓到。
- imp-app 的 `SKILL.md` 多 104 行，check-md-deps 的 `SKILL.md` 多 8 行，twin 同步，`check_parity.py` 與 `diff_md.py --verify` 都 0 個 failure。
