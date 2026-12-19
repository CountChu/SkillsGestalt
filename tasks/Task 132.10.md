# Task 132.10 - check-rsdc 比對 workspace.dsl 的關係、record 的 writer 與嵌入的圖

**Status**：
- 完成——check_rsdc.py 的 `--c4` 比對嵌入的圖與現在的 export，也雙向比對讀寫表與 `workspace.dsl` 的 relationship；三份新格式的 RSDC 都是 0 個 FAIL。

**Goal**：
- check_rsdc.py 以 component 的檔與它做的 stage，比對 `workspace.dsl` 的關係與讀寫表的 writer、reader。
- check_rsdc.py 比對 RSDC 嵌入的每張圖與 `structurizr export -f mermaid` 現在的輸出。
- check-rsdc 的 SKILL.md、README 與 twin 跟著改，CHANGES.md 加 entry；新格式的 RSDC 比對結果是 0 個差異，或每個差異都是真的。

**Raised**：
- 2026-11-17，做 [[Task 132.8]] 時，使用者決定這次只比對 component 的檔、view 與 dynamic view。

**Depends on**：
- [[Task 132.8]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 132.5]] - 舊格式的 RSDC 改成新格式 | 把舊格式的 RSDC 改成新格式之後，才有真的 RSDC 可以驗證。 |

## 1. 背景

- [[Task 132.8]] 讓 [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 以 `structurizr export -format json` 讀 RSDC 旁的 `c4/workspace.dsl`，以每個 component 的檔比對 Core Component Responsibilities，也比對 Components、Core Component Responsibilities 與 Execution Flow 寫出的 view。
- 132.8 原本的待辦還有兩項，使用者決定另開這個 task：
  - 以檔案路徑比對關係與 record 的 writer：Core Component Responsibilities 每個 component 寫了它的檔與它做的 stage，可以用來把讀寫表的 stage 對到檔，再和 `workspace.dsl` 的關係比對。
  - RSDC 嵌入的每張圖，和 `structurizr export -f mermaid` 現在的輸出一樣。

## 2. 結論

- [check_rsdc.py](../skill-groups/common/scripts/check_rsdc.py) 的 `--c4` 多了兩項檢查：
  - 嵌入的圖：System Context、Containers 與每個 Components 小節嵌入的圖，要和 `structurizr export -format mermaid` 現在輸出的 view 一樣；不同時 FAIL，並列出第一行不同的地方。
    找不到 structurizr 時給 WARN。
  - 讀寫表與 relationship：讀寫表的每個讀與寫，要是 component 與該 store 或外部 system 之間的 relationship；反過來，component 與 external input 或 record 之間的每條 relationship，也要是讀寫表的讀或寫。
    兩個方向都 FAIL。
- 讀寫表的 stage 以 Core Component Responsibilities 對到 component；資料以名稱對到 element，所以 gen-rsdc-app 與 gen-rsdc-skill 對名稱時也包含 view `Containers` 裡的 store。
- 只做一個 stage 一部分的程式寫成 `the first part of {STAGE}`：從表到 model 的方向不要求它，從 model 到表的方向仍算它做這個 stage。
  [RSDC-Skill-System-tmp.md](../skill-groups/archived/skills/gen-rsdc-skill/assets/RSDC-Skill-System-tmp.md) 的 3.3 多了這一行指示。
- 新的檢查在 SkillCompiler 找到兩個真的差異，已修正：model 補上 Contract Checker 讀 Skill Source 與讀 workspace configuration 的兩條 relationship，讀寫表的 Workspace configuration 加上 Compile 與 Verify，並在 2.5 寫明 compile 階段只用它找 workspace 的根目錄。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

#### 使用者的決定

**表 1：使用者的決定**

| # | 問題 | 決定 |
| --- | --- | --- |
| 1 | 嵌入的圖怎麼比 | 執行 export 後，逐行和 RSDC 嵌入的區塊比較 |
| 2 | 資料怎麼對到 element | 以名稱對；對名稱的 step 也包含 store |
| 3 | 比對的方向 | 兩個方向都比 |
| 4 | one-run data | 不比；對不到 element 的資料給 WARN |
| 5 | 沒有 component 做的 stage | 跳過 |
| 6 | 差異的等級 | 兩個方向都 FAIL |
| 7 | 驗證 | 三份 RSDC，加上刻意改錯的副本 |
| 8 | 文件 | check-rsdc 的 SKILL.md、README 與 twin 跟著改 |
| 9 | SkillCompiler 的差異 | 修 model 與 RSDC |
| 10 | 只做一部分的 stage | 寫成 `the first part of <stage>` |

#### 實作

- 從 `check_rsdc` 抽出 `rw_rows`，讀寫表的檢查與新的比對共用它。
- `views_export` 把 `structurizr export -format mermaid` 輸出到暫存目錄，讀回每個 `structurizr-*.mmd`。
- `check_c4_views` 以 view key 比對 System Context（`SystemContext`）、Containers（`Containers`）與每個 Components 小節所寫的 view。
- `check_c4_relationships` 以 Core Component Responsibilities 每個 bullet 寫的 stage 對到 component：`performs` 含它寫的所有 stage，`whole` 不含寫成 `part of` 的 stage；兩個方向各用一個。
- 同一個 stage 有多個 component 時，缺的讀寫只報一次。

#### 刻意改錯的測試

在 ReviewPage-RSDC 的副本上：

- 改一行嵌入的圖：FAIL，列出那一行。
- 刪掉一條 relationship（`makeReview -> notes`）：讀寫表那一格 FAIL（缺）。
- 多加一條 relationship：FAIL（多），view 的比對也 FAIL。
- 找不到 structurizr：WARN。
- 第一次刪的是 dynamic view 用到的 relationship，DSL 無效；改刪 `makeReview -> notes` 後重測。

### 要問使用者的問題

—

### 使用者的回答

—

## 4. 要做的

- ✅ Step 1 - 以 component 的檔與它做的 stage，比對 `workspace.dsl` 的關係與讀寫表的 writer、reader。
- ✅ Step 2 - 比對 RSDC 嵌入的每張圖，與 `structurizr export -f mermaid` 現在的輸出。
- ✅ Step 3 - check-rsdc 的 SKILL.md、README 與 twin 跟著改；CHANGES.md 加 entry。

## 5. 驗證

- 對一份新格式的 RSDC 與它的 `c4/workspace.dsl`，比對結果是 0 個差異，或每個差異都是真的。
- 結果（2026-11-18）：
  - Home-RSDC：PASS，47 項通過、0 FAIL、2 WARN；ReviewPage-RSDC：PASS，48、0、1；SkillCompiler-RSDC：PASS，50、0、2。
    三份的 `--tw` 都是 PASS 13/0，依賴都是 UNCHANGED；`--standard` 是 PASS 8/0。
  - 留下的 WARN 都已接受：Home 的 Mount module 對不到；SkillCompiler 的 Credentials 與 Step outputs 屬於外部的 Compiled Script，CLI 寫的 Compiled Script 不在 3.3 拆開。
  - check-rsdc 的 SKILL.md 以 check_ste 檢查，WARN 與 FAIL 和 HEAD 相同；五組 twin 的 check_parity 與 `--verify` 都是 0 failure，chinese run 261118.43–261118.47；md-style 沒有改動。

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
  - 建立 sub task：從 [[Task 132.8]] 拆出關係、record 的 writer 與嵌入的圖。

#### 當天成果

- 狀態：尚未開始——[[Task 132.8]] 已以檔案路徑比對 component、view 與 dynamic view；關係、record 的 writer，以及嵌入的圖是否和現在的 export 一樣，留在這裡。

### 2026-11-18

#### 當天摘要

- 結案
  - 完成：`--c4` 比對嵌入的圖與讀寫表的 relationship；SkillCompiler 的 model 與 RSDC 補上找到的兩個差異。

#### 當天成果

- 狀態：完成——check_rsdc.py 的 `--c4` 比對嵌入的圖與現在的 export，也雙向比對讀寫表與 `workspace.dsl` 的 relationship；三份新格式的 RSDC 都是 0 個 FAIL。

### 2026-11-27

#### 當天摘要

- 改格式
  - 1 張表格補上 `**表 N：<name>**` 名稱行，表格的內容沒有改（[[Task 158.4]]）。

#### 當天成果

- 狀態：完成——check_rsdc.py 的 `--c4` 比對嵌入的圖與現在的 export，也雙向比對讀寫表與 `workspace.dsl` 的 relationship；三份新格式的 RSDC 都是 0 個 FAIL。

### 2026-12-14

#### 當天摘要

- 改連結
  - [[Task 247]] 把 compile-skill 與 gen-rsdc-skill 搬到 `skill-groups/archived/skills/`；1 個連結的目標路徑改成那裡，字句沒有改。

#### 當天成果

- 狀態：完成——check_rsdc.py 的 `--c4` 比對嵌入的圖與現在的 export，也雙向比對讀寫表與 `workspace.dsl` 的 relationship；三份新格式的 RSDC 都是 0 個 FAIL。
