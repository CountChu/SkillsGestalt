# Types of Data

> [[ASD-STE100_ISSUE9.pdf]]  `2026-11-16`  `d1f4ea9e7cd6`
> [[ste-custom]]  `2026-11-26`  `d1d54608901b`

> 本檔案以 ASD-STE100 Simplified Technical English（STE）第 9 版寫成。
> 技術用字：reader。

本文件寫出三種資料，以及資料在 system 中移動時要檢查的缺陷。
每一份說明資料如何移動的文件，都引用本文件，只說明它如何呈現這些項目。
在本文件中，寫入者是 system 中寫入一項資料的部分，讀取者是讀取它的部分。

# The Three Types

每一項資料都屬於三種之一，而且只屬於一種：

- **record**：由某個寫入者寫入、而且在寫入它的那次執行之後，system 仍會保留的資料。
  record 只指 system 會保留的資料。
- **external input**：來自 system 外部的來源、而且在一次執行結束之後仍然存在的資料。
  一個例子是 system 只讀取的檔案。
  system 中沒有任何寫入者寫入 external input。
  system 外部的 role 可以在兩次執行之間手動修改它。
  - **例外：前一次執行的 record。**
    一次執行可以讀取 system 前一次執行所寫的 record，例如從那次執行的結果開始。
    這次執行只讀取這份 record 時，對這次執行來說，它是 external input。
    這次執行中沒有任何寫入者寫入它。
    呈現資料怎麼流動的文件，必須說明前一次執行的哪個寫入者寫了這份 record，以及這次執行怎麼找到它。
- **one-run data**：只在一次執行期間存在的資料。
  它屬於哪一種，不取決於它的來源：可以是 caller 提供的 request，也可以是 system 交回的結果。

# What Counts as a Defect

- **一份 record 有不止一個寫入者。**
  每一份 record 都有一個寫入者，而且只有一個。
  必要時，把一份 record 拆成幾份各有一個寫入者的 record。
  如果一份 record 有兩個寫入者，一個寫入者可能再次運作，抹掉另一個寫入者的結果。
  system 不會告訴你這件事。
  - **例外：幾個寫入者輪流修改的 record。**
    有些寫入者可以輪流修改同一份 record。
    這時，第一個之後的每一個寫入者，都會讀取這份 record，也會寫入它。
    因此，每一個寫入者都在前一個寫入者留下的 record 上增補，不會抹掉它的任何部分。
    這份 record 不算缺陷。

    第一個寫入者也讀取這份 record 時，這份 record 在這次執行開始之前就已存在。
    排在第一個寫入者之前的讀取者，也可以讀取這份 record。
    那個讀取者讀到的是它找到這份 record 時的狀態，而不是後面的寫入者所寫入的資料。

    這種 record 會造成一個問題。
    當它的第一個寫入者再次運作時，它會把其他寫入者的工作再做一次。
    因此，說明資料如何移動的文件，必須說明這種情況下的處理程序：
    - 第一個寫入者在取代這份 record 之前，先取得核准。
    - 或者，其他寫入者再次運作。
- **資料沒有來源。**
  讀取者讀取的每一份資料，都必須有來源，依它的種類而定：
  - external input：它的來源在 system 外部。
  - record：由 system 中的某個寫入者寫入。
  - one-run data：由 system 中的某個寫入者寫入，或由 system 外部的 role 提供。

  如果 record 或 one-run data 沒有這樣的來源，system 的任何部分與任何 role 都不會產生它。
  要到資料第一次缺少時，你才會發現這個錯誤。
