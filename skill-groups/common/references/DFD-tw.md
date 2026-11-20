# DFD

> [[ASD-STE100_ISSUE9.pdf]]  `2026-10-13`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-15`  `d7c1ecdbb1c5`
> [[data-types]]  `2026-11-16`  `fd7ca95c5d9f`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：agent、black、blue、box、caller、catalog、cylinder、defect、diagram、document、dotted arrow、dotted line、double-edged box、flag、hexagon、legend、line、mermaid、operating system、parallelogram、parameter、process、query、request、section、setting、skill、table、two-headed arrow、user、writer。

DFD（data flow diagram，資料流程圖）表示資料如何在一個流程的各個 process 之間移動。
本文件列出所有 DFD 都相同的項目。
這些項目是形狀、線，以及 DFD 如何畫出資料的種類與要檢查的兩種缺陷。
[data-types.md](data-types.md) 寫出資料的種類與缺陷。
因此，每一份畫出 DFD 的文件都引用本文件，不再重新列出這些項目。
為某一種流程訂定規則的那一節，也會說明該流程必須包含的項目。

# Types of Data

DFD 畫出的每一份資料，都屬於三種之一，而且只屬於一種：record、external input 或 one-run data。
[data-types.md](data-types.md) 寫出這三種。

- DFD 的線表示哪些資料會進入 record。
  如果 record 也可以是 system 不保留的資料，線就無法表示 system 保留哪些資料。
- 沒有任何 process 寫入 external input，DFD 也會表示這一點。

# Shapes

- 每一種資料各有不同的形狀，每一個 **process** 則有第四種形狀。
  process 是一個工作單位，不是作業系統的行程。
- role 與 system 互動，但不是 system 的一部分。
  例如 caller，以及手動修改 input 的人。
  DFD 以第五種形狀畫出 role，並標出 role 讀取的資料與它提供的資料。
  如果 DFD 沒有畫出 role，交給 role 的產出在圖上就沒有終點。
  同樣地，role 提供的 input 在圖上也沒有來源。
- **執行 RSDC 系統程式的 process 有第六種形狀。**
  例如 skill 裡執行某個系統程式的 step。
  DFD 不畫那個程式在系統裡讀寫的資料。
  那個系統的 RSDC 在它的讀寫表裡寫出這些資料，圖例引用那張表。

# Lines

- 實線搬移資料。
  雙頭箭頭是一個 process 既讀取、也寫入的資料。
- 實線有兩種顏色，這兩種資料各用一種：
  1. process 寫入 record，或用來組成 record 某一部分的資料。
  2. 停在接收它的 process 或 role 的資料。
     例如一個不寫入任何資料的檢查所讀取的資料。

  只控制 process 如何運作的資料，屬於第二種。
  例如，參數或設定就是第二種的資料。
  即使那個 process 會寫入 record，這條規則也一樣適用。
- 虛線不搬移資料。
  它只表示順序，或一個人手動做出的變更。
- 一條線是流程運作時移動的資料。
  一份文件引用另一份文件時，沒有資料移動。
  因此，DFD 不在這兩份文件之間畫線。
  如果 DFD 在那裡畫了線，這條線就表示有 process 讀取資料，但其實沒有 process 讀取它。
  於是讀這張 DFD 的人或 agent 會去找根本不存在的資料。
- 圖的下方有一段圖例，說明每一種形狀與每一種線。

# Example

這個例子是一個在目錄中尋找資料的 system。
system 在目錄中為使用者的查詢找出結果。
system 也會計算每一次查詢。
下面的圖使用 mermaid，形狀與顏色和所有 DFD 的一致：

```mermaid
flowchart TB
    USER{{"User"}}
    EDITOR{{"Editor"}}
    QUERY>"Query"]
    CAT[/"Catalog"/]
    SET[/"Settings"/]
    RES>"Results"]
    HITS[("Search counts")]

    USER --> QUERY
    QUERY --> S1(["Search"])
    CAT --> S1
    S1 --> RES
    RES --> USER
    QUERY --> S2(["Count the search"])
    SET --> S2
    S2 <--> HITS
    EDITOR -.-> CAT

    linkStyle 0,5,7 stroke:#2563eb,stroke-width:2.5px
```

圖的讀法：

- 平行四邊形是 external input：Catalog 與 Settings。
- 旗形是 one-run data：Query 與 Results。
- 圓柱 Search counts 是 record。
- 圓角方框是 process：Search，以及 Count the search。
- 執行 RSDC 系統程式的 process 是雙邊框 `[["…"]]`，範例裡沒有這種 process。
- 六角形是 system 外部的 role。
  User 提供 Query，並讀取 Results。
  Editor 手動修改 Catalog。
- 實線箭頭搬移資料。
  雙頭箭頭是 Search counts，Count the search 既讀取、也寫入它。
- 藍色箭頭搬移會進入 record 的資料。
  Query 從 User 進入 Count the search，成為 Search counts 的一部分。
  黑色箭頭搬移停在接收它的 process 的資料。
  其中一條黑色箭頭，把同一個 Query 搬進 Search，而 Search 不保留任何資料。
  另一條黑色箭頭搬移 Settings，它只控制 Count the search 如何運作。
  即使 Count the search 會寫入 record，這條箭頭仍是黑色。
- 虛線箭頭不搬移資料。
  它是 Editor 手動做出的變更。

# What Counts as a Defect

[data-types.md](data-types.md) 寫出要檢查的兩種缺陷。
DFD 這樣畫出它們：

- **一份 record 有不止一個寫入者**：有兩個以上 process 的線寫入這份 record。
  這份 record 與第一個寫入者之後的每一個 process 之間，都有一條雙頭箭頭時，就不算缺陷。
  這時，這些 process 是輪流修改這份 record。
- **資料沒有來源**：某個 process 讀取的資料不是 external input，而且沒有任何線從 role 或 process 進入這份資料。
