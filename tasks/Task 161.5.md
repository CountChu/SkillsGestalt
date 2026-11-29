# Task 161.5 - SkillsGestalt 的 4 份 RSDC 改成 STE

**Status**：
- 完成——3 份 RSDC 與中文版都改成 STE，Step 4 再檢查一次都通過；MermaidView-RSDC 在 [[Task 141]] 做。

**Goal**：
- SkillCompiler-RSDC、Home-RSDC 與 ReviewPage-RSDC 都改成 STE，`check_ste.py --ste` 是 PASS；MermaidView-RSDC 移到 [[Task 141]]。
- 3 份中文版跟著改；check-rsdc 對每一份都沒有 STE 的 FAIL，也沒有共用句子的 WARN。
- 記錄這 3 份的檔重記：它們在 [[Task 161.2]] 之後對 RSDC-Standard.md、data-types.md 與 template 報 CHANGED，要改成 STE 之後才重記；兩個 STE 連結也記下。

**Raised**：
- 2026-11-21，[[Task 161]] 的評估之後，使用者選了做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。

**Depends on**：
- [[Task 161.4]]

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 32]] - 人工審核 STE 草稿，通過後由 asd-ste 取代原檔 | 以 asd-ste 產生草稿、審核、取代原檔的做法。 |
| [[Task 141]] - 決定 mermaid-view mod 的去留與 source 的位置 | MermaidView-RSDC 改成 STE 與 `STE_FAILS` 改成 `True` 移到它，在它轉成新格式之後做。 |

## 1. 背景

- 4 份共約 3,100 行，各有 94 到 156 句超過字數上限、47 到 106 行有分號（[[Task 161]] 的表 2）。
- MermaidView-RSDC 還是舊格式，[[Task 141]] 決定它的 source 之後才能轉成新格式。

## 2. 結論

—

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ 4 份的順序，以及 MermaidView-RSDC 要不要等 [[Task 141]]。

### 收集的資料

- 4 份都還沒有通過 `check_ste.py --ste`，見表 1；以 `--dict`、`--custom` 與 `--spelling` 給 asd-ste 的字典，和 `check_rsdc.py` 一樣。
- [[Task 141]] 還是 ⬜，MermaidView-RSDC 還是舊格式。

**表 1：4 份 RSDC 的 STE 檢查**

| RSDC | 行數 | FAIL | WARN |
| --- | --- | --- | --- |
| ReviewPage-RSDC | 747 | 4 | 363 |
| Home-RSDC | 706 | 5 | 461 |
| SkillCompiler-RSDC | 767 | 6 | 510 |
| MermaidView-RSDC | 921 | 4 | 607 |

### 要問使用者的問題

- ✅ 一份一份審核，或一次審核多份。
- ✅ 用 asd-ste skill 改寫，或用改好的 gen-rsdc-app（ReviewPage、Home）與 gen-rsdc-skill（SkillCompiler）重寫；重寫會整份換掉，原始碼看不出來的決定會不見；MermaidView-RSDC 沒有能重寫它的 skill，仍照「要收集的資料」看要不要等 [[Task 141]]。
- ✅ `STE_FAILS` 改成 `True` 在本 task 做，或等 MermaidView-RSDC 也是 STE 之後。

### 使用者的回答

- 做法：[[Task 161]] 選了表 5 的做法 A：全部改成 STE，並在 RSDC-Standard.md 加一條：填好的 RSDC 用 STE 寫。
- 改成 STE 的方法：用 asd-ste skill 產生草稿，使用者在審核頁審核，再取代原檔，和 [[Task 32]] 一樣。
  - [[Task 161.4]] 之後多了重寫的選擇，再問一次，仍選 asd-ste，不用 gen-rsdc-app 與 gen-rsdc-skill 重寫。
- 順序：ReviewPage-RSDC、Home-RSDC、SkillCompiler-RSDC，WARN 由少到多。
- 審核：一份一份審核，每份一個 Step；前一份學到的用在後一份。
- MermaidView-RSDC：等 [[Task 141]] 轉成新格式之後再改成 STE，移到 [[Task 141]]。
- `STE_FAILS`：等 MermaidView-RSDC 也是 STE 之後才改成 `True`，也移到 [[Task 141]]。
- 中文版：改完英文，同一次以 chinese skill 改中文版。

## 4. 要做的

- ✅ Step 1 - ReviewPage-RSDC：以 asd-ste 為 `skill-groups/common/skills/asd-ste/references/ReviewPage-RSDC.md` 產生 STE 草稿，使用者在審核頁審核，通過後取代原檔；`check_ste.py --ste` 是 PASS；以 chinese skill 改中文版，`check_parity.py --en --tw` 與 `diff_md.py --verify` 是 0 failure；以 `depends_on.py record` 重記 RSDC-Standard.md、data-types.md、template 與兩個 STE 連結；`check_rsdc.py --rsdc` 沒有 STE 的 WARN，也沒有共用句子的 WARN；結果記在 `7. 日誌` 當天的 topic，再 commit。
- ✅ Step 2 - Home-RSDC：以 asd-ste 為 `skill-groups/common/skills/imp-home/references/Home-RSDC.md` 產生 STE 草稿，使用者在審核頁審核，通過後取代原檔；`check_ste.py --ste` 是 PASS；以 chinese skill 改中文版，`check_parity.py --en --tw` 與 `diff_md.py --verify` 是 0 failure；以 `depends_on.py record` 重記 RSDC-Standard.md、data-types.md、template 與兩個 STE 連結；`check_rsdc.py --rsdc` 沒有 STE 的 WARN，也沒有共用句子的 WARN；結果記在 `7. 日誌` 當天的 topic，再 commit。
- ✅ Step 3 - SkillCompiler-RSDC：以 asd-ste 為 `skill-groups/common/skills/compile-skill/references/SkillCompiler-RSDC.md` 產生 STE 草稿，使用者在審核頁審核，通過後取代原檔；`check_ste.py --ste` 是 PASS；以 chinese skill 改中文版，`check_parity.py --en --tw` 與 `diff_md.py --verify` 是 0 failure；以 `depends_on.py record` 重記 RSDC-Standard.md、data-types.md、template 與兩個 STE 連結；`check_rsdc.py --rsdc` 沒有 STE 的 WARN，也沒有共用句子的 WARN；結果記在 `7. 日誌` 當天的 topic，再 commit。
- ✅ Step 4 - 對 3 份再跑一次 `5. 驗證` 的檢查，結果寫在 `5. 驗證`。

## 5. 驗證

- 3 份的 `check_ste.py --ste` 都是 PASS；中文版的 `check_parity.py` 與 `diff_md.py --verify` 都是 0 failure。
- check-rsdc 對 3 份都沒有 STE 的 FAIL，也沒有共用句子的 WARN。
- 2026-11-28 的結果（Step 4），表 2：

**表 2：3 份 RSDC 的檢查結果**

| RSDC | `check_ste.py --ste` | `check_parity.py` | `diff_md.py --verify` | `check_rsdc.py --c4` | `check_rsdc.py --tw` | `depends_on.py check` |
| --- | --- | --- | --- | --- | --- | --- |
| ReviewPage-RSDC | PASS | 0 failure | 0 failure | PASS，1 WARN（Python 3.9 讀成節號，舊檔就有） | PASS，1 WARN（術語譯成中文） | UNCHANGED，5 個 |
| Home-RSDC | PASS | 0 failure | 0 failure | PASS，2 WARN（第 1 章的 `file://`、C4 沒有 Mount module，舊檔就有） | PASS，1 WARN（術語譯成中文） | UNCHANGED，5 個 |
| SkillCompiler-RSDC | PASS | 0 failure | 0 failure | PASS，2 WARN（C4 沒有 Credentials 與 Step outputs、Compiled Script 沒有拆開，舊檔就有） | PASS，2 WARN（術語譯成中文、舊形式的清單項目） | UNCHANGED，5 個 |

- 3 份都沒有 STE 的 WARN 或 FAIL，也沒有共用句子的 WARN。

## 6. 知識

—

## 7. 日誌

### 2026-11-21

#### 當天摘要

- 提出
  - [[Task 161]] 選了做法 A，拆成 5 個 sub task，本檔是其中之一。

#### 當天成果

- 狀態：尚未開始——[[Task 161]] 選了做法 A，本 sub task 還沒開始。
- 本檔記下 Goal、做法與驗證；還沒有本 task 的 commit。

### 2026-11-27

#### 當天摘要

- [[Task 174]] 查到的 CHANGED
  - 4 組 pair 對 RSDC-Standard.md、data-types.md（MermaidView 是 DFD.md）與 template 報 CHANGED，留給本 task 在改成 STE 之後重記；Goal 的第 3 項補上這兩個檔。
- 收到 [[Task 161.4]] 的結果
  - template 原樣照抄的行帶著用字 WARN 也不改；`Technical words:` 行只列這份文件用到的字。
  - 兩個 STE 連結以 `depends_on.py record` 記下，每個連結一條指令；`check_parity.py` 用 `--en` 與 `--tw`。
- 開始：收集資料、問問題、寫「要做的」
  - 4 份都沒有通過 `check_ste.py --ste`（表 1）；使用者回答 6 個問題：仍用 asd-ste，順序 ReviewPage、Home、SkillCompiler，一份一份審核。
  - MermaidView-RSDC 與 `STE_FAILS` 移到 [[Task 141]]；Goal 改成 3 份，「要做的」寫成 4 個 step。
- Step 1：ReviewPage-RSDC 的草稿與審核頁
  - asd-ste run 261127.1 寫出草稿，`check_ste.py` 跑 8 次後 exit 0；chinese run 261127.25 寫出中文版，`check_parity.py` 0 failure；審核頁有 24 個 item。

#### 當天成果

- 狀態：進行中——Step 1 的 ReviewPage-RSDC 草稿與中文版已寫好，審核頁已建好，等使用者審核。
- commit 40370c6a、100a7ac8 與 baff6dca；草稿與它的中文版還沒 commit。

### 2026-11-28

#### 當天摘要

- Step 1 完成：ReviewPage-RSDC 改成 STE
  - 使用者審核通過，2.8 的 darker 依使用者的選擇保留為技術字；取代原檔、重記三個依賴，各項檢查通過。
- Step 2：Home-RSDC 改成 STE
  - asd-ste run 261128.1 與 chinese run 261128.4 寫出草稿與中文版；覆寫了 Task 158 的 chinese run record 261128.1，Task 158 重建了它。
  - 審核頁改成短標題、一句一個 sub item、英文引文後加中文；`make_review.py` 只給沒有 sub item 的項目方框；這兩項寫進 asd-ste 的 Step 6 規則。
  - 4 個 `[x]` 把 failure 改回技術字；取代原檔、重記，各項檢查通過。
- Step 3：SkillCompiler-RSDC 改成 STE
  - asd-ste run 261128.2 與 chinese run 261128.9 寫出草稿與中文版；8 個 `[x]` 把 guess、pass 與 fail 改回技術字。
  - 取代原檔、重記三個依賴，gen-rsdc-skill 與 compile-skill 的 README 與中文版也重記它。
- Step 4：再檢查 3 份
  - 3 份的各項檢查都通過，結果寫在 `5. 驗證` 的表 2。

#### 當天成果

- 狀態：完成——3 份 RSDC 與中文版都改成 STE，Step 4 再檢查一次都通過；MermaidView-RSDC 在 [[Task 141]] 做。
- ReviewPage-RSDC、Home-RSDC 與 SkillCompiler-RSDC 與中文版都是 STE，結果見 `5. 驗證` 的表 2。
- asd-ste 的 Step 6 規則與 `make_review.py`：審核頁每項只有短標題，下面一句一個 sub item，英文引文後加中文，只有 sub item 有方框。
- commit：`992b4197` Step 1 完成、`743db2d7` 有 sub item 的項目沒有方框、`fdeabc08` 與 `e45dbfa3` Step 6 規則、`db638542` Step 2 完成、`31114d88` Step 3 完成，以及本次的 Step 4 與完成；這些 commit 都只在本機的 repository。
