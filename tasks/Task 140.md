# Task 140 - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷

**Status**：
- 尚未開始——記下了 3 個 checker 缺陷、候選做法與 2026-12-04 的現況，兩項要收集的資料都查完，還沒動手。

**Goal**：
- check-skill 的準則處理 run 261118.4 找到的 3 個 checker 缺陷：
  - 缺陷 1：check 4 寫明 `# CONFIGURATION` 裡給值的名稱算不算 term。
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
| [[Task 217]] - CONFIGURATION 的名字改用檔名：評估後修改 | 評估並做缺陷 1 的候選 (d)。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 check-skill 的連結與 Skills Dashboard 的位置；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- [[Task 132.9]] 讓 gen-skill 也寫出 data-types.md 後，以 check-skill run 261118.4 檢查 gen-skill：六項 check 都是 ✅，沒有 finding。
- 報告的結尾另列了 3 個 checker 缺陷：check-skill 該檢查、卻沒有準則去檢查的地方。
  它們不是 gen-skill 的錯，所以不是 entry。
- 缺陷 1，check 4 沒說 `# CONFIGURATION` 裡給值的名稱算不算 term：
  - gen-skill 的 SKILL-tw.md 定義 **Types of data**（2026-12-04 在第 45 行），但 Step 0 寫路徑，Step 5 寫連結；**DFD notation**（第 44 行）也是這樣。
  - 同一份清單裡，別的行卻用名稱。
  - check-skill run 261118.3 也遇到 check-skill 自己的 **Types of data**，判定它是 CONFIGURATION 的標籤、不是 glossary term，寫進 check 4 的 notes。
  - 兩次都是 agent 自己判斷，換一個 agent 可能判得不一樣。
  - 2026-12-04 的現況：[[Task 199]] 之後，`unused_terms` 也列出 `# CONFIGURATION` 定義、其他行都沒用的名稱（checking-criteria.md 第 270 行）；[[Task 139]] 的準則 4.8 比對 `# CONFIGURATION` 的名稱，但跳過只給路徑或連結的行（第 282–283 行）。
    這兩條各自對「`# CONFIGURATION` 的名稱算不算 term」做了一部分的決定。
- 缺陷 2，twin 的 pairing line 把 `skill-groups/...` 寫成字面的連結：
  - gen-skill 的 SKILL-tw.md 第 7 行連到 `skill-groups/common/skills/gen-skill/SKILL.md`；common 在 workspace 外的 Forge，這個連結會斷。
  - 2026-12-04 查到，這不只 gen-skill：13 份中文版或 template 有字面的 `](skill-groups/...)` 連結，其中 `SKILL-tmp-tw.md` 第 6 行的 pairing line 就是這樣寫，見「收集的資料」。
  - 準則 2.4 只讀 SKILL.md 的 `literal_group_links`，準則 2.7 又把連結目標排除，所以沒有準則判 twin 的這種連結。
- 缺陷 3，沒有準則比對 README 自己的 `─▶` 分支，與 check 6 判它所依的檔：
  - gen-skill 的 README.md 的 `gen-skill/README.md └─▶`（2026-12-04 在第 253–255 行）只列 DFD.md，沒列 data-types.md；README-tmp.md 的同一行也只列 DFD.md。
  - [[Task 132.9]] 決定 README-tmp.md 不宣告 data-types.md，由 DFD.md 間接追蹤，所以這個例子本身不算錯；缺的是比對的準則。

### 白話說明

check-skill（用來檢查別的 skill 寫得對不對的 skill；skill 是給 AI agent 照著做的一份操作說明）有一次檢查 gen-skill 時，在報告最後列出三個它自己的缺陷，也就是該檢查卻沒有規則可依的地方。
第一個是設定區裡給值的名稱算不算專有名詞，現在只能靠 agent 自己判斷，換一次可能判得不一樣。
第二個是 twin（同一份文件的繁體中文版）開頭指回英文版的連結，寫成在 Forge（使用 SkillsGestalt 共用檔的另一個工作區）會斷掉的路徑，卻沒有規則抓它。
第三個是說明文件裡列出的依賴檔，沒有規則去比對它與檢查實際用到的檔。
目前還沒開始，記下了這三個缺陷與候選做法；第二個缺陷查出來比當初以為的普遍，連 template 都這樣寫。
下一步請使用者決定三個缺陷各自怎麼處理，包括第二個要不要連 template 與現有的中文版一起改，然後修改 check-skill 的規則與程式。
一句話：把 check-skill 一次檢查中發現的三個規則漏洞補起來。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 這邊有幾個 twin 的 pairing line 把 `skill-groups/...` 寫成字面的連結。
- ✅ chinese skill 寫 pairing line 的規則。

### 收集的資料

- 13 份檔有字面的 `](skill-groups/...)` 連結，見表 1。
  - pairing line 是這樣寫的：11 份 SKILL-tw.md 與 `templates/SKILL-tmp-tw.md` 第 6 行；新的 SKILL-tw.md 很可能是從 template 帶出來的。
  - 不是 pairing line 的：`asd-ste/SKILL-tw.md` 第 39、223 行，`compile-skill/SKILL-tw.md` 第 46 行，`rules/md-style-tw.md` 第 44、207 行。
- chinese skill 的 SKILL.md 第 305 行：frontmatter 下面的 pairing line「以檔名連回 source file」；所以照它的規則，pairing line 應該寫成 `[SKILL.md](SKILL.md)`，這 12 行都不合規則。

**表 1：有字面 `](skill-groups/...)` 連結的檔**

| 檔 | 行 |
| --- | --- |
| `skill-groups/archived/skills/imp-home/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/asd-ste/SKILL-tw.md` | 7、39、223 |
| `skill-groups/common/skills/check-md-deps/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/check-rsdc/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/chinese/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/check-skill/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/gen-rsdc-app/SKILL-tw.md` | 14 |
| `skill-groups/common/skills/compile-skill/SKILL-tw.md` | 7、46 |
| `skill-groups/common/skills/gen-skill/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/reduce-md/SKILL-tw.md` | 7 |
| `skill-groups/common/skills/imp-app/SKILL-tw.md` | 16 |
| `skill-groups/common/rules/md-style-tw.md` | 44、207 |
| `skill-groups/common/templates/SKILL-tmp-tw.md` | 6 |

### 要問使用者的問題

- ⬜ 缺陷 1：`# CONFIGURATION` 裡給值的名稱算不算 term。
  候選做法：(a) 不算 term，是給值的標籤，後文寫路徑或連結都可以；(b) 算 term，後文要用名稱；(c) 只在名稱也出現在 glossary 時才算；(d) 名字直接寫檔名，例如 `- **DFD.md** — <路徑>`，後文寫檔名、連結或路徑都指同一個檔，由 [[Task 217]] 評估。
  選的做法要和 `unused_terms` 與準則 4.8 現在的做法一致，或一起改它們。
- ⬜ 缺陷 2：只讓準則 2.4 判 twin，還是也改 `SKILL-tmp-tw.md` 與表 1 現有的連結。
- ⬜ 缺陷 3：要不要加準則，比對 README 的 `─▶` 分支與 check 6 判它所依的檔；要的話，經由另一份檔間接追蹤時怎麼判。

### 使用者的回答

- 標題照 [[Task 129]] 與 [[Task 138]] 的寫法。
- 範圍：開 task 時只記下 3 個缺陷與候選做法，先不動手。
- Depends on [[Task 132.9]]；132.9 標成完成。
- 先以 `task 140:` commit 開 task，再以 `task 132.9:` commit 結案。
- 更新過時的內容時，使用者都選了建議：Related 加 [[Task 199]] 與 [[Task 207]]，[[Task 139]] 的說明改成它已完成；缺陷 2 的範圍做 Step 2 時再問；行號改成現在的；缺陷 1 的候選做法不變，只註明現況。

## 4. 要做的

- ⬜ Step 1 - 缺陷 1：等 [[Task 217]] 的評估與修改；決定 `# CONFIGURATION` 裡給值的名稱算不算 term，寫進 checking-criteria.md 的 check 4。
- ⬜ Step 2 - 缺陷 2：讓準則 2.4 也判 twin 的 pairing line 與其他連結裡字面的 `skill-groups/...`，scan_skill.py 跟著列出 twin 的 `literal_group_links`。
  先查這邊有幾個 twin 的 pairing line 是這樣寫的，以及 chinese skill 寫 pairing line 的規則。
- ⬜ Step 3 - 缺陷 3：決定要不要加準則，比對 README 的 `─▶` 分支與 check 6 判它所依的檔；要的話，寫明經由另一份檔間接追蹤時怎麼判。
- ⬜ Step 4 - check-skill 的 SKILL.md、checking-criteria.md、scan_skill.py、README 與 twin 跟著改，照它的 README 跑檢查。
- ⬜ Step 5 - 看這些修改會不會讓 Forge 要做什麼，或讓 Forge 的檢查 FAIL；會的話，在 CHANGES.md 加 entry。

## 5. 驗證

- 以 `/check-skill gen-skill` 再檢查一次：缺陷 1 的判定寫在準則裡，缺陷 2 的 twin 連結被報出來或被準則明確放過，缺陷 3 照決定處理。
- check-skill 改過的檔，twin 的 `check_parity.py` 都是 0 failure。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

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

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 更新過時的內容

- [[Task 139]] 與 [[Task 199]] 之後，準則 4.8 與 `unused_terms` 各自決定了一部分「`# CONFIGURATION` 的名稱算不算 term」：背景與缺陷 1 的問題記下。
- 兩項要收集的資料都查完：13 份檔有字面的 `](skill-groups/...)` 連結，包括 `SKILL-tmp-tw.md`；chinese skill 要 pairing line 以檔名連回 source。
- 行號改成 2026-12-04 的；Related 加 [[Task 199]] 與 [[Task 207]]。
- 問了兩輪 6 題，使用者都選了建議；狀態仍是尚未開始。

#### 缺陷 1 的候選 (d)

- 使用者提議 `# CONFIGURATION` 的名字直接寫檔名；記成候選 (d)，開 [[Task 217]] 評估後修改，本 task 的 Step 1 依賴它。
