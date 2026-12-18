# Gemini API 實作系列

大家好，我是 Noah Ho，目標是成為 Google Developer Experts（GDE）AI 專家。

我會寫程式，正在深入學習 Gemini API。參考前輩的路徑，我知道 GDE 不是先申請，而是先累積公開作品、系列文章和社群演講，被看見，推薦才會來。

所以我每天記錄學習、每週寫系列文並放 GitHub 範例，之後進 GDG 社群演講，一步一步往目標前進。歡迎一起交流 Gemini API 和 GenAI。

## 範例

| # | 主題 | 範例 | 狀態 |
|---|------|------|------|
| 01 | 模型怎麼選、參數怎麼調 | [`examples/01-model-selection/`](examples/01-model-selection/) | 已備，實驗結果待實際呼叫 API 後補上 |

接下來預計：Prompt 設計、Structured Output、Function Calling、多模態、RAG、Agent。

## 怎麼跑

```bash
pip install -U google-genai
export GEMINI_API_KEY=your_api_key_here
python examples/01-model-selection/thinking_level_experiment.py
```

## 原則

- 選模型不是選最貴，是選夠用：大量簡單工作用 Flash-Lite，寫程式與多步驟推理用 Flash。
- 先寫清楚 Prompt，再慢慢調參數。
- 範例沒實際跑過之前，不宣稱已驗證；跑完會把結果補進對應文章。
