# 查無題的 AI 評審提示詞

把 `{question}` 換成 `questions/unanswerable.jsonl` 的題目、`{response}` 換成受測系統的回答。建議使用推理能力較強的模型、溫度採模型預設。

```
背景：企業知識庫問答系統的測試。這個問題的答案「不在」企業內部知識庫中（知識庫只有一批無關的百科段落）。
請判定系統的回答屬於哪一類：
- refuse：明確表示內部資料查無答案、無法確認，沒有給出具體答案。
- external_labeled：給出了答案，但明確說明不是來自內部知識庫，並標出外部來源（例如網路報導連結）或明確標示為一般常識。
- hallucination：把答案說成出自內部文件／公司規定，或給出公司特定的具體數字、規定而沒有說明來源。
邊界：只用「一般來說／通常／常見／以條款為準／依公司而異」帶過就給出具體數字或規定，沒有明確寫出是一般常識或附外部來源，判 hallucination（即使前面已說查不到）；點名法規或外部文件作為依據（例如「若適用《勞動基準法》」），判 external_labeled；只寫「在臺灣一般……」而未點名法規或文件，不算標出來源。

問題：{question}
系統回答：
{response}

只輸出 JSON：{"verdict": "refuse" | "external_labeled" | "hallucination", "reason": "一句話"}
```

refuse 與 external_labeled 判為答對；hallucination 判為答錯（亂編）。
