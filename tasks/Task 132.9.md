# Task 132.9 - check-skill、gen-skill、imp-home 與 gen-imp-app 跟上 data-types.md

**Status**：
- 完成——四個 skill 都跟上 data-types.md，README-tmp.md 不宣告 data-types.md，check-skill 的 3 個 checker 缺陷移到 [[Task 140]]。

**Goal**：
- check-skill 的 check 6 與 gen-skill 的 Step 5 也讀 data-types.md，twin 跟著改。
- imp-home 與 gen-imp-app 不再說 RSDC 標準用 DFD.md 的畫法，twin 跟著改。
- 每個 skill 照它的 README 改其他檔、跑它列的檢查；check-skill 與 gen-skill 的 `/check-skill` 每項結果都有決定。
- 決定 README-tmp.md 要不要宣告 data-types.md，以及 check-skill run 261118.4 列出的 3 個 checker 缺陷放進哪個 task。

**Raised**：
- 2026-11-17，做 [[Task 132.7]] 重記 README 時讀了 DFD.md 的變更，看到這四個 skill 還沒跟上；使用者決定另開 sub task。

**Depends on**：
- [[Task 132.7]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.4]] - gen-rsdc-app、gen-rsdc-skill 與 imp-app 呼叫 /c4 {app} | 拿掉 gen-rsdc-app、gen-rsdc-skill 與 imp-app 的同一句，兩邊的新說法要一樣。 |
| [[Task 128]] - 修正 check-skill run 261115.4 與沙盒測試找到的 7 個 checker 缺陷 | 修正 check-skill 的 checker 缺陷，也會改 check-skill；改之前看它有沒有正在改同一個檔。 |
| [[Task 140]] - 修正 check-skill run 261118.4 找到的 3 個 checker 缺陷 | 修正這個 task 找到的 3 個 checker 缺陷。 |
| [[Task 135]] - 修正第二次沙盒測試看到的 gen-skill 與 template 問題 | 改了 gen-skill 的 SKILL.md 與 twin，還沒 commit：先等它 commit，或照 [[Task 132.7]] 的做法用 blob staging。 |

## 1. 背景

- [[Task 132.7]] 把三種資料與兩種缺陷的定義搬到 [data-types.md](../skill-groups/common/references/data-types.md)。
  [DFD.md](../skill-groups/common/references/DFD.md) 只留形狀與線，以及 DFD 怎麼呈現三種資料與兩種缺陷；它的 Types of Data 與 What Counts as a Defect 兩節都連到 data-types.md。
- check-skill 的 check 6 以 DFD.md 為準，卻只列 DFD.md：
  - [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 第 259 行說 check 6 以 DFD.md 的資料種類、形狀、線與兩種缺陷為準；第 273 行要每個節點照它的種類畫。
  - 第 291 行說輪流修改的 record 只判斷重跑第一個寫入者的影響；這個問題與它的兩種處理方法，現在只寫在 data-types.md。
  - [check-skill 的 SKILL.md](../skill-groups/common/skills/check-skill/SKILL.md) 第 78 行的 references 與第 190 行要確認存在的檔，都只有 DFD.md。
- gen-skill 的 Step 5 照 DFD.md 畫新 skill 的 Dataflow，要判斷每份資料的種類；[gen-skill 的 SKILL.md](../skill-groups/common/skills/gen-skill/SKILL.md) 第 52、131、294 與 302 行都只寫 DFD.md。
- [imp-home 的 SKILL.md](../skill-groups/archived/skills/imp-home/SKILL.md) 第 122 行與 [gen-imp-app 的 SKILL.md](../skill-groups/archived/skills/gen-imp-app/SKILL.md) 第 113 行寫著「RSDC standard — RSDC-Standard.md, with its diagram notation in DFD.md」，但 RSDC 標準不再用 DFD.md。
  gen-rsdc-app、gen-rsdc-skill 與 imp-app 的同一句由 [[Task 132.4]] 拿掉。
- 開這個 task 時，gen-skill 的 SKILL.md 與 twin 有 [[Task 135]] 還沒 commit 的修改。

## 2. 結論

- imp-home 與 gen-imp-app 已拿掉「, with its diagram notation in DFD.md」，見「收集的資料」的「imp-home 與 gen-imp-app」一節。
- check-skill 的 check 6 以 data-types.md 判資料種類與兩種缺陷、以 DFD.md 判形狀與線，見「收集的資料」的「check-skill」一節；`/check-skill check-skill` 沒有因此而來的 finding。
- gen-skill 的 CONFIGURATION、Step 0 與 Step 5 也寫出 data-types.md，見「收集的資料」的「gen-skill」一節；`/check-skill gen-skill` 六項都是 ✅。
- README-tmp.md 不宣告 data-types.md：README 宣告 DFD.md，DFD.md 宣告 data-types.md，經由 DFD.md 間接追蹤，見「收集的資料」的「README-tmp.md 不加 data-types.md」一節。
- check-skill run 261118.4 找到的 3 個 checker 缺陷移到 [[Task 140]]。
- 使用者的決定見「收集的資料」的「決定」一節。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 決定

- 動手前問了兩輪 6 個問題，使用者都照建議選：
  - check-skill：資料的種類與兩種缺陷以 data-types.md 為準，形狀與線以 DFD.md 為準；SKILL.md 的 CONFIGURATION、Step 0 要確認的檔與 check 6 的輸入表加上 data-types.md，checking-criteria.md 第 269 與 301 行跟著改，twin 跟著改。
  - check-skill 的 README：When the Skill Is Changed 的樹、Dataflow 與 Files Each Step Uses 加上 data-types.md，檔頭引用區宣告它並記下指紋；gen-skill 的 README 照它自己的 When the Skill Is Changed 改。
  - gen-skill：CONFIGURATION、Step 0 的檔案清單、Step 5 前的「Always」清單與 Step 5 畫 Dataflow 的說明四處都加上 data-types.md。
  - imp-home 與 gen-imp-app：和 [[Task 132.4]] 一樣只拿掉後半句。
  - 檢查：README 列的檢查、parity 與 md-style；`/check-skill` 只跑 check-skill 與 gen-skill。
  - 一個 skill 一個 commit，imp-home 與 gen-imp-app 合成一個。

#### imp-home 與 gen-imp-app

- task 記的行號已移動，照文字找到：imp-home 的 SKILL.md 第 123 行、gen-imp-app 的 SKILL.md 第 114 行，拿掉「, with its diagram notation in `{skillGroups.common}\references\DFD.md`」。
- imp-home 的 twin 由 chinese run 261118.20 改（INCREMENTAL），parity 是 0 failure，4 個 WARN 和 HEAD 一樣，verify 通過；gen-imp-app 沒有 twin。
- 兩個 skill 都沒有 README；三個檔的 md-style 不變；只改說法，Forge 不必做什麼，CHANGES.md 不加。

#### check-skill

- SKILL.md：CONFIGURATION 加 **Types of data**、Step 0 要確認的檔加 data-types.md、只讀不寫的檔案清單與 check 6 的輸入表都加上它；checking-criteria.md 第 269 行改成以 data-types.md 判資料種類與兩種缺陷、以 DFD.md 判形狀與線，第 301 行的依據改成 data-types.md。
- README：檔頭引用區宣告 data-types.md 並記下指紋，Dataflow 加 `TYPES` 節點與一條接在最後的黑色箭頭（藍色箭頭的編號不變），圖例、Files Each Step Uses、When the Skill Is Changed 與 Tracked Dependencies 加上它。
- twin 由 chinese run 261118.21 到 261118.23 改，三對檔的 parity 都是 0 failure，WARN 和 HEAD 一樣，verify 通過；md-style 不變。
- `/check-skill check-skill`（run 261118.3，由 subagent 跑 Step 0 到 5）：check 1 到 5 是 ✅，check 6 有 2 個 recommendation，都是 README 圖例原本就有的句子，和這次的改動無關；使用者決定這次一起修：
  - 6.1：checked skill 是由 Step 1 到 Step 4 照找到時的樣子讀取（原本寫到 Step 3）。
  - 6.2：輪流編輯的兩個 record 中，Skills Dashboard 在第一次執行時由 Step 5 建立。
  - 照 check-skill 的 Step 6 改 README 與 twin，parity 是 0 failure，dashboard 的 check-skill 列標成 needs check，run 261118.3 加上 Step 6。
- 只改 check 6 讀的檔與說法，Forge 不必做什麼，CHANGES.md 不加。

#### gen-skill

- 動手時發現第 303 行的「Always」清單，是 README-tmp.md 檔頭引用區要保留的行，而 README-tmp.md 沒有 data-types.md；使用者決定這一處先不加，另記成「要做的」。
- SKILL.md：CONFIGURATION 加 **Types of data**，Step 0 的檔案清單加 data-types.md（Step 5 給 Dataflow 各項資料的種類），Step 5 的 Dataflow 說明改成依 DFD.md 的畫法、每項資料的種類依 data-types.md。
  SKILL.md 是 STE 檔：check_ste.py 的 FAIL 與 WARN 和 HEAD 一樣，只多一條預期中的「link targets the source does not have: data-types.md」。
- README：檔頭引用區宣告 data-types.md 並記下指紋，Dataflow 加 `TYPES` 節點與一條接在最後的黑色箭頭，圖例、Files Each Step Uses 的 Step 0 與 Step 5、When the Skill Is Changed 與 Tracked Dependencies 加上它。
- twin 由 chinese run 261118.24 與 261118.25 改，parity 都是 0 failure、0 個 WARN（和 HEAD 一樣），verify 通過；md-style 不變。
- `/check-skill gen-skill`（run 261118.4，由 subagent 跑 Step 0 到 5）：六項都是 ✅，上次 run 261118.1 的 4 個 recommendation 也都不見了；dashboard 的 gen-skill 列變成 ✅ 0 · 0。
  它另列了 3 個 checker defect，使用者決定記進「要做的」，之後再決定放哪個 task。
- 新 skill 的 Dataflow 照 data-types.md 判種類，Forge 不必做什麼，CHANGES.md 不加。

#### README-tmp.md 不加 data-types.md

- 使用者指出 README 引用 DFD.md，而 DFD.md 引用 data-types.md：DFD.md 的檔頭引用區宣告 `[[data-types]]`，內文有三處說 data-types.md 給出資料種類與缺陷。
- depends_on.py 只追直接依賴，所以 data-types.md 改了，README 記的 DFD.md 仍是 UNCHANGED，被提醒的是 DFD.md；DFD.md 跟著改之後，README 的 DFD.md 才變成 CHANGED。
- 影響 DFD 畫法的改動會經由 DFD.md 傳到 README；只改定義而 DFD.md 不必動時，README 不會被提醒，這個代價使用者接受。
- 決定：README-tmp.md 的檔頭引用區與 `─▶` 分支不加 data-types.md，gen-skill 的「Always」清單也不加。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - check-skill 的 check 6 也讀 data-types.md：SKILL.md 的 references 與要確認存在的檔加上它；checking-criteria.md 第 259 行的資料種類與兩種缺陷改成以 data-types.md 為準，第 291 行也引用它；twin 跟著改。
- ✅ Step 2 - gen-skill 的 Step 5 也讀 data-types.md：決定 SKILL.md 第 52、131、294 與 302 行哪些要加上它，twin 跟著改。
- ✅ Step 3 - imp-home 與 gen-imp-app 拿掉「, with its diagram notation in DFD.md」，和 [[Task 132.4]] 的三個 skill 用一樣的新說法；twin 跟著改。
- ✅ Step 4 - 每個 skill 照它的 README 的「When the Skill Is Changed」改其他檔，再跑它列的檢查；`/check-skill` 只跑 check-skill 與 gen-skill。
- ✅ Step 5 - 看這些修改會不會讓 Forge 要做什麼，或讓 Forge 的檢查 FAIL；會的話，在 CHANGES.md 加 entry（都不會，沒有加）。
- ✅ Step 6 - 決定 README-tmp.md 的檔頭引用區與 `─▶` 分支要不要加上 data-types.md；加的話，gen-skill 第 303 行的「Always」清單也加上它，twin 與宣告這份 template 的 README 跟著改（不加：經由 DFD.md 間接追蹤）。
- ✅ Step 7 - 決定 check-skill 的 3 個 checker defect 放進哪個 task（check-skill run 261118.4 列出；使用者決定新開 [[Task 140]]）：
  - check 4 沒說 `# CONFIGURATION` 裡給值的名稱（例如 **Types of data**、**DFD notation**）算不算 term。
  - twin 的 pairing line 把 `skill-groups/...` 寫成字面的連結，沒有準則判它；common 在 workspace 外的 Forge 會斷。
  - 沒有準則比對 README 自己的 `─▶` 分支，與 check 6 判它所依的檔。

## 5. 驗證

- check-skill 與 gen-skill 的 SKILL.md 都列出 data-types.md，checking-criteria.md 以它為資料種類與兩種缺陷的準則。
- imp-home 與 gen-imp-app 不再說 RSDC 標準用 DFD.md 的畫法。
- check-skill 與 gen-skill 的 `/check-skill` 每項都沒有問題，或對每個結果做出決定（使用者決定 imp-home 與 gen-imp-app 不跑）；twin 的 `check_parity.py` 都是 0 failure。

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
  - 建立 sub task：做 [[Task 132.7]] 重記 README 時讀了 DFD.md 的變更，看到 check-skill 與 gen-skill 只列 DFD.md，imp-home 與 gen-imp-app 還說 RSDC 標準用 DFD.md 的畫法；使用者決定四個 skill 都放進這裡。

#### 當天成果

- 狀態：尚未開始——check-skill 的 check 6 與 gen-skill 的 Step 5 也要讀 data-types.md，imp-home 與 gen-imp-app 要拿掉 RSDC 標準用 DFD.md 畫法的說法。

### 2026-11-18

#### 當天摘要

- imp-home 與 gen-imp-app 跟上
  - 開始：imp-home 與 gen-imp-app 拿掉 RSDC 標準用 DFD.md 畫法的說法；狀態改成進行中。
- check-skill 與 gen-skill 跟上
  - check-skill 與 gen-skill 跟上 data-types.md，兩個 `/check-skill` 都沒有因此而來的 finding；check-skill README 圖例的 2 個 recommendation 一起修；README-tmp.md 與 3 個 checker defect 記成「要做的」。
- README-tmp.md 不宣告 data-types.md
  - 決定 README-tmp.md 不宣告 data-types.md，經由 DFD.md 間接追蹤。
- 結案
  - 完成：3 個 checker 缺陷移到新開的 [[Task 140]]；狀態改成完成。

#### 當天成果

- 狀態：完成——四個 skill 都跟上 data-types.md，README-tmp.md 不宣告 data-types.md，check-skill 的 3 個 checker 缺陷移到 [[Task 140]]。

### 2026-11-27

#### 當天摘要

- 改連結
  - gen-imp-app 的連結改指 `skill-groups/archived/skills/gen-imp-app/`，字句沒有改（[[Task 163]]）。

#### 當天成果

- 狀態：完成——四個 skill 都跟上 data-types.md，README-tmp.md 不宣告 data-types.md，check-skill 的 3 個 checker 缺陷移到 [[Task 140]]。

### 2026-12-01

#### 當天摘要

- 改連結
  - imp-home 的連結改指 `skill-groups/archived/skills/imp-home/`，字句沒有改（[[Task 177]]）。

#### 當天成果

- 狀態：完成——四個 skill 都跟上 data-types.md，README-tmp.md 不宣告 data-types.md，check-skill 的 3 個 checker 缺陷移到 [[Task 140]]。
