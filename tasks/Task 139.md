# Task 139 - check-skill 找出跨 skill 的 term 撞名

**Status**：
- 尚未開始——要讓 check-skill 的 check 4 報出別的 skill 以不同定義用同一個 term，並記下 check_ste.py 不分詞性的問題。

**Goal**：
- check-skill 的 check 4 報出跨 skill 的 term 撞名：
  - scan_skill.py 在 facts.yaml 列出別的 skill 同名的 term，附上路徑、行號與定義。
  - checking-criteria.md 與 twin 的 check 4 加第 8 項；定義不同是 recommendation，定義相同不報。
  - check-skill 的 SKILL.md、README 與 twin 跟著改，CHANGES.md 加一則。
- check_ste.py 不分詞性的問題有決定好的做法，check_ste.py 與 asd-ste 的文件照它改。

**Raised**：
- 2026-11-18，做 [[Task 137]] 時，check-rsdc 的 term 和 check-skill 的字撞名，要靠人對照兩個 skill 才看得出來；使用者決定開 task，不開 chore。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 找到這次的撞名，決定把 check-rsdc 的 standard 改為 **RSDC Standard**、line reference 不改名；它把 check_ste.py 不分詞性留給之後的 task，就是這個 task。 |
| [[Task 54]] - 建立 Chore 3：定期以 check-skill 檢查每個 skill | 建立 Chore 3，定期對每個 skill 跑 check-skill；這個 task 完成後，定期的 run 就會包含撞名檢查。兩者互不阻擋。 |
| [[Task 165]] - wikiDir 拆成 reportDir 與 llmWikiDir，每個 workspace 都是 vault | 它改 check-skill 與 SKILL-tmp 的共用 term；兩邊改同一個 SKILL pair 時錯開。 |

## 1. 背景

- [[Task 137]] 對照 check-skill 與 check-rsdc 的 SKILL.md，找到 9 組撞名，見它的「寫進 Step 4」之後各節的撞名表。
  - 兩個 skill 都在 glossary 定義、定義不同：**line reference**，check-skill 是 `{{<file>:N}}`（check-skill/SKILL.md:56），check-rsdc 是 `{{en:N}}` 與 `{{tw:N}}`（check-rsdc/SKILL.md:68）。
  - 一邊是 term、另一邊是一般的字：check-rsdc 的 **standard** 指 `RSDC-Standard.md`，check-skill 的「the standard header」是形容詞；[[Task 137]] 決定把 check-rsdc 的 term 改為 **RSDC Standard**。
- 現在的 check-skill 只看一個 skill：
  - [scan_skill.py](../skill-groups/common/skills/check-skill/scripts/scan_skill.py) 的 `glossary_entries` 只讀被檢查的 skill 的 `TERMINOLOGY`，和 SKILL-tmp.md 的 glossary 比。
  - [checking-criteria.md](../skill-groups/common/skills/check-skill/references/checking-criteria.md) 的 check 4 有 7 項，都在一個 skill 之內比 glossary 與 prose；沒有一項比別的 skill。
- 別的 skill 已經有同一個 term、定義不同的例子：**RSDC standard** 在 gen-imp-app、gen-rsdc-app、gen-rsdc-skill、imp-home、imp-app 的 glossary 都有，定義有兩三種寫法。
- check_ste.py 只比對字、不分詞性：STE 字典只核可 standard 為形容詞，當名詞用時也 PASS；list 當動詞時才被標出，也是同一個比對方式的結果。
  影響每個 STE 檔。

### 白話說明

check-skill（用來檢查別的 skill 寫得對不對的 skill；skill 是給 AI agent 照著做的一份操作說明）現在一次只看一個 skill，看不出兩個 skill 把同一個專有名詞定義成不同的意思。
例如 line reference（指向文件某一行的寫法）在兩個 skill 裡寫法不同，讀者容易混淆，之前是靠人對照兩份文件才發現。
這個 task（一項記錄在案、可以跨多次工作接著做的待辦工作）要讓 check-skill 自動找出這種撞名：定義不同就提出建議，定義相同就不報。
另外，檢查簡化技術英文的 script（一支小程式）check_ste.py 只比對單字、不分詞性，例如 standard 當名詞用時也被放過，這也要決定怎麼處理。
目前還沒開始，撞名的規則、嚴重度與放在哪一項檢查都已和使用者談定，還沒動手改程式。
下一步問清楚剩下的幾個問題，再依序改掃描程式、檢查準則與相關文件，最後重現撞名來驗證。
一句話：讓 check-skill 能抓出不同 skill 對同一個詞的不同定義，並處理檢查程式不分詞性的問題。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

—

### 收集的資料

- 照選定的規則，[[Task 137]] 的 **standard** 不會被報，因為 check-skill 沒有在 glossary 定義 standard；能重現的是 **line reference** 與 **RSDC standard**。

### 要問使用者的問題

- ⬜ 驗證要不要改用 **line reference** 與 **RSDC standard** 這兩組，或規則要不要也包含「一邊是 term、另一邊是一般的字」。
- ⬜ SKILL-tmp.md 定義的共用 term 怎麼處理。
- ⬜ check_ste.py 不分詞性怎麼做：例如在 ste-custom.md 記下字的詞性，或只記錄已知的例外。

### 使用者的回答

- 撞名值不值得做 chore：做成 task。
  task 讓 check-skill 會找撞名，之後每次 `/check-skill` 都會檢查；定期對每個 skill 跑 check-skill 是 [[Task 54]] 的 chore。
- 範圍：跨 skill 的撞名檢查，加上記錄並處理 check_ste.py 不分詞性的問題；run 261117.11 的 5.1（check_rsdc.py 的 `--work-dir`）不在範圍內。
- 撞名的規則：兩個 skill 的 glossary 有同一個 term（不分大小寫），定義不同才報；定義相同不報。
- 嚴重度：recommendation，skill 照樣能跑，但讀者會把兩個意思混在一起；修法通常是改名，或確認意思相同後寫成一樣的定義。
- 位置：check 4 新增第 8 項；scan_skill.py 在 facts.yaml 列出別的 skill 的同名 term 與它的定義、行號。
- 和 [[Task 54]] 的關係只寫在 Related，兩者互不阻擋。
- 驗證：重現撞名，再對現在所有的 skill 跑一次，每個結果都是真的。
- 開 task 時只建立 task，狀態 ⬜。

## 4. 要做的

- ⬜ Step 1 - scan_skill.py：讀同一個 workspace 每個 skill group 的每個 skill 的 `TERMINOLOGY`，在 facts.yaml 列出和被檢查的 skill 同名（不分大小寫）的 term，附上別的 skill 的路徑、行號與定義。
  SKILL-tmp.md 定義的共用 term 怎麼處理，動手時決定。
- ⬜ Step 2 - checking-criteria.md 與 twin：check 4 加第 8 項「跨 skill 的撞名」，定義不同時是 recommendation，Fix 是改名或寫成一樣的定義；定義相同不是 finding。
- ⬜ Step 3 - check-skill 的 SKILL.md、README 與 twin 跟著改用到的句子；twin 走 chinese skill；CHANGES.md 加一則。
- ⬜ Step 4 - check_ste.py 不分詞性：先決定怎麼做，例如在 ste-custom.md 記下字的詞性、或只記錄已知的例外；再改 check_ste.py 與 asd-ste 的文件。
- ⬜ Step 5 - 驗證，見「驗證」一章。

## 5. 驗證

- 在測試 workspace 重現撞名：新檢查要找到 **line reference**（check-skill 對 check-rsdc）與 **RSDC standard**（gen-imp-app 等 5 個 skill）。
- 對現在所有的 skill 跑一次 `/check-skill`，check 4 第 8 項的每個結果都是真的撞名，定義相同的不報。
- check_ste.py 改了以後，把名詞用的 standard 標出來，原本 PASS 的 STE 檔沒有新的誤報。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-18

#### 提出

- 從 [[Task 137]] 的撞名對照開出，範圍是跨 skill 的撞名檢查與 check_ste.py 不分詞性；狀態 ⬜。
- 建立前問了兩輪 7 個問題，使用者都照建議選；決定見「規劃」一章的「使用者的回答」。
