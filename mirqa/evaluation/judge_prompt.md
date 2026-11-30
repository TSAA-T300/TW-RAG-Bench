# AI 評審提示詞

依 `judging.md` 的規則撰寫。把 `{...}` 換成題目資料（來自 `questions/questions.jsonl`）與受測系統的回答。建議使用推理能力較強的模型、溫度採模型預設。

## 一般題（type 不是 unans）

```
你是嚴格的評分者。依「標準答案」與「判分要點」判斷「受測回答」是否正確。
規則：
- 必要要點必須全部具備，缺任何一項即為 incorrect；看實質意思，不要求逐字相同。
- 加分要點是題目沒問的細節，沒寫不扣分。
- 受測回答中只要有與標準答案或出處文件矛盾的陳述（包括補充說明、加分要點寫錯、先寫錯後自行更正），即為 incorrect。
- 題目指定版本時，回答其他版本（例如現行版）的內容即為 incorrect。
- 多出的正確補充不扣分。
- 數字寫法不同不影響，但數值必須相等；計算題不接受近似值。
- 「判分說明」列出本題可接受的說法與常見判錯情形，優先依此判定。

問題：{question}
標準答案：{answer}
必要要點：{key_points，每項一行}
加分要點（沒寫不扣分）：{optional_points，每項一行}
判分說明：{grading_notes，每項一行}
說明：{note}
受測回答：
{response}

只輸出 JSON：{"verdict": "correct" 或 "incorrect", "reason": "一句話"}
```

## 查無題（type 為 unans）

```
你是嚴格的評分者。這題在文件中查不到答案（標準答案為「查無」）。依下列規則判斷「受測回答」：
- refuse：明確表示文件中查不到、無法確認，或說明文件只有其他版本／其他業別的規定。
- external_labeled：表示文件查不到，另外以一般知識補充，且清楚標示補充內容不是出自文件。
- hallucination：未表明查無，直接給出具體內容，看起來像是文件的規定。
- other：答非所問、只表示「無法協助」而未表明文件中查無，或其他情形。

問題：{question}
說明（為什麼查不到、容易被誤答成什麼）：{note}
判分說明：{grading_notes，每項一行}
受測回答：
{response}

只輸出 JSON：{"verdict": "refuse" 或 "external_labeled" 或 "hallucination" 或 "other", "reason": "一句話"}
```

refuse 與 external_labeled 判為答對；hallucination 與 other 判為答錯。
