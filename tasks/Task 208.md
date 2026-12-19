# Task 208 - check_ste.py 不分詞性：只核可為形容詞的字當名詞用也 PASS

**Status**：
- 完成——`ste-custom.md` 核可 check、display、copy、test 為動詞，check_ste.py 不再把檔名當成開頭的動詞，asd-ste 的 README 寫明 check_ste.py 不分詞性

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

- check_ste.py 只比對字、不分詞性：STE 字典只核可 standard 為形容詞，當名詞用時也 PASS。
  list 不在字典的 `approved` 裡，所以以前每次用 list 都被標出，不分詞性；2026-11-26 起 `ste-custom.md` 核可它為 n 與 v。
  影響每個 STE 檔。
- `ste-dictionary.json` 的 `approved` 給每個字核可的詞性，例如 `standard` 只有 `adj`；check_ste.py 用它分出動詞，判斷一句是不是指令，但不檢查一個字在句中的詞性。
- `ste-custom.md` 的字表已有「Part of speech」一欄。

### 白話說明

check_ste.py 是檢查文件有沒有照簡化技術英文（STE，一套只准用核可字與核可詞性的英文寫法）寫的小程式。
它只看一個字在不在核可的字表裡，不看這個字在句子裡當名詞還是形容詞；例如 standard 只准當形容詞，當名詞用也會通過。
這個 task 要決定怎麼處理：在字表記下詞性、加一個提醒，或只在文件寫下這個限制。
一句話：讓 check_ste.py 不再放過用錯詞性的字，或至少寫明它會放過。

## 2. 結論

- 使用者選了 (d) 與 (c)：
  - (d) `ste-custom.md` 核可 check、display、copy、test 為 n 與 v，連同 -s、-ed、-ing；以它們開頭的句子現在算指令，句長上限是 20 字。
  - (c) asd-ste 的 README 在 Step 3 的目的下寫明：check_ste.py 不知道字在句中的詞性，只核可為名詞的字當動詞用也會通過，要靠 Step 6 的讀者找出來。
- 試算時發現的誤判已修：`is_instruction` 把含底線的字與帶副檔名的檔名當成一個名詞，`check_rsdc.py writes …` 不再算指令；`test_check_ste.py` 驗證它。
- `draft.py recheck` 對 122 個 STE 檔重記 `ste-custom.md`；仍 FAIL 的檔在改前的 `ste-custom.md` 下也是同樣的 FAIL，這 4 個字沒有造成新的 FAIL。
- 其他 66 個核可一種詞性的字，check_ste.py 仍不分詞性；(a) 與 (b) 不做。
- 詳細見日誌的 2026-12-13。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ check_ste.py 現在在哪裡用到詞性，哪些只核可一種詞性的字最常被用錯。

### 收集的資料

2026-12-13 讀 check_ste.py，並以 `ste-dictionary.json` 數 common 的 44 個 SKILL.md 與 README.md，得到表 1。
check_ste.py 自 2026-12-02 開 task 以來沒有改過。

**表 1：check_ste.py 與詞性**

| 項目 | 資料 | 例子 |
| --- | --- | --- |
| 用到詞性的地方 | 只有 2 處：`is_instruction` 以開頭的字是不是核可的動詞判斷一句是不是指令；`known` 只在字根核可為名詞時，才把字尾 -s 的字當成它的複數 | 其他的字只要在 `approved`、`forms` 或 `ste-custom.md` 裡就 PASS |
| 核可一種詞性、另一種未核可的字 | 字典 804 個核可字中有 70 個 | check、code、view、copy、display、test 只核可為名詞；use、hold 只核可為動詞；next 只核可為形容詞 |
| 這些字在 44 個檔中的次數 | 最多的是 as 837、check 440、use 267、code 219、view 131、copy 125 | 大部分是核可的詞性，數字只表示會被放過的範圍 |
| 行首祈使句用只核可為名詞的字 | 約 43 處 | Display 14、Check 11、Name 7、Report 6、Copy 5，例如 gen-rsdc-skill 的 SKILL.md:434「Display a **Names table**」 |

- 字形會漏一半：checked 不在 `forms` 裡，所以被標出；check 與 checks（當成 check 的名詞複數）都 PASS。
- 行首的字只核可為名詞時，`is_instruction` 不把那一句當成指令，句長上限就從 20 字變成 25 字。
- standard 只核可為形容詞，但字典的 `unapproved` 沒有它的名詞，所以無法從字典知道它當名詞是錯的。

做法 (d) 的試算：以一份暫時的 `ste-custom.md`，把 check、display、copy、test 核可為 n 與 v，對 132 個 STE 檔比對新舊 check_ste.py 的結果，得到表 2。

**表 2：把 4 個字核可為動詞後改判為指令的句子**

| 檔 | 行 | 字數 | 改前 | 改後 |
| --- | --- | --- | --- | --- |
| gen-rsdc-skill/SKILL.md | 434 | 48 | 描述，超過 25 字 FAIL | 指令，超過 20 字 FAIL |
| asd-ste/SKILL.md | 316 | 43 | 描述，超過 25 字 FAIL | 指令，超過 20 字 FAIL |
| check-rsdc/SKILL.md | 253 | 28 | 描述，超過 25 字 FAIL | 指令，超過 20 字 FAIL |
| check-rsdc/README.md | 190 | 23 | 描述，PASS | 指令，超過 20 字 FAIL |
| gen-skill/SKILL.md | 283 | 40 | 描述，超過 25 字 FAIL | 指令，超過 20 字 FAIL |
| gen-skill/SKILL.md | 362 | 37 | 描述，超過 25 字 FAIL | 指令，超過 20 字 FAIL |

- 新的 FAIL 只有 1 句，check-rsdc/README.md:190；沒有檔從 PASS 變成 FAIL：改前 34 個 PASS、98 個 FAIL，表 2 的 5 個檔原本就 FAIL。
- checked 在 8 個檔、copied 在 4 個檔不再被標出。

### 要問使用者的問題

- ✅ 怎麼做，選一個或組合：
  - (a) 行首祈使句的字只核可為名詞時給 WARN，例如 Check、Display。
  - (b) 加一個詞性標記器，判斷每個字在句中的詞性，再對照 `approved`。
  - (c) 只在 asd-ste 的文件記下這個限制。
  - (d) 以 `ste-custom.md` 把 check、display、copy、test 核可為 n 與 v，像 2026-11-26 的 list；可與 (a)、(c) 搭配。
    - 字典給的替代字與換掉的難度：test 沒有動詞替代，最難換；copy 是 WRITE、RECORD，複製檔案的意思會走樣；check 是 MAKE SURE、EXAMINE，換得掉但是本專案的核心詞；display 是 SHOW，最好換。
    - 它解決不了的：check_ste.py 仍不分詞性，其他 66 個字照樣被放過；改 `ste-custom.md` 之後要跑一次 `draft.py recheck`。
- ✅ 標出的是 WARN 還是 FAIL。

### 使用者的回答

- 2026-12-13，使用者選 (d)，核可 check、display、copy、test 為動詞；之後的 6 題都選建議：
  - 試算發現表 2 的 check-rsdc/SKILL.md:253 與 README.md:190 是以 `check_rsdc.py` 開頭的描述，check_ste.py 把底線前的 check 當成動詞：改 check_ste.py，不把檔名當成開頭的動詞。
  - `ste-custom.md` 的 4 列照 list 那列寫：Meaning 寫名詞與動詞的意思，Why 寫日期、使用者、Task 208、Issue 9 的替代字與理由，Forms 寫 -s、-ed、-ing。
  - 另做 (c)：asd-ste 的 README 寫明 check_ste.py 不分詞性；然後結案。
  - 不做 (a) 與 (b)，所以不用決定 WARN 或 FAIL。
  - CHANGES.md 記一則。
  - 每步 commit，中途不再問；`draft.py recheck` 若列出這次造成的新 FAIL，修掉再 commit，原本就 FAIL 的不動。

## 4. 要做的

- ✅ Step 1 - check_ste.py 的 `is_instruction` 不把檔名（含底線或副檔名的字）的前半當成動詞；加 test，舊版 FAIL、新版 PASS。
- ✅ Step 2 - `ste-custom.md` 加 check、display、copy、test 4 列，twin 用 chinese；CHANGES.md 加一則。
- ✅ Step 3 - 跑 `draft.py recheck`，單獨 commit 它記下的；這次造成的新 FAIL 修掉。
- ✅ Step 4 - asd-ste 的 README 寫明 check_ste.py 不分詞性，twin 用 chinese；寫結論，結案。

## 5. 驗證

- `test_check_ste.py` 的檔名案例在舊版 FAIL、新版 PASS。
- `draft.py recheck` 列出的 FAIL 都是改前就有的，這次沒有造成新的 FAIL。

## 6. 知識

### 適合寫成新 topic

#### 改了 ste-custom.md 之後 test_hooks.py 失敗

- 現象：
  - 改了 `ste-custom.md` 之後，每個改到 hooks/ 或 scripts/ 的 commit 都被 hook rule 16 擋下，因為 `test_hooks.py` FAIL，出現 rule 8 的 `[[ste-custom]] is CHANGED`。
- 原因：
  - `test_hooks.py` 從 HEAD 的 clone 讀 task-rules.md 與 glossary.md，當成沒有 WARN 的檔。
  - 這兩個檔記錄的 `ste-custom.md` 指紋是 stale；沒通過 STE 的檔，`draft.py recheck` 不會重記。
- 解法：
  - 讓這兩個檔通過 STE，跑 `draft.py recheck`，先單獨 commit hooks/ 與 scripts/ 以外的檔，再 commit 其餘的檔。
- 來源：
  - [[Task 208]] 日誌的 2026-12-13。

### 適合併進現有 topic

—

### 不算知識

- 核可 4 個字與檔名不當動詞，寫在 `ste-custom.md`、check_ste.py 與 asd-ste 的 README 裡，不另寫 topic。

## 7. 日誌

### 2026-12-02

#### 當天摘要

- 開 task
  - [[Task 139]] 的 Step 1，使用者決定把 check_ste.py 不分詞性拆出來另開本 task；背景照搬 [[Task 139]] 的那一段。

#### 當天成果

- 狀態：尚未開始——從 [[Task 139]] 拆出來，還沒收集資料。
- 開了本 task。

### 2026-12-13

#### 當天摘要

- 收集資料與做法 (d) 的試算
  - 讀 check_ste.py 用到詞性的地方，數 44 個 SKILL.md 與 README.md，寫成表 1；改正背景裡 list 的說法。
  - 使用者問能不能讓 check、display、copy、test 當動詞；以暫時的 `ste-custom.md` 對 132 個 STE 檔試算，寫成表 2。
  - 使用者選 (d) 與 (c)，「要做的」寫成 4 步。
- Step 1：檔名不當動詞
  - `is_instruction` 把含底線的字與帶副檔名的檔名當成一個名詞；新的 `test_check_ste.py` 有 5 個案例，檔名的 2 個在舊版 FAIL。
  - 對 132 個 STE 檔比對新舊 check_ste.py，判定沒有變。
- Step 2：核可 4 個字
  - `ste-custom.md` 與 twin（chinese run 261213.11）加 4 列；CHANGES.md 加一則，請 Forge 跑 `draft.py recheck`。
- Step 3：recheck
  - `draft.py recheck` 重記 122 個 STE 檔中通過的檔；FAIL 的檔在改前的 `ste-custom.md` 下也一樣 FAIL。
  - task-rules.md 從 2026-12-10 起就沒通過 STE，recheck 無法重記它；`test_hooks.py` 從 HEAD 讀它，出現 rule 8 的 WARN 而失敗，於是 rule 16 擋下改到 hooks/ 或 scripts/ 的 commit。
  - 使用者選修 task-rules.md：2 句縮短、2 段各拆成 2 個項目，規則不變；twin 用 chinese run 261213.16。
  - 先 commit hooks/ 與 scripts/ 以外的檔，讓 HEAD 有新的記錄，再 commit scripts/ 的 20 個檔，`test_hooks.py` 就通過了。
- Step 4：寫明限制並結案
  - asd-ste 的 README 在 Step 3 的目的下寫明 check_ste.py 不分詞性；twin 用 chinese run 261213.17。

#### 當天成果

- 狀態：完成——`ste-custom.md` 核可 check、display、copy、test 為動詞，check_ste.py 不再把檔名當成開頭的動詞，asd-ste 的 README 寫明 check_ste.py 不分詞性
- commit：89f967e9、3b4590af（資料與試算）、b2569272（規劃）、2a210f72（Step 1）、a7d1e665（Step 2）、80df6cfe 與 45d2e267（Step 3）。
- AppDock 等檔在 commit 時另有 [[data-types]] 與 [[RSDC-App-tmp]] 的 rule 8 WARN，和本 task 無關，使用者決定不處理。
