# Task 210 - SkillsGestalt 搬出 Dropbox：bundle 備份改用 config.local.yaml 的 gestaltBundle

**Status**：
- 完成——publish-gestalt 與 pull-gestalt 改寫到 `config.local.yaml` 的 `gestaltBundle`；這台電腦設成 Dropbox 原本的位置，並重做一次 bundle。

**Goal**：
- SkillsGestalt 搬到 `~/GitHub2027/SkillsGestalt` 之後，work branch 的歷史與 `archive/*` tag 仍有雲端備份。
  - publish-gestalt 與 pull-gestalt 的最後一步把 bundle 寫到 `config.local.yaml` 的 `gestaltBundle`，沒有這個鍵就不備份並告訴使用者。
  - 這台電腦的 `gestaltBundle` 是 Dropbox 原本的位置，並馬上重做一次 bundle。

**Raised**：
- 2026-12-03，使用者把 SkillsGestalt 從 Dropbox 搬到 ~/GitHub2027，publish-gestalt 與 pull-gestalt 寫在 repo 旁的 bundle 備份就不再同步到雲端

**Depends on**：
- —

**Related**：

| Task | Reason |
| --- | --- |
| [[Task 101]] - 讓 Dropbox 不同步 SkillsGestalt 的 .git | 它加了 bundle 備份，寫在 repo 旁的 `../SkillsGestalt.bundle`；本 task 改成讀 `gestaltBundle`。 |
| [[Task 92]] - 同一天再發佈時，保留較早的歷史 | 它讓 `archive/*` tag 不再改指；這些 tag 也只靠 bundle 備份。 |

## 1. 背景

- 2026-12-02，使用者把 SkillsGestalt 從 `~/Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt` 搬到 `~/GitHub2027/SkillsGestalt`，不在 Dropbox 裡。
- publish-gestalt 的 step 7 與 pull-gestalt 的 step 11 把 bundle 寫在 repo 旁的 `../SkillsGestalt.bundle`：以前在 Dropbox 裡，會同步到雲端；搬家後變成 `~/GitHub2027/SkillsGestalt.bundle`，沒有雲端備份。
- GitHub 上只有快照，沒有 m1 的歷史與 `archive/*` tag，所以這些只靠 bundle 備份。
- Dropbox 裡最後一份 bundle 是 2026-12-02 14:23 的。
- 刪舊目錄前的其他準備，這個 session 已經在 repository 之外做完：`~/.claude/settings.json` 的 hook、mods 與 Trusted repo 改成新路徑；Claude 的 memory 搬到新目錄的 project；新目錄與 `~/GitHub2027` 的 InvestFeed、InvestTrade、InvestForge 跑過 `gen_config.py`，`core.hooksPath` 與 `gestaltRoot` 都是新路徑。

### 白話說明

SkillsGestalt 的整個修改歷史，平常靠一個 bundle 檔（git 把整個 repository 打包成的一個檔）備份到 Dropbox 雲端。
repository 搬出 Dropbox 之後，這個檔照舊寫在 repository 旁邊，就不再上雲端。
這個 task 讓每台電腦在自己的設定檔寫出備份檔要放哪裡，這台電腦放回 Dropbox 原本的位置，並馬上重做一次。
一句話：repository 搬出 Dropbox 後，修改歷史仍備份到雲端。

## 2. 結論

- 做了什麼
  - publish-gestalt 的 step 7 與 pull-gestalt 的 step 11 讀 `config.local.yaml` 的 `gestaltBundle`，寫 bundle 到那裡；沒有就不備份並告訴使用者；說明改成 repo 不在 Dropbox 裡。
  - 這台電腦的 `config.local.yaml` 加 `gestaltBundle`，並重做一次 bundle。
  - `scripts/skill_tokens.py` 的 `WORKSPACES` 改成新路徑：SkillsGestalt 是本 session 改的，InvestForge 是另一個 session 改的，一起 commit；不改的話，hook 會略過新目錄的 session，不記它們的 token。
- 怎麼驗證
  - `check_chores.py` 給 PASS；bundle `is okay`，m1 是 `ff21de96`。
- 沒做的
  - 刪舊目錄由使用者自己做；舊位置的 InvestFeed、InvestFeed-local、InvestTrade 的 `gestaltRoot` 沒改。
  - 別台電腦要自己在 `config.local.yaml` 加 `gestaltBundle`。

## 3. 規劃

先收集足夠的資料，然後對使用者問問題，直到清楚要做的事；清楚之後，「要做的」才照它寫。

### 要收集的資料

- ✅ publish-gestalt 與 pull-gestalt 怎麼寫 bundle，Forge 的 chore 怎麼做。

### 收集的資料

- 兩個 chore 都把 bundle 寫在固定的 `../SkillsGestalt.bundle`；Forge 的 publish-forge 則讀 config 的 `publish.bundle`，沒有就跳過。
- `config.shared.yaml` 的每個 `{name}` 都要在每台電腦的 `config.local.yaml` 有值，否則 `gen_config.py` 停下；所以 `gestaltBundle` 不放進 `config.shared.yaml`，chore 直接讀 `config.local.yaml`，沒設的電腦才能跳過。

### 要問使用者的問題

- ✅ bundle 放哪裡、chore 怎麼知道路徑、沒設時怎麼做、鍵名、要不要馬上重做、說明怎麼改、commit 與 CHANGES.md。

### 使用者的回答

- 位置：Dropbox 原本的位置 `~/Library/CloudStorage/Dropbox/2-Areas-I/SkillsGestalt.bundle`。
- 路徑來源：`config.local.yaml` 的 `gestaltBundle`；沒有這個鍵時不備份，並告訴使用者。
- 改完馬上重做一次 bundle。
- chore 的說明改成 repo 不在 Dropbox 裡。
- 開本 task；一個 commit，No Forge change：Forge 用的是 `publish.bundle`，不受影響。

## 4. 要做的

- ✅ Step 1 - 收集資料，問完「要問使用者的問題」。
- ✅ Step 2 - 改兩個 chore，在 `config.local.yaml` 加 `gestaltBundle`，重做一次 bundle。

## 5. 驗證

- `check_chores.py` 給 PASS；`git bundle verify` 印出 `is okay`，`git bundle list-heads` 的 m1 是現在的 m1。
- 結果：通過；bundle 從 23037109 byte（2026-12-02 14:23）變成 23282258 byte（2026-12-03 00:34），m1 是 `ff21de96`。

## 6. 知識

### 適合寫成新 topic

—

### 適合併進現有 topic

—

### 不算知識

—

## 7. 日誌

### 2026-12-03

#### 當天摘要

- 開 task 與決定做法
  - 使用者準備刪掉 Dropbox 裡的舊 SkillsGestalt；刪之前要改的路徑，repository 之外的已在這個 session 改完。
  - 問了兩輪 8 題，使用者都選了建議，見「使用者的回答」。
- Step 2：改 chore 與重做 bundle
  - 兩個 chore 改讀 `gestaltBundle`；這台電腦設成 Dropbox 原本的位置，重做的 bundle `is okay`。
- 收尾：`skill_tokens.py`
  - `WORKSPACES` 的 SkillsGestalt 與 InvestForge 改成 `~/GitHub2027` 的路徑，一起 commit。

#### 當天成果

- 狀態：完成——publish-gestalt 與 pull-gestalt 改寫到 `config.local.yaml` 的 `gestaltBundle`；這台電腦設成 Dropbox 原本的位置，並重做一次 bundle。
