# Task 143 - 決定 skill README 的 Dataflow 怎麼寫，並檢查 README-tmp

**Status**：
- 完成——README 的 Dataflow 繼續用 DFD；DFD.md 加上雙邊框，README-tmp 的 Dataflow 照 DFD.md 與 data-types.md 修正

**Goal**：
- 決定 skill README 的 Dataflow 繼續用 DFD，或改用讀寫表、C4 圖，並讓 README-tmp 的 Dataflow 一節符合這個決定。

**Raised**：
- 2026-11-18，[[Task 132]] 結案時，「要做的」還有這一項沒做；使用者決定另開 task 接手。

**Depends on**：
- [[Task 132]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132]] - RSDC 用 C4 圖與讀寫表取代 DFD，c4 改成只讀 app | 定了 RSDC 的新格式；這個 task 只看 skill 的 README。 |
| [[Task 65]] - 檢查 README-tmp 的 Dataflow | 已取消，它的檢查併入本 task。 |
| [[Task 32.10]] - README-tmp | 把 README-tmp 換成 STE 版；已完成。 |
| [[Task 132.7]] - RSDC 的 Dataflow 不再引用 DFD | 把三種資料與兩種缺陷搬到 data-types.md。 |
| [[Task 61]] - 規則只寫一次：找出定規則的 md 之間重複的規則 | 規則只寫一次；它的第 4 組是 checking-criteria 重述 README-tmp「只畫執行時讀寫的資料」這一句。 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 其餘 skill 改成新格式時照 README-tmp 寫 README，Dataflow 也照它畫。 |

## 1. 背景

- [[Task 132]] 讓 RSDC 改用 C4 圖與讀寫表取代 DFD；第 2 章的 Dataflow 改成讀寫表，第 3 章用 Containers、Components 與 dynamic view。
- skill 的 README 仍照 [DFD.md](../skill-groups/common/references/DFD.md) 畫 `## Dataflow`：會執行系統程式的 step 畫成雙框，圖例引用 RSDC 的 Dataflow 交代框裡的事。
  Task 132 開始時，有 7 個 skill 的 README 用 DFD：asd-ste、c4、check-rsdc、check-skill、clean-checkpoints、compile-skill、gen-skill。
- Task 132 的「過程」記下：README 的 Dataflow 與 RSDC 的 Dataflow 同名，讀者才看得出這是同一件事的外層與內層。
- [README-tmp.md](../skill-groups/common/templates/README-tmp.md) 是每個 skill 的 `README.md` 的 template，gen-skill 照它寫出每個新 skill 的 Dataflow；2026-11-18，common 有 19 個 skill 的 README 有 `## Dataflow`，都照它畫，所以 template 的落差會帶到這些 README。
- 2026-11-18，使用者決定把 [[Task 65]]（檢查 README-tmp 的 Dataflow）併入本 task：兩者改的是同一節，而本 task 不論怎麼決定，最後都要改 README-tmp。

## 2. 結論

- skill README 的 Dataflow 繼續用 DFD，不改用讀寫表或 C4 圖，見「3. 規劃」的「使用者的回答」。
- 雙邊框加進 DFD.md 的形狀與 README-tmp 的圖例；判準 6.2 與 gen-rsdc-skill 跟著改。
- README-tmp 的 Dataflow 照 DFD.md 與 data-types.md 檢查，三個發現照使用者的決定改，見日誌的表 1。
- 照 README-tmp 舊說法寫的 15 份 skill README，缺陷的說法跟著改成「a record with more than one writer」。
- [[Task 65]] 的 README-tmp 檢查併入本 task，見日誌第一天的「當天成果」。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 用 DFD 畫 Dataflow 的 README 與 SKILL.md。
- ✅ README-tmp.md 的寫法。
- ✅ 依賴 DFD.md 的檔：check-skill 的判準 6、gen-skill 等。

### 收集的資料

- 用 DFD 畫 Dataflow 的有 23 份：19 個 skill 的 README 的 `## Dataflow`，以及 4 個沒有 README 的 skill 的 SKILL.md 的 `# Dataflow`（check-md-deps、chinese、gen-rsdc-app、gen-rsdc-skill）。
- 每份 50–170 行；畫的是一次 run 的各 step 讀寫哪些資料（step file、MD report、輸入），不是系統的架構。
  最大的是 check-rsdc（169 行）、asd-ste（159 行）、check-skill（115 行）、c4（104 行）。
- 雙邊框只出現在 compile-skill 的 README 與 gen-rsdc-skill 的 SKILL.md。
- check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 判準 6 全篇照 DFD.md 與 data-types.md 檢查 Dataflow；README-tmp、gen-skill、gen-rsdc-skill、gen-rsdc-app、gen-imp-app、imp-app、chinese、asd-ste 與 check-md-deps 也引用 DFD.md。

### 要問使用者的問題

- ✅ README 的 Dataflow 繼續用 DFD，或改用讀寫表、C4 圖。
- ✅ 看 skill README 的 Dataflow 時，是否也覺得太複雜、看不懂。
- ✅ 雙邊框要不要加進 DFD.md 與 README-tmp 的圖例。
- ✅ 大的圖要不要在本 task 處理。
- ✅ Step 1 與 Step 2 的順序：先加雙邊框，或 Step 1 先不查雙邊框。
- ✅ Step 1 的發現記在哪裡、用什麼格式，例如日誌裡一張行號、依據、建議與決定的表。
- ✅ 「照 asd-ste 的規則改」是執行 asd-ste skill，或只改英文並以 check_ste.py 比對 HEAD。
- ✅ 記錄 README-tmp.md 的檔，大約每個 skill 的 README，是否都要重記。
- ✅ 雙邊框寫進 DFD.md 的哪一節，名稱、mermaid 寫法 `[["…"]]` 與用的時機怎麼寫。
- ✅ README-tmp 只在圖例加一句，或範例圖也加一個雙邊框的 step。
- ✅ check-skill 判準 6.2、gen-rsdc-skill 的 SKILL.md、compile-skill 的 README 怎麼跟著改；DFD.md 的引用方重記；CHANGES.md 的 entry。
- ✅ 「5. 驗證」要補上 Step 2 的檢查。

### 使用者的回答

- 繼續用 DFD：skill 的一次 run 是一串 step，DFD 正好看得出資料從哪個 step 來、到哪個 step 去；C4 的 container 與 component 套不上。
- 大的圖太複雜，例如 check-rsdc、asd-ste、check-skill 與 c4，但本 task 不處理。
- 雙邊框加進 DFD.md 的形狀與 README-tmp 的圖例，和 check-skill 判準 6.2 一致。
  雙邊框是 mermaid 的 `[["…"]]`：這個 step 執行一個 RSDC 系統的程式，例如 compile-skill 的 Step 1 執行 Source Scanner；程式內部的讀寫不畫在 README，圖例引用那個系統的 RSDC 的讀寫表。
- 先加雙邊框，再檢查 README-tmp：檢查時 DFD.md 已是改好的版本，雙邊框不會成為發現。
- 檢查的發現記在日誌的一個 topic，用一張表：#、README-tmp 的行號、發現、依據（DFD.md 或 data-types.md 的節）、建議與使用者的決定；結論只寫最後改了哪些。
- STE 檔手改英文，`check_ste.py` 的 WARN 與 FAIL 要和 HEAD 一樣；twin 照 chinese skill 改，`check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
- 記錄 README-tmp.md 與 DFD.md 的 19 份 skill README，都讀過改動之後重記。
- DFD.md：Shapes 一節加一條，寫出執行系統程式的 process 用第六種形狀，程式內部的讀寫由那個系統的 RSDC 交代；Example 一節的形狀說明加上雙邊框的 mermaid 寫法 `[["…"]]`。
- README-tmp 只在圖例加一句，範例圖不加：範例圖是一般的 skill。
- check-skill 判準 6.2 拿掉「DFD.md 沒有」的說法；gen-rsdc-skill 的 SKILL.md 改成引用 DFD.md；compile-skill 的 README 圖例不改，只重記；CHANGES.md 加 entry。

## 4. 要做的

- ✅ Step 1 - 把雙邊框加進 DFD.md：
  - [DFD.md](../skill-groups/common/references/DFD.md) 的 Shapes 一節加一條：執行 RSDC 系統程式的 process 用第六種形狀，程式內部的讀寫不畫，由那個系統的 RSDC 的讀寫表交代。
  - Example 一節的形狀說明加上雙邊框的 mermaid 寫法 `[["…"]]`。
  - 手改英文，`check_ste.py` 比對 HEAD；DFD-tw.md 照 chinese skill 改，寫 chinese run 的紀錄。
- ✅ Step 2 - 跟著 DFD.md 改其他檔：
  - [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 判準 6.2 拿掉「DFD.md 沒有」的說法，改成照 DFD.md；twin 跟著改。
  - [gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md) 說明雙邊框的地方改成引用 DFD.md；twin 跟著改。
  - compile-skill 的 README 圖例不改。
- ✅ Step 3 - README-tmp 的圖例加一句雙邊框：[README-tmp.md](../skill-groups/common/templates/README-tmp.md) 的「How to read the diagram」加一句，範例圖不改；README-tmp-tw.md 照 chinese skill 改。
- ✅ Step 4 - 檢查 README-tmp 的 Dataflow 一節，照日誌第一天的「當天成果」所記的範圍：
  - 說明文字：三種資料、step 的名稱、只畫執行時讀寫的資料，說法和 DFD.md、data-types.md 一致。
  - 範例圖：每個節點的形狀合它的種類；每條線的種類與顏色，包括 `linkStyle` 列出的藍線，合 DFD.md 的規則；role 畫出了它讀與供給的資料；圖裡沒有 data-types.md 列的缺陷。
  - 圖例：每種形狀與每種線都說到，說法和 DFD.md 一致。
  - 中文版對應的一節：圖照抄，文字照英文。
  - 發現寫在日誌的一個 topic，一張表：#、行號、發現、依據、建議、使用者的決定；使用者逐項決定後，照決定改 README-tmp 與它的 twin。
- ✅ Step 5 - 重記與 CHANGES.md：
  - 記錄 DFD.md 與 README-tmp.md 的 19 份 skill README，讀過改動後以 `depends_on.py record` 重記；記錄 checking-criteria.md 或 gen-rsdc-skill 的 SKILL.md 的檔也重記。
  - [CHANGES.md](../skill-groups/common/CHANGES.md) 加 entry：DFD.md 多了雙邊框，README-tmp 的圖例與判準 6.2 跟著改，Forge 記錄它們的檔會變成 CHANGED。

## 5. 驗證

- Step 1 到 Step 4 改的 STE 檔：`check_ste.py` 的 WARN 與 FAIL 和 HEAD 一樣。
- 每組 twin：`check_parity.py` 與 `diff_md.py --verify` 都是 0 failure；md-style 沒有改動。
- Step 4：每個發現都寫明 README-tmp 的行號與 DFD.md 或 data-types.md 的依據，使用者對每一項都做了決定。
- Step 5：19 份 skill README 與其他記錄方的 `depends_on.py check` 都是 UNCHANGED。
- 決定與理由記在「結論」一章。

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

- 建立 task
  - 從 [[Task 132]] 拆出 README 的 Dataflow 怎麼寫。
- Task 65 改成等本 task
  - [[Task 65]] 改成等這個 task 的決定。
- 併入 Task 65
  - 併入 [[Task 65]]：它的決定搬進這一天的「當天成果」，字句沒有改，只補上 32.10 已完成。
  - 檢查 README-tmp 成為「要做的」一項；標題加上「並檢查 README-tmp」。
  - 雙邊框納入範圍：判準 6.2 列了 DFD.md 沒有的雙邊框，檢查時判斷 DFD.md 或 README-tmp 的圖例要不要加上。

#### 當天成果

- 狀態：尚未開始——RSDC 已改用 System Context、讀寫表與 C4 view；skill README 的 `## Dataflow` 仍照 DFD.md 畫，要不要跟著改還沒決定；[[Task 65]] 的 README-tmp 檢查併入這裡。
- [[Task 65]] 建立時的決定，併入本 task：
  - 範圍：README-tmp 的 `## Dataflow` 一節，也就是說明文字、mermaid 範例圖與圖例，以及 [README-tmp-tw.md](../skill-groups/common/templates/README-tmp-tw.md) 對應的一節；照 template 寫成的各 skill README 不在範圍內。
  - 依據：DFD.md 的記法，也就是五種形狀、線的種類與兩種顏色、圖例；以及 data-types.md 定義的三種資料與兩種缺陷（併入前改）。
  - 時機：等 [[Task 32.10]] 取代原檔之後，對 STE 版查；32.10 已完成。
  - 產出：列出每個發現，寫明行號、依據與建議，由使用者逐項決定；決定要改的，在本 task 改原文、中文版與受影響的檔。
- 雙邊框納入範圍：
  - Task 65 建立時順帶發現：check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 判準 6.2 說每個節點的形狀照 DFD.md，卻列了 DFD.md 沒有的雙邊框，也就是跑 RSDC 系統程式的 step（`[["…"]]`）；這個畫法出自 [gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md)。
  - 現況：判準 6.2 已明寫雙邊框是 DFD.md 沒有、由 gen-rsdc-skill 畫的形狀，所以 check-skill 接受它；但 DFD.md 與 README-tmp 的圖例仍沒有它。
  - 使用者決定納入範圍：檢查時判斷 DFD.md 或 README-tmp 的圖例要不要加上雙邊框。
- commit `38f55d5`，只在本地。

### 2026-11-19

#### 當天摘要

- 收集規劃的資料
  - 盤點用 DFD 畫 Dataflow 的 README 與 SKILL.md、README-tmp.md 的寫法，以及引用 DFD.md 的檔，結果寫在「收集的資料」。
- 問使用者
  - 照規劃的四個問題問使用者：繼續用 DFD；大的圖不在本 task 處理；雙邊框加進 DFD.md 與 README-tmp 的圖例。
  - 「要做的」改成 Step 1 檢查 README-tmp、Step 2 加上雙邊框。
- 要做的不夠具體
  - 找到「要做的」8 個不清楚的地方，照 task-rules.md 回到規劃，寫成 8 個問題。
- 問使用者要做的細節
  - 8 個問題的回答寫在「使用者的回答」。
  - 「要做的」改成 5 個 step，「驗證」涵蓋每個 step。
- Step 1：DFD.md 加上雙邊框
  - Shapes 一節加上第六種形狀：執行 RSDC 系統程式的 process，畫成雙邊框 `[["…"]]`。
  - DFD-tw.md 由 chinese run 261119.16 改。
- Step 2：判準 6.2 與 gen-rsdc-skill 跟著 DFD.md 改
  - 判準 6.2 拿掉「DFD.md 沒有」的說法；gen-rsdc-skill 的 SKILL.md 改成引用 DFD.md。
  - 兩組 twin 由 chinese run 261119.17 與 261119.18 改；gen-rsdc-skill 的 twin 第一次連結順序不同而 FAIL，改正後通過。
- Step 3：README-tmp 的圖例加上雙邊框
  - 「How to read the diagram」加一項雙邊框；第一次句子太長而 FAIL，分成兩句後通過。
  - README-tmp-tw.md 由 chinese run 261119.19 改。
- Step 4：README-tmp 的發現
  - 以 DFD.md 與 data-types.md 檢查 README-tmp 的 Dataflow 一節與 twin，找到 3 個發現（表 1）。
  - 照使用者的決定改 README-tmp.md 與 twin；twin 由 chinese run 261119.20 改。
- Step 5：重記與 CHANGES.md
  - 15 份 skill README 照抄了 README-tmp 舊的第 37 行，使用者決定一起改；有 twin 的由 chinese run 261119.21 到 261119.23 改。
  - 記錄 DFD.md 與 README-tmp.md 的 19 份 README 與 6 份 twin 都重記。
  - CHANGES.md 加了一則。
- 結案
  - 使用者確認 Goal 已達成，本 task 標為完成。

#### 當天成果

- 狀態：完成——README 的 Dataflow 繼續用 DFD；DFD.md 加上雙邊框，README-tmp 的 Dataflow 照 DFD.md 與 data-types.md 修正
- README 的 Dataflow 繼續用 DFD。
- DFD.md 有了第六種形狀，雙邊框 `[["…"]]`；判準 6.2、gen-rsdc-skill 與 README-tmp 的圖例都照它寫。
- README-tmp 的 Dataflow 照表 1 的 3 個發現改好，照抄它的 15 份 skill README 也改成「a record with more than one writer」。
- 記錄 DFD.md 與 README-tmp.md 的檔都重記；CHANGES.md 有一則。
- commit `091b789` 到 `1bbbd62`，只在本地。

**表 1：README-tmp 的發現**

| # | 行號 | 發現 | 依據 | 建議 | 使用者的決定 |
| --- | --- | --- | --- | --- | --- |
| 1 | 93、59、74 | 圖例把「Step 0 解析 prompt 時取得的輸入」舉為黑色箭頭的例子，但圖裡 Prompt 到 Step 0 的箭頭（`linkStyle` 的 1）是藍色 | DFD.md 的 Lines：寫進 record、或做成 record 一部分的資料是藍色 | 第 93 行改成：黑色的是 Step 0 的 step 檔交給只用這些輸入決定怎麼運作的 step 的箭頭，例如進到 Step 2 的那一條；Prompt 到 Step 0 是藍色，因為 Step 0 把它寫進 step 檔 | 使用者問了藍色與黑色的意義，聽過說明後決定：這些輸入應是藍色；第 93 行只留 config.yaml 當黑色的例子，並加一句：這些輸入的箭頭是藍色，因為 Step 0 把它們寫進 step 檔 |
| 2 | 63、67、74 | 輸入到 Step 1、Step 1 的輸出到 Step 2 的箭頭（`linkStyle` 的 5 與 9）是藍色，圖例沒說為什麼 | DFD.md 的 Lines：只停在讀它的 step 的資料是黑色 | 圖例加一句：這兩條是藍色，因為 step 用它們做出自己的 record；只讀來檢查、不做成 record 的輸入是黑色 | 照建議，圖例加一項三句 |
| 3 | 37 | 「被後續 step 再次寫入的 record」和 data-types.md 的缺陷名稱不同，也沒有排除輪流修改的 record | data-types.md 的 What Counts as a Defect：a record with more than one writer，例外是輪流修改、以雙頭箭頭畫出的 record | 改成「有不只一個 writer 的 record」 | 照建議 |

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；2 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——README 的 Dataflow 繼續用 DFD；DFD.md 加上雙邊框，README-tmp 的 Dataflow 照 DFD.md 與 data-types.md 修正
