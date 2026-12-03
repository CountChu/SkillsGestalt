# Task 208 - check_ste.py 不分詞性：只核可為形容詞的字當名詞用也 PASS

**Status**：
- 尚未開始——從 [[Task 139]] 拆出來，還沒收集資料。

**Goal**：
- check_ste.py 對一個字的詞性有決定好的做法：例如只核可為形容詞的 standard 當名詞用時，不再不知不覺地 PASS。
  - 做法決定之後，check_ste.py 與 asd-ste 的文件照它改。

**Raised**：
- 2026-12-02，Task 139 的 Step 1，使用者決定把 check_ste.py 不分詞性的問題從 Task 139 拿出來另開 task

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 139]] - check-skill 找出跨 skill 的 term 撞名 | 本 task 原本是它的 Step 4，使用者決定另開。 |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 它發現 standard 當名詞用也 PASS。 |

## 1. 背景

- check_ste.py 只比對字、不分詞性：STE 字典只核可 standard 為形容詞，當名詞用時也 PASS；list 當動詞時才被標出，也是同一個比對方式的結果。
  影響每個 STE 檔。
- `ste-dictionary.json` 的 `approved` 給每個字核可的詞性，例如 `standard` 只有 `adj`；check_ste.py 用它分出動詞，判斷一句是不是指令，但不檢查一個字在句中的詞性。
- `ste-custom.md` 的字表已有「Part of speech」一欄。

### 白話說明

check_ste.py 是檢查文件有沒有照簡化技術英文（STE，一套只准用核可字與核可詞性的英文寫法）寫的小程式。
它只看一個字在不在核可的字表裡，不看這個字在句子裡當名詞還是形容詞；例如 standard 只准當形容詞，當名詞用也會通過。
這個 task 要決定怎麼處理：在字表記下詞性、加一個提醒，或只在文件寫下這個限制。
一句話：讓 check_ste.py 不再放過用錯詞性的字，或至少寫明它會放過。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ⬜ check_ste.py 現在在哪裡用到詞性，哪些只核可一種詞性的字最常被用錯。

### 收集的資料

—

### 要問使用者的問題

- ⬜ 怎麼做：例如在 ste-custom.md 記下字的詞性、加一個啟發式的 WARN，或只在 asd-ste 的文件記下這個限制。

### 使用者的回答

—

## 4. 要做的

- ⬜ Step 1 - 收集資料，問完「要問使用者的問題」。

## 5. 驗證

- 名詞用的 standard 會被標出，原本 PASS 的 STE 檔沒有新的誤報。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-02

<!-- 這一天結束之後，把下面的 topic 整理成「#### 當天摘要」（每個 topic 一項，各一到五個子項）與「#### 當天成果」（先寫「- 狀態：<那一天結束時的 Status 項>」，再寫成果與表格），再拿掉這些 topic。 -->

#### 開 task

- [[Task 139]] 的 Step 1，使用者決定把 check_ste.py 不分詞性拆出來另開本 task；背景照搬 [[Task 139]] 的那一段。
