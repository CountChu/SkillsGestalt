# Task 248 - reduce-md 與 explain-findings 的 review server 都用 port 8793

**Status**：
- 尚未開始——建立了；使用者決定另開這個 task，之後再做

**Goal**：
- 讓 reduce-md 與 explain-findings 的 review page 可以同時開著。
  - 兩支 review_server.js 不再預設同一個 port。

**Raised**：
- 2026-12-14，Task 241 的使用者決定另開一個 task：兩個 skill 的 review_server.js 都預設 port 8793，先啟動的那個佔住 port，另一個的 --probe 得到 exit 2，只能給出 review page 的路徑

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 241]] - reduce-md 改成兩個指令：產生 review page，看過之後再刪行 | 在那裡決定另開本 task。 |
| [[Task 242]] - explain-findings 改成兩個指令：產生 review page，之後再讀回答 | explain-findings 的 review server 在那裡改成 `page` 與 `answers` 兩個 command 共用。 |

## 1. 背景

- asd-ste、check-rsdc 與 check-skill 的 review_server.js 各用 8790、8791、8792。
- reduce-md 與 explain-findings 的 review_server.js 都預設 8793，兩者的 header comment 都說「the review servers of asd-ste, check-rsdc and check-skill use 8790 to 8792」。
- 先啟動的那支佔住 8793；另一個 skill 的 `--probe` 看到不是自己的 server，以 2 結束，step 只給 review page 的路徑，不給連結。

### 白話說明

兩個 skill 的 review page 伺服器搶同一個 port，同時只能開一個。
一句話：其中一個改用沒人用的 port，例如 8794。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ 列出寫著 8793 的每一個檔：兩個 skill 的 SKILL.md、README.md、twin、review_server.js 與測試。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 改哪一個 skill 的 port，改成多少；要不要在一個地方列出每個 skill 的 port。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 依使用者的回答改 port，並跑兩個 skill 的測試。

## 5. 驗證

- 兩支 review_server.js 同時在跑，兩個 `--probe` 都以 0 結束。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-14

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 建立

- 依 Task 241 使用者的決定建立；記下兩支 server 的 port 與衝突的結果。
