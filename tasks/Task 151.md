# Task 151 - check-skill 的 review page 加「白話解釋」按鈕

**Status**：
- 完成——按鈕、`plain` 欄位與 Step 4 的規定都已做好，並在 run 261119.18 試用；使用者決定不跑 `/check-skill check-skill`

**Goal**：
- check-skill 的 review page 上，每一筆 entry 都有「白話解釋」按鈕：
  - 按一下就展開一份用白話寫的解釋，有標題、表格、清單、粗體、code 與 code block。
  - 解釋由 Step 4 寫報告時先寫好，存在 entries.json 的 `plain` 欄位。

**Raised**：
- 2026-11-19，使用者在 [[Task 136.1]] 的 Step 9 裡請我白話解釋 run 261119.18 的 4.1，之後要求 review page 也有一個按鈕，產生同樣格式的解釋。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 136.1]] - imp-app 加 doc 指令，update 改成只改程式 | 使用者在它的 Step 9 裡提出這個需求；run 261119.18 用來試用 |
| [[Task 137]] - check-skill 與 check-rsdc 的報告在有 twin 時以中文為主 | 同樣是 check-skill 報告給使用者讀的方式 |

## 1. 背景

- check-skill 的 Step 4 把報告寫成 entries.json，由 [make_review.py](../skill-groups/common/skills/check-skill/scripts/make_review.py) 做成 review page，由 review_server.js 送出。
- review server 只讀寫檔案，自己不會寫解釋，所以解釋只能由 agent 寫。
- 原本的頁面只會畫粗體、inline code、清單與行號連結，不會畫表格、標題與 code block。

## 2. 結論

- [make_review.py](../skill-groups/common/skills/check-skill/scripts/make_review.py)：entry 可以有 `plain`，卡片上多一個「白話解釋」按鈕，按一下展開或收起；`plain` 以 Markdown 畫出標題、表格、code block、兩層清單、粗體、inline code 與行號連結；`plain` 不算進 entry key 的 hash，所以補上解釋不會讓已設的選擇不見；`plain` 裡的行號連結和其他文字一樣要通過檢查。
- check-skill 的 [SKILL.md](../skill-groups/common/skills/check-skill/SKILL.md) 與中文版：Step 4 給每一筆 entry 寫 `plain`，固定四段，必要時加第五段。
- run 261119.18 的 3 筆 entry 補上 `plain`，在瀏覽器裡按過按鈕，表格、code block 與標題都畫得出來。
- 使用者決定不跑 `/check-skill check-skill`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ review page 怎麼畫卡片與文字，review server 能做什麼。
- ✅ check-skill 的 README 的「When the Skill Is Changed」要求一起改什麼、跑什麼檢查。

### 收集的資料

- make_review.py 的 `blocks()` 只畫清單與段落，`inline()` 只畫粗體、inline code 與行號連結。
- entry 的 key 是 skill 編號、entry 編號與整筆 entry 內容的 hash；內容一改，已設的選擇就對不上。
- review_server.js 只讀寫 review-status.json，不讀 entries.json 的內容，所以不用改。
- README 要求：SKILL pair 一起改；改完跑 scan_skill、parity、`depends_on.py check` 與 `/check-skill check-skill`。

### 要問使用者的問題

- ✅ 白話解釋什麼時候產生。
- ✅ 要支援哪些格式。
- ✅ 記在哪個 task。
- ✅ 寫哪些部分。
- ✅ 要不要記進 CHANGES.md。
- ✅ 要不要先替 run 261119.18 補上解釋試用。

### 使用者的回答

- Step 4 寫報告時先寫好，按鈕只是展開。
- 標題、表格、清單、粗體、code 與 code block。
- 開一個新 task。
- 固定四段：一句話說這項在說什麼、背景、問題在哪、改法；decision entry 的改法是選項表；另一筆 entry 改到同幾行時加「套用時要注意」。
- CHANGES.md 記一筆。
- 先替 run 261119.18 的 3 項補上並重建頁面。

## 4. 要做的

- ✅ Step 1 - make_review.py 加 `plain`：驗證、Markdown 畫法、按鈕、樣式；hash 不算 `plain`；docstring 跟著寫。
- ✅ Step 2 - check-skill 的 SKILL.md Step 4 規定寫 `plain`；中文版走 chinese skill，跑 parity 與 `diff_md.py --verify`。
- ✅ Step 3 - CHANGES.md 記一筆。
- ✅ Step 4 - 替 run 261119.18 的 3 項補上 `plain`，重建 review page，在瀏覽器按按鈕確認。
- ✅ Step 5 - 跑 `/check-skill check-skill`，處理它找到的問題；結果記在日誌的一個 topic（使用者決定不跑）。

## 5. 驗證

- review page 的每張有 `plain` 的卡片都有按鈕，按一下展開，表格、code block、標題與連結都畫得出來。
  結果：通過；run 261119.18 的 3 張卡片，表格、code block、四個標題與行號連結都在。
- SKILL pair 的 parity 是 0 failure，`diff_md.py --verify` 通過，md-style 沒有差異。
  結果：通過；WARN 只剩 HEAD 原本就有的一個。
- check-skill 的 README 記錄的檔都是 UNCHANGED。
  結果：通過，9 項 UNCHANGED。
- `/check-skill check-skill` 沒有因這次改動而新增的 issue。
  結果：沒有跑，使用者決定不跑。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- review page 的 entry key 用整筆 entry 的 hash；以後加一個只是說明、不改變 entry 意思的欄位，要像 `plain` 一樣排除在 hash 之外。

## 7. 日誌

### 2026-11-19

#### 當天摘要

- 建立 task 與實作
  - 使用者在 [[Task 136.1]] 的 Step 9 要我白話解釋 run 261119.18 的 4.1，之後要 review page 有同樣的按鈕；問了 6 個問題，答案在「3. 規劃」。
  - make_review.py 加 `plain` 與 Markdown 畫法；`plain` 排除在 entry key 的 hash 之外。
  - check-skill 的 SKILL.md 與中文版照 chinese run 261119.92 改；「checked skill」兩邊都改成粗體後，parity 只剩 HEAD 原本的一個 WARN。
  - run 261119.18 的 4.1、6.1 與 6.2 補上 `plain`，重建 review page；CHANGES.md 記一筆。
- 結案
  - 使用者決定不跑 Step 5 的 `/check-skill check-skill`；Goal 刪掉那一條，驗證記為沒有跑。

#### 當天成果

- 狀態：完成——按鈕、`plain` 欄位與 Step 4 的規定都已做好，並在 run 261119.18 試用；使用者決定不跑 `/check-skill check-skill`
- review page 的卡片有「白話解釋」按鈕，`plain` 畫得出標題、表格、code block、清單、粗體、inline code 與行號連結（`3413733`）。
- check-skill 的 Step 4 與中文版規定每筆 entry 寫 `plain`；CHANGES.md 有一筆。
- `/check-skill check-skill` 沒有跑，所以沒有確認這次改動有沒有新增 issue。
