# Task 222 - 修正 imp-dodo-ctl 在 check-skill run 261205.1 與 261205.2 的 RSDC finding

**Status**：
- 尚未開始——兩次試跑的 finding 記在「1. 背景」，還沒有收集資料。

**Goal**：
- imp-dodo-ctl 的 **RSDC** 不再與其他 skill 的定義種類不同。
  - 改完後 criterion 4.8 與 4.5 不再報它。

**Raised**：
- 2026-12-05，[[Task 207]] 第 6 項改了 criterion 4.8 之後，兩次試跑 check 4 都報出 imp-dodo-ctl 的 **RSDC** 是設計文件的四個部分，與 check-rsdc、gen-rsdc-app、gen-rsdc-skill 的一份設計文件種類不同；使用者決定另開本 task。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 207]] - 修正 check-skill run 261202.3 與 Task 206 找到的 6 個 checker 缺陷 | 它第 6 項改了 criterion 4.8，試跑時找到本 task 的 finding。 |
| [[Task 206]] - 修正 gen-rsdc-app 在 check-skill run 261202.1 的 finding | 它把 gen-rsdc-app 同樣的 **RSDC** 定義改成一份四章的設計文件。 |
| [[Task 218]] - imp-dodo-ctl：通用的 dodo 控制頁 skill（從 InvestForge 的 imp-inv-ctl 搬來） | 它建立了 imp-dodo-ctl 與這個定義。 |

## 1. 背景

- imp-dodo-ctl `SKILL.md` L43 定義 **RSDC** 為「the four numbered parts of the **design document**」。
- check-rsdc L21、gen-rsdc-app L44 與 gen-rsdc-skill L43 都把 **RSDC** 定義成一份設計文件。
- check-skill run 261205.1 與 261205.2 只跑 check 4，兩次都以 criterion 4.8 報 recommendation，三對都判成部分對整體。
- 兩次也都以 criterion 4.5 報 **RSDC** 在 glossary 之外沒有用到，並建議刪掉這個條目。
- run 261205.1 另以 4.8 報 **skill config**（`config.yaml` 的一個區塊，對 imp-app 的一個檔案）；run 261205.2 判它不是 finding。
- 兩次 run 的 check 4 其他 entry 數不同（23 對 11），沒有做 Step 5，dashboard 沒有更新。

### 白話說明

imp-dodo-ctl 把 RSDC 說成「設計文件的四個部分」，別的 skill 都說它是「一份設計文件」，同一個名稱指的東西不同，讀的人會搞混。
這個 RSDC 在 imp-dodo-ctl 裡其實沒有用到，所以可能直接刪掉這個定義就好。
一句話：讓 imp-dodo-ctl 的 RSDC 和別的 skill 指同一種東西，或刪掉不用的定義。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ imp-dodo-ctl 的 **RSDC** 與 **skill config** 在 `SKILL.md`、README 與 twin 的每一處用法，以及刪掉或改寫會影響哪些行。

### 收集的資料

—

### 要問使用者的問題

- ⬜ **RSDC** 刪掉還是改寫；**skill config** 要不要一起處理；要不要再跑 check-skill。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料、問完問題之後再寫清楚。

## 5. 驗證

- 再跑 `/check-skill imp-dodo-ctl` 的 check 4，4.8 與 4.5 不再報 **RSDC**；`check_tasks.py` 通過。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-05

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 207]] 第 6 項的兩次試跑找到本 task 的 finding，使用者決定另開本 task。
