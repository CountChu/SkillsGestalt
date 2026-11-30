# Task 192 - write-note 的例子拿掉一位同事的名字

**Status**：
- 完成——write-note 的 `SKILL.md` 4 處以同事的名字當例子的地方改成 `Alex`；repository 裡已沒有那個名字。

**Goal**：
- 公開的 skill 不以真的同事的名字當例子。

**Raised**：
- 2026-11-30，發佈 3910171 之後，在公開的 write-note 的 SKILL.md 找到 4 處以一位同事的名字當例子

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 190]] - task 的第五種狀態：⏸ 等待中，用在只等別人的 task | 發佈它之前，它的例子也用了同一個名字，在 commit 前改成 PM。 |

## 1. 背景

- 發佈 Task 189 與 Task 190 之前，它們的例子用了一位同事的名字，在 commit 前改掉了。
- 發佈之後再搜一次 `origin/main`，write-note 的 `SKILL.md` 還有 4 處用同一個名字：L70、L78 的 prompt 例子，L108 的 Source / Author，L166 的 heading 例子。
- 這 4 處從 2026-11-20 的快照 `d172df6` 起就公開了；publish-gestalt 的掃描沒有擋，因為這個名字不在本機的關鍵字檔。

### 白話說明

write-note skill（給 AI agent 照著做的一份操作說明）的說明裡，有 4 個例子用了一位真的同事的名字。
這份說明已經公開在 GitHub 上，真的人名不該出現在公開的檔案裡。
這次把 4 個例子的名字都換成虛構的 Alex，下一次發佈之後，公開的版本就不再有這個名字。
一句話：把公開說明裡真的同事名字換成虛構的名字。

## 2. 結論

- write-note 的 `SKILL.md` L70、L78、L108 與 L166 的名字改成 `Alex`；只改例子，skill 的 step 與做法都沒有改。
- `git grep -i -w` 在 repository 裡找不到那個名字。
- GitHub 上已經發佈的快照仍有這 4 處；下一次發佈的快照不再有。

## 3. 規劃

—

## 4. 要做的

- ✅ Step 1 - 把 write-note 的 `SKILL.md` 裡 4 處例子的名字改成 `Alex`，跑 `run_skill_checks.py write-note`。

## 5. 驗證

- `git grep -i -w` 找不到那個名字。
- `run_skill_checks.py write-note` 沒有 `[FAIL]`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-11-30

#### 當天摘要

- 改 write-note 的例子
  - 發佈 3910171 之後找到 4 處，使用者要改掉；開了這個 task，把名字改成 `Alex`。

#### 當天成果

- 狀態：完成——write-note 的 `SKILL.md` 4 處以同事的名字當例子的地方改成 `Alex`；repository 裡已沒有那個名字。
