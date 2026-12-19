# Task 140 - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷

**Status**：
- 完成——缺陷 1 由 [[Task 217]] 解決；缺陷 2 與缺陷 3 各由 `scan_skill.py` 的一個新欄位與準則的新句子處理；12 行 pairing line 改成以檔名連回。

**Goal**：
- check-skill 的準則處理 run 261118.4 找到的 3 個 checker 缺陷：
  - 缺陷 1：check 4 寫明 `# CONFIGURATION` 裡給值的名稱算不算 term；已由 [[Task 217]] 解決。
  - 缺陷 2：準則 2.4 也判 twin 的 pairing line 與其他連結裡字面的 `skill-groups/...`。
  - 缺陷 3：照決定，加或不加比對 README 的 `─▶` 分支與 check 6 判它所依的檔的準則。
- check-skill 的 SKILL.md、checking-criteria.md、scan_skill.py、README 與 twin 跟著改，檢查都通過。

**Raised**：
- 2026-11-18，做 [[Task 132.9]] 時，`/check-skill gen-skill`（run 261118.4）在報告結尾列出 3 個 checker 缺陷；使用者決定另開 task。

**Depends on**：
- [[Task 132.9]]
- [[Task 217]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.9]] - check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md | 找到這 3 個缺陷。 |
| [[Task 129]] - 修正 check-skill run 261115.7 找到的 3 個 checker 缺陷 | 也修正 check-skill run 找到的 checker 缺陷。 |
| [[Task 138]] - 修正 check-skill run 261118.1 找到的 2 個 checker 缺陷 | 也修正 check-skill run 找到的 checker 缺陷。 |
| [[Task 139]] - check-skill 找出跨 skill 的 term 撞名 | 已完成：check 4 加了準則 4.8，比對 glossary 與 `# CONFIGURATION` 的名稱，但跳過只給路徑或連結的 `# CONFIGURATION` 行；缺陷 1 的決定要和它一致。 |
| [[Task 199]] - 修正共用 script 與檢查程式在 Task 175 試跑找到的問題 | 已完成：`unused_terms` 也列出 `# CONFIGURATION` 定義、其他行都沒用的名稱；缺陷 1 的決定要和它一致。 |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 也修正 check-skill run 找到的 checker 缺陷。 |
| [[Task 217]] - CONFIGURATION 的名字改用檔名：評估後修改 | 已完成：做了缺陷 1 的候選 (d)，解決缺陷 1。 |
| [[Task 184]] - 修正 Task 181 的試跑與 check-skill 找到的既有問題 | 改了 README-tmp.md 的 Tracked Dependencies，是缺陷 3 的例子。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 check-skill 的連結與 Skills Dashboard 的位置；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- [[Task 132.9]] 讓 gen-skill 也寫出 data-types.md 後，以 check-skill run 261118.4 檢查 gen-skill：六項 check 都是 ✅，沒有 finding。
- 報告的結尾另列了 3 個 checker 缺陷：check-skill 該檢查、卻沒有準則去檢查的地方。
  它們不是 gen-skill 的錯，所以不是 entry。
- 缺陷 1，check 4 沒說 `# CONFIGURATION` 裡給值的名稱算不算 term：
  - gen-skill 的 SKILL-tw.md 曾定義 **Types of data** 與 **DFD notation**，但 Step 0 寫路徑，Step 5 寫連結；2026-12-12 這兩個名字已不存在，[[Task 217]] 把它們改成檔名。
  - 同一份清單裡，別的行卻用名稱。
  - check-skill run 261118.3 也遇到 check-skill 自己的 **Types of data**，判定它是 CONFIGURATION 的標籤、不是 glossary term，寫進 check 4 的 notes。
  - 兩次都是 agent 自己判斷，換一個 agent 可能判得不一樣。
  - 2026-12-04 的現況：[[Task 199]] 之後，`unused_terms` 也列出 `# CONFIGURATION` 定義、其他行都沒用的名稱（2026-12-12 在 checking-criteria.md 第 299 行）；[[Task 139]] 的準則 4.8 比對 `# CONFIGURATION` 的名稱，但跳過只給路徑或連結的行（2026-12-12 在第 313 行）。
    這兩條各自對「`# CONFIGURATION` 的名稱算不算 term」做了一部分的決定。
  - 已解決：[[Task 217]] 讓指向單一檔案的名字一律寫檔名；判準 4 寫明檔名就是 term 本身，寫連結或路徑都不算字面值（2026-12-12 在 checking-criteria.md 第 273–274 行）。
- 缺陷 2，twin 的 pairing line 把 `skill-groups/...` 寫成字面的連結：
  - gen-skill 的 SKILL-tw.md 第 7 行連到 `skill-groups/common/skills/gen-skill/SKILL.md`；common 在 workspace 外的 Forge，這個連結會斷。
  - 這不只 gen-skill：2026-12-12 重掃，14 份中文版或 template 有字面的 `](skill-groups/...)` 連結，其中 `SKILL-tmp-tw.md` 第 6 行的 pairing line 就是這樣寫，見「收集的資料」。
  - 準則 2.4 只讀 SKILL.md 的 `literal_group_links`，準則 2.7 又把連結目標排除，所以沒有準則判 twin 的這種連結。
- 缺陷 3，沒有準則比對 README 自己的 `─▶` 分支，與 check 6 判它所依的檔：
  - gen-skill 的 README.md 的 `gen-skill/README.md └─▶`（2026-12-12 在第 260–263 行）只列 DFD.md，沒列 data-types.md；README-tmp.md 的同一行也只列 DFD.md。
  - [[Task 132.9]] 決定 README-tmp.md 不宣告 data-types.md，由 DFD.md 間接追蹤，所以這個例子本身不算錯；缺的是比對的準則。
  - 又一個例子：[[Task 184]] 讓 README-tmp.md 也列 obsidian_link.py 與 save_step.md（2026-12-12 在第 189–191 行），使用者決定不重新記錄既有的 README，所以 gen-skill 的 README 仍只列 DFD.md。

### 白話說明

check-skill（用來檢查別的 skill 寫得對不對的 skill；skill 是給 AI agent 照著做的一份操作說明）有一次檢查 gen-skill 時，在報告最後列出三個它自己的缺陷，也就是該檢查卻沒有規則可依的地方。
第一個是設定區裡給值的名稱算不算專有名詞；[[Task 217]] 讓這些名字一律寫檔名，規則也寫明了，所以已經解決。
第二個是 twin（同一份文件的繁體中文版）裡的連結寫成在 Forge（使用 SkillsGestalt 共用檔的另一個工作區）會斷掉的路徑，卻沒有規則抓它；重掃後有 14 份檔這樣寫，連 template 都是。
第三個是說明文件裡列出的依賴檔，沒有規則去比對它與檢查實際用到的檔；[[Task 184]] 改了 README 的 template 之後，又多了一個例子。
下一步請使用者決定第二、第三個缺陷各自怎麼處理，然後修改 check-skill 的規則與程式。
一句話：把 check-skill 一次檢查中發現的規則漏洞補起來，第一個已經補好，還剩兩個。

## 2. 結論

- check-skill 的 3 個 checker 缺陷都有了準則；每個缺陷的做法見表 1。
  - 缺陷 1 由 [[Task 217]] 解決：`# CONFIGURATION` 的名字寫檔名，判準 4 寫明檔名就是 term 本身。
  - 缺陷 2：準則 2.4 也判 skill directory 下每個 twin 的字面連結；pairing line 照 chinese skill 的規則以檔名連回。
  - 缺陷 3：準則 1.13 也判 SKILL.md 連到、header quote 沒宣告的 skill 外的檔；經由已宣告的檔間接追蹤的不算缺。
- 留下的問題：
  - skill directory 裡還有 14 個不是 pairing line 的字面連結：asd-ste 3 個、compile-skill 1 個、checking-criteria-tw.md 10 個；下次改到那些 skill 時由準則 2.4 報出再修。
  - `rules/md-style-tw.md` 的 2 個字面連結不在任何 skill directory，沒有準則看得到。
  - 缺陷 3 的新句子現在不會在任何 common skill 報出問題：24 個外部檔都經由已宣告的檔追蹤。

**表 1：3 個缺陷的做法**

| 缺陷 | `scan_skill.py` 的欄位 | 準則 | 另外改的 | Commit |
| --- | --- | --- | --- | --- |
| 1：`# CONFIGURATION` 的名字算不算 term | — | 判準 4 | 由 [[Task 217]] 做 | — |
| 2：twin 的字面 `skill-groups/...` 連結 | `twin_literal_group_links` | 2.4 | 11 份 SKILL-tw.md 與 `SKILL-tmp-tw.md` 的 pairing line | b837dd69 |
| 3：README 沒宣告的依賴 | `readme_shape.unlisted_links` | 1.13 | — | 19e76fb5 |

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 這邊有幾個 twin 的 pairing line 把 `skill-groups/...` 寫成字面的連結。
- ✅ chinese skill 寫 pairing line 的規則。

### 收集的資料

- 2026-12-12 重掃：14 份檔、27 行有字面的 `](skill-groups/...)` 連結，見表 2；2026-12-04 是 13 份。
  - pairing line 是這樣寫的：11 份 SKILL-tw.md 與 `templates/SKILL-tmp-tw.md` 第 6 行；新的 SKILL-tw.md 很可能是從 template 帶出來的。
  - 不是 pairing line 的：`asd-ste/SKILL-tw.md` 第 39、223、343 行，`check-skill/references/checking-criteria-tw.md` 的 9 行，`compile-skill/SKILL-tw.md` 第 46 行，`rules/md-style-tw.md` 第 44、207 行。
- chinese skill 的 SKILL.md 第 305 行：frontmatter 下面的 pairing line「以檔名連回 source file」；所以照它的規則，pairing line 應該寫成 `[SKILL.md](SKILL.md)`，這 12 行都不合規則。

**表 2：有字面 `](skill-groups/...)` 連結的檔**

| 檔 | 行 |
| --- | --- |
| `skill-groups/archived/skills/imp-home/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/asd-ste/SKILL-tw.md` | 7、39、223、343 |
| `skill-groups/common/skills/check-md-deps/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/check-rsdc/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/chinese/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/check-skill/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/check-skill/references/checking-criteria-tw.md` | 70、94、99、118、152、198、213、309、381 |
| `skill-groups/common/skills/gen-rsdc-app/SKILL-tw.md` | 14 |
| `skill-groups/common/skills/compile-skill/SKILL-tw.md` | 7、46 |
| `skill-groups/common/skills/gen-skill/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/reduce-md/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/imp-app/SKILL-tw.md` | 16 |
| `skill-groups/common/rules/md-style-tw.md` | 44、207 |
| `skill-groups/common/templates/SKILL-tmp-tw.md` | 6 |

### 要問使用者的問題

- ✅ 缺陷 1：`# CONFIGURATION` 裡給值的名稱算不算 term；[[Task 217]] 做了候選 (d)，已解決。
  候選做法：(a) 不算 term，是給值的標籤，後文寫路徑或連結都可以；(b) 算 term，後文要用名稱；(c) 只在名稱也出現在 glossary 時才算；(d) 名字直接寫檔名，例如 `- **DFD.md** — <路徑>`，後文寫檔名、連結或路徑都指同一個檔，由 [[Task 217]] 評估。
  選的做法要和 `unused_terms` 與準則 4.8 現在的做法一致，或一起改它們。
- ✅ 缺陷 2：只讓準則 2.4 判 twin，還是也改 `SKILL-tmp-tw.md` 與表 2 現有的連結。
- ✅ 缺陷 3：要不要加準則，比對 README 的 `─▶` 分支與 check 6 判它所依的檔；要的話，經由另一份檔間接追蹤時怎麼判。

### 使用者的回答

- 標題照 [[Task 129]] 與 [[Task 138]] 的寫法。
- 範圍：開 task 時只記下 3 個缺陷與候選做法，先不動手。
- Depends on [[Task 132.9]]；132.9 標成完成。
- 先以 `task 140:` commit 開 task，再以 `task 132.9:` commit 結案。
- 更新過時的內容時，使用者都選了建議：Related 加 [[Task 199]] 與 [[Task 207]]，[[Task 139]] 的說明改成它已完成；缺陷 2 的範圍做 Step 2 時再問；行號改成現在的；缺陷 1 的候選做法不變，只註明現況。
- 開始做時問了兩輪 8 題，使用者都選了建議：
  - 缺陷 2：準則 2.4 也讀 skill directory 下的每個 twin；只改 12 行 pairing line 與 template，其他 15 行留給新準則報出；pairing line 直接改這一行，再跑 `check_parity.py`。
  - 缺陷 3：在準則 1.13 加一句，只判 SKILL.md 連到、header quote 沒宣告的 skill 外的檔；經由已宣告的檔間接追蹤的不算缺；既有的 README 下次改到那個 skill 時再補。
  - 驗證：在 `test_scan_skill.py` 加 case，再對 gen-skill 跑 `scan_skill.py` 看新欄位，不跑整個 check-skill。
  - commit：缺陷 2 一個、缺陷 3 一個；做完先回報，結案另外問。
- 第二次更新過時的內容，以 explain-findings 的 review page 問 6 題，使用者都選了建議：
  - 缺陷 1 標成已由 [[Task 217]] 解決；表 2 換成重掃的結果；缺陷 3 加 [[Task 184]] 的例子。
  - Related 加 [[Task 184]]，[[Task 217]] 改成已完成；Status、白話說明與日誌都改，一個 commit；行號改成現在的並註明日期。

## 4. 要做的

- ✅ Step 1 - 缺陷 1：已由 [[Task 217]] 解決：判準 4 寫明 `# CONFIGURATION` 裡是檔名的名字就是 term 本身，不必再改。
- ✅ Step 2 - 缺陷 2：`scan_skill.py` 列出 `twin_literal_group_links`，準則 2.4 判它；12 行 pairing line 與 `SKILL-tmp-tw.md` 改成以檔名連回；`test_scan_skill.py` 加 3 個 case；CHANGES.md 加一則；一個 commit。
- ✅ Step 3 - 缺陷 3：`scan_skill.py` 列出 `readme_shape.unlisted_links`，準則 1.13 加一句：SKILL.md 連到、header quote 沒宣告的 skill 外的檔是 recommendation，經由已宣告的檔間接追蹤的不算；`test_scan_skill.py` 加 2 個 case；CHANGES.md 加一則；一個 commit。
- ✅ Step 4 - check-skill 的 SKILL.md、checking-criteria.md、scan_skill.py、README 與 twin 跟著改，照它的 README 跑檢查。
- ✅ Step 5 - 看這些修改會不會讓 Forge 要做什麼，或讓 Forge 的檢查 FAIL；會的話，在 CHANGES.md 加 entry。

## 5. 驗證

- `test_scan_skill.py` 的新 case 都 PASS；對 gen-skill 跑 `scan_skill.py`，缺陷 2 的 twin 連結與缺陷 3 未宣告的檔都列出來；使用者決定不跑整個 check-skill。
  - 結果：`test_scan_skill.py` 加了 5 個 case，67 個都 PASS；改過的 twin 的 `check_parity.py` 都是 0 failure；`run_skill_checks.py check-skill` 沒有 FAIL。
  - 結果：對 common 的全部 skill 跑 `scan_skill.py`：pairing line 都不再列出，剩 14 個其他的字面連結；SKILL.md 連到的外部檔沒有一個未宣告。
  - 結果：不跑整個 check-skill：使用者決定以上面的檢查代替。
- check-skill 改過的檔，twin 的 `check_parity.py` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

#### 共用工作區時，commit 整份檔會帶走別的 session 的修改

- 做法：
  - `commit_own.py` 以檔為單位 stage；同一個工作區有別的 session 在改同一份檔時，它還沒 commit 的行也會進 commit。
  - commit 前看每份要 commit 的檔的 `git diff`，確認只有自己的行。
  - hook 擋下的差異若不是自己改的，例如少了一個空行，先想到可能是別的 session 正在改，不要只當成格式問題。
- 注意：
  - 兩個 session 改同一個 skill 時，先說好誰先 commit；另一個等 commit 進去再改。
- 來源：
  - [[Task 140]] 改 check-skill 時，[[Task 156]] 的 session 正在同一份 checking-criteria.md 加判準 1.25；第一次 commit 被 twin 檢查擋下，那個 session 來訊息後兩邊確認 commit 裡沒有它的行。

### 適合併進現有 topic

—

### 不算知識

- `scan_skill.py` 兩個新欄位與準則 2.4、1.13 的寫法，見表 1。

## 7. 日誌

### 2026-11-18

#### 當天摘要

- 提出
  - 做 [[Task 132.9]] 時，check-skill run 261118.4 列出 3 個 checker 缺陷；使用者決定另開 task，先只記下缺陷與候選做法。
  - 開 task 之前，分兩輪問了使用者 5 個問題，使用者都照建議選；決定見「規劃」一章的「使用者的回答」。

#### 當天成果

- 狀態：尚未開始——記下了 check-skill run 261118.4 找到的 3 個 checker 缺陷與候選做法，還沒動手。
- 開了本 task，記下 3 個 checker 缺陷與候選做法。

### 2026-11-27

#### 當天摘要

- 收到 [[Task 174]] 的一點
  - checking-criteria.md 104、126、233、236、338 行（準則 1.4、1.15、1.19、4.4、6.5）的例子引用 c4 現在還在的缺陷，例如 `open_viewer.py` 2 行寫 Step 5、c4 的 Open 是 Step 6。
  - [[Task 174]] 第 11.2 項把「c4 的 entry 修好時一起更新例子」交給本 task。

#### 當天成果

- 狀態：尚未開始——記下了 check-skill run 261118.4 找到的 3 個 checker 缺陷與候選做法，還沒動手。

### 2026-12-04

#### 當天摘要

- 更新過時的內容
  - [[Task 139]] 與 [[Task 199]] 之後，準則 4.8 與 `unused_terms` 各自決定了一部分「`# CONFIGURATION` 的名稱算不算 term」：背景與缺陷 1 的問題記下。
  - 兩項要收集的資料都查完：13 份檔有字面的 `](skill-groups/...)` 連結，包括 `SKILL-tmp-tw.md`；chinese skill 要 pairing line 以檔名連回 source。
  - 行號改成當時的；Related 加 [[Task 199]] 與 [[Task 207]]；問了兩輪 6 題，使用者都選了建議。
- 缺陷 1 的候選 (d)
  - 使用者提議 `# CONFIGURATION` 的名字直接寫檔名；記成候選 (d)，開 [[Task 217]] 評估後修改，本 task 的 Step 1 依賴它。

#### 當天成果

- 狀態：尚未開始——記下了 3 個 checker 缺陷、候選做法與當時的現況，兩項要收集的資料都查完，還沒動手。

### 2026-12-12

#### 當天摘要

- 第二次更新過時的內容
  - [[Task 217]] 已完成，解決了缺陷 1；Step 1 打 ✅。
  - 重掃字面的 `](skill-groups/...)` 連結：14 份檔、27 行，表 2 換成新的結果；[[Task 184]] 記成缺陷 3 的又一個例子，加進 Related。
  - 以 explain-findings run 261212.2 的 review page 問 6 題，使用者都選了建議；頁面上把檔數誤寫成 15 份，task 裡寫的是 14 份。
- 開始做：缺陷 2 與缺陷 3
  - 問了兩輪 8 題，都選建議。
  - 缺陷 2：`twin_literal_group_links` 與準則 2.4；11 份 SKILL-tw.md 與 `SKILL-tmp-tw.md` 的 pairing line 改成以檔名連回；commit b837dd69。
  - 第一次 commit 被 hook 擋下：只改連結的 twin 要寫 `No chinese run`；checking-criteria.md 在 `## 2.` 前少了一個空行，補回後 parity PASS。
  - 缺陷 3：`readme_shape.unlisted_links` 與準則 1.13；`test_scan_skill.py` 加 5 個 case，67 個都 PASS；commit 19e76fb5。
- 和 Task 156 的檔案衝突
  - [[Task 156]] 的 session 來訊息：它當時在 checking-criteria.md 有還沒 commit 的判準 1.25，少掉的空行是它的修改造成的。
  - 檢查兩個 commit 都沒有 1.25 的行，回覆它可以繼續改 check-skill。

#### 當天成果

- 狀態：進行中——缺陷 1 已由 [[Task 217]] 解決，缺陷 2 與缺陷 3 都改好了；剩結案。
- commit：6507fbc1、b837dd69、19e76fb5。

### 2026-12-13

#### 當天摘要

- 結案
  - 問了兩輪 6 題，都選建議：結論加表 1，原本的表 1 改成表 2、內容不改；留下的字面連結只寫在結論。
  - 寫一個新 topic，先不寫進 write-topic；驗證寫已做的檢查；dashboard 標成 ✅。

#### 當天成果

- 狀態：完成——缺陷 1 由 [[Task 217]] 解決；缺陷 2 與缺陷 3 各由 `scan_skill.py` 的一個新欄位與準則的新句子處理；12 行 pairing line 改成以檔名連回。
- commit：結案的 commit。
