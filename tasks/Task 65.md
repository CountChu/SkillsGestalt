# Task 65 - 檢查 README-tmp 的 Dataflow

**Status**：
- 取消——改由 [[Task 143]] 處理：兩者改的是 README-tmp 的同一節，本 task 的決定與檢查都併入它。

**Goal**：
- 照 DFD.md 與 data-types.md 檢查 README-tmp 的 Dataflow 一節與中文版，把發現交給使用者決定，照決定修改；取消，改由 [[Task 143]] 做。

**Raised**：
- 2026-10-18，使用者要求檢查 README-tmp 的 Dataflow。

**Depends on**：
- [[Task 32.10]]
- [[Task 143]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32.10]] - README-tmp | README-tmp 的 STE 草稿；已取代原檔。 |
| [[Task 143]] - 決定 skill README 的 Dataflow 怎麼寫，並檢查 README-tmp | 決定 README 的 Dataflow 是否繼續用 DFD；本 task 等它的決定。 |
| [[Task 132.7]] - RSDC 的 Dataflow 不再引用 DFD | 把三種資料與兩種缺陷搬到 data-types.md。 |
| [[Task 61]] - 規則只寫一次：找出定規則的 md 之間重複的規則 | 規則只寫一次；它的第 4 組是 checking-criteria 重述 README-tmp「只畫執行時讀寫的資料」這一句。 |
| [[Task 24]] - 把其餘 skill 改成 SKILL.md 與 README.md 的新格式 | 其餘 skill 改成新格式時照 README-tmp 寫 README，Dataflow 也照它畫。 |

## 1. 背景

[README-tmp.md](../skill-groups/common/templates/README-tmp.md) 是每個 skill 的 `README.md` 的 template；它的 `## Dataflow` 一節有說明文字、一張 mermaid 範例圖與圖例，gen-skill 照它寫出每個新 skill 的 Dataflow。
template 的 Dataflow 若和 [DFD.md](../skill-groups/common/references/DFD.md) 的記法不一致，照它寫成的每一份 README 都會帶著同樣的落差。
[[Task 32.10]] 正在把 README-tmp 改寫成 STE；使用者決定等它取代原檔之後再查，免得取代後文字與行號都變了，查過的要重做。
2026-11-18 的現況：
- [[Task 32.10]] 已完成，README-tmp 已是 STE 版。
- [[Task 132.7]] 之後，三種資料與兩種缺陷改由 [data-types.md](../skill-groups/common/references/data-types.md) 定義，DFD.md 引用它，只說明形狀、線與圖例。
- common 有 19 個 skill 的 README 有 `## Dataflow`，都照 README-tmp 畫；template 的落差會帶到這些 README，但它們仍不在本 task 的範圍內。
- [[Task 132]] 讓 RSDC 改用讀寫表與 C4 圖；[[Task 143]] 要決定 README 的 Dataflow 是否繼續用 DFD。
  若不再用 DFD，本 task 對照 DFD.md 的檢查就沒有意義，所以等它的決定。

## 2. 結論

- 本 task 取消，改由 [[Task 143]] 處理：兩者改的是 README-tmp 的同一節，[[Task 143]] 的每個決定都會改到它。
- 取消之前只定了範圍、依據、時機與產出，並把雙邊框納入範圍；這些決定與檢查都搬進 [[Task 143]]，檢查成為它「要做的」一項。
- 「要做的」四個 step 都沒有做，README-tmp、DFD.md 與其他檔都沒有改。
- 來源：Status、「收集的資料」的「已決定」「雙邊框（納入範圍）」、「要做的」與日誌；以 `task 65:` 開頭的 2 個 commit，`0a73466`（只在本地的 tag `archive/master`）與 `922a8fe`（只在本地的 `m1`），以及併入的 commit `38f55d5`（`task 143:`，只在本地的 `m1`）。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 已決定

- 範圍：README-tmp 的 `## Dataflow` 一節，也就是說明文字、mermaid 範例圖與圖例，以及 [README-tmp-tw.md](../skill-groups/common/templates/README-tmp-tw.md) 對應的一節；照 template 寫成的各 skill README 不在範圍內。
- 依據：DFD.md 的記法，也就是五種形狀、線的種類與兩種顏色、圖例；以及 data-types.md 定義的三種資料與兩種缺陷。
- 時機：等 [[Task 32.10]] 取代原檔之後，對 STE 版查。
- 產出：列出每個發現，寫明行號、依據與建議，由使用者逐項決定；決定要改的，在本 task 改原文、中文版與受影響的檔。

#### 雙邊框（納入範圍）

- 2026-10-18 順帶發現：check-skill 的 [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 判準 6.2 說每個節點的形狀照 DFD.md，卻列了 DFD.md 沒有的雙邊框，也就是跑 RSDC 系統程式的 step（`[["…"]]`）；這個畫法出自 [gen-rsdc-skill 的 SKILL.md](../skill-groups/archived/skills/gen-rsdc-skill/SKILL.md)。
- 現況：判準 6.2 已明寫雙邊框是 DFD.md 沒有、由 gen-rsdc-skill 畫的形狀，所以 check-skill 接受它；但 DFD.md 與 README-tmp 的圖例仍沒有它。
- 使用者決定納入範圍：檢查時判斷 DFD.md 或 README-tmp 的圖例要不要加上雙邊框。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ⊘ Step 1 - 確認 [[Task 143]] 決定 README 的 Dataflow 繼續用 DFD；若不再用 DFD，照它的決定改本 task 的範圍。
  （task 取消）
- ⊘ Step 2 - 對照 DFD.md 與 data-types.md 檢查 README-tmp 的 Dataflow 一節：（task 取消）
  - 說明文字：三種資料、step 的名稱、只畫執行時讀寫的資料，說法和 DFD.md、data-types.md 一致。
  - 範例圖：每個節點的形狀合它的種類；每條線的種類與顏色，包括 `linkStyle` 列出的藍線，合 DFD.md 的規則；role 畫出了它讀與供給的資料；圖裡沒有 DFD.md 列的缺陷。
  - 圖例：每種形狀與每種線都說到，說法和 DFD.md 一致。
  - 雙邊框：判斷 DFD.md 或 README-tmp 的圖例要不要加上跑 RSDC 系統程式的 step。
- ⊘ Step 3 - 中文版對應的一節照 chinese skill 的做法比對：圖照抄，文字照英文。
  （task 取消）
- ⊘ Step 4 - 列出發現，交給使用者逐項決定。
  （task 取消）
  要改的，STE 版照 asd-ste 的規則改，中文版照 chinese skill 跟著改；記錄 README-tmp.md 的文件讀過改動之後重記。

## 5. 驗證

- 每個發現都寫明 README-tmp 的行號與 DFD.md 或 data-types.md 的依據，使用者對每一項都做了決定。
- 有改的話：STE 版的 `check_ste.py --ste` PASS，中英對照的 `check_parity.py` 0 failure，記錄 README-tmp.md 的文件 `depends_on.py check` 都是 UNCHANGED。

## 6. 知識

—

## 7. 日誌

### 2026-10-18

#### 當天摘要

- 建立
  - 建立：使用者要求檢查 README-tmp 的 Dataflow；決定只查範本的 Dataflow 一節與中文版，對照 DFD.md，等 [[Task 32.10]] 取代原檔之後再做，查完列出發現由使用者逐項決定。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下：等 [[Task 32.10]] 把 README-tmp 換成 STE 版之後，對照 DFD.md 檢查它的 Dataflow 一節與中文版。

### 2026-11-02

#### 當天摘要

- 改連結
  - 連結的目標路徑從 `../.github/` 改成 `../skill-groups/`，字句沒有改（[[Task 97.7]]）。

#### 當天成果

- 狀態：尚未開始——2026-10-18 記下：等 [[Task 32.10]] 把 README-tmp 換成 STE 版之後，對照 DFD.md 檢查它的 Dataflow 一節與中文版。

### 2026-11-18

#### 當天摘要

- 更新內容
  - 更新內容：[[Task 32.10]] 已完成；改成等 [[Task 143]] 的決定，依據加上 data-types.md，雙邊框納入範圍，背景記下 19 個有 Dataflow 的 README。
- 取消
  - 取消：使用者決定併入 [[Task 143]]；「過程」的決定搬過去，檢查成為它「要做的」一項。

#### 當天成果

- 狀態：取消——改由 [[Task 143]] 處理：兩者改的是 README-tmp 的同一節，本 task 的決定與檢查都併入它。

### 2026-11-27

#### 當天摘要

- 改格式
  - 拿掉 `3. 規劃` 的 1 個 date stamp，日期已在日誌的 day section 裡，意思沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：取消——改由 [[Task 143]] 處理：兩者改的是 README-tmp 的同一節，本 task 的決定與檢查都併入它。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：取消——改由 [[Task 143]] 處理：兩者改的是 README-tmp 的同一節，本 task 的決定與檢查都併入它。
