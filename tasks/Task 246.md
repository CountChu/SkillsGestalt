# Task 246 - task-band 支援 spike：footer 的 Spike 行顯示在 band 上

**Status**：
- 完成——task-band 讀 footer 的 Spike 行與 session 標題的 spike，以 🧪 與 `spikes/{yymmdd}.md` 的標題顯示；`/reload-plugins` 之後在 band 上看到 `🧪 Spike 261214.1 - …`。

**Goal**：
- task-band 也顯示 spike：footer 的 `> - Spike {yymmdd}.{N} - <title>（<work>）` 行，與 session 標題裡的 `Spike {yymmdd}.{N}`。
  - spike 的標題從 `spikes/{yymmdd}.md` 的標題讀，讀不到時用 footer 的。

**Raised**：
- 2026-12-14，使用者要 task-band 支援 spike。

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 158.6]] - git hook：commit 的開頭、只 commit 自己的 hunk 與 pre-commit 檢查 | 它的 hooks.md 以 task-band 的 commit 當例子。 |

## 1. 背景

- task-band 是 `mods/task-band` 的 mod：在 prompt 上方的 band 顯示 session 所在的 sidebar section，與上一個回覆做的 task。
- AGENTS.md 的 footer 也有 spike 的行，`> - Spike {yymmdd}.{N} - <title>（<work>）`，但 task-band 只認 `Task N`，所以只做 spike 的回覆不會顯示在 band 上。

### 白話說明

回覆做的是 spike 時，band 也要顯示它。
一句話：task-band 認得 footer 的 Spike 行。

## 2. 結論

- task-band 顯示 footer 裡第一個有做的 task 或 spike；spike 以 🧪 開頭，標題從 `spikes/{yymmdd}.md` 讀。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ task-band 怎麼讀 footer 與 session 標題。

### 收集的資料

- `hooks/register.tsx` 以 `TASK_LINE` 讀 footer 的 Task 行，以 `TITLE_TASK` 讀 session 標題；標題與狀態圖示從總表的表 3 讀，存在 `known`，key 是 task 的編號。

### 要問使用者的問題

- ✅ task 與 spike 都有做時顯示哪個；spike 的格式與標題來源；session 標題的 spike；要不要開 task；怎麼驗證。

### 使用者的回答

- 顯示 footer 裡第一個有做的行：task 的行在前，spike 算進 `+N`；只有 spike 時顯示 spike。
- 格式是 `🧪 Spike {yymmdd}.{N} - <title>`。
- 標題從 `spikes/{yymmdd}.md` 的 `## {yymmdd}.{N} - <title>` 讀，讀不到用 footer 的。
- session 標題裡有 `Spike {yymmdd}.{N}` 時，第一個 footer 之前也顯示；兩個都有時取 Task。
- 開本 task；改 README，跑 `claude plugin validate`，`/reload-plugins` 之後在 band 上看。

## 4. 要做的

- ✅ Step 1 - `register.tsx` 與 `types/index.d.ts` 認得 Spike 行與 session 標題的 spike；`known` 以 `Spike {yymmdd}.{N}` 存 spike，task 照舊以編號存。
- ✅ Step 2 - README 跟著改；`claude plugin validate mods/task-band` 通過。
- ✅ Step 3 - `/reload-plugins` 之後，一個只做 spike 的回覆讓 band 顯示 🧪 與 spike 的標題；結案。

## 5. 驗證

- `claude plugin validate mods/task-band` 通過，只有沒有 author 的警告。
- footer 的 Spike 行與 spike 標題的 regex 以 node 試過：讀出 261214.1 的標題，`只提到，未動` 的行也分得出來。
- band 上顯示 `🧪 Spike 261214.1 - …`。
  - 結果：使用者 `/reload-plugins` 之後，一個只有 Spike 261214.1 的 footer 讓 band 顯示了它。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

- mod 的一般改動：多認一種 footer 行。

## 7. 日誌

### 2026-12-14

#### 當天摘要

- 開 task 與改 mod
  - 問了兩輪 6 題，都選建議；`register.tsx` 與 `types/index.d.ts` 認得 Spike 行與 session 標題的 spike，README 跟著改。
  - validate 通過；沒有 tsc，所以沒做型別檢查。
- 驗證與結案
  - 使用者 `/reload-plugins` 之後，只有 Spike 261214.1 的 footer 讓 band 顯示 `🧪 Spike 261214.1 - …`。

#### 當天成果

- 狀態：完成——task-band 讀 footer 的 Spike 行與 session 標題的 spike，以 🧪 與 `spikes/{yymmdd}.md` 的標題顯示；`/reload-plugins` 之後在 band 上看到 `🧪 Spike 261214.1 - …`。
- commit：12e2c0c0，與結案的 commit。
