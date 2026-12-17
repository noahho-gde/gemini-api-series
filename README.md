# Gemini API 實作系列

我是林威宇，正在往 Google Developer Experts（GDE）AI 方向累積公開作品。
這個 repo 放 Gemini API 系列文章的可跑範例：一篇文章，一個範例，簡單明瞭。

學習紀錄每天更新在 Facebook，系列文章整理每週重點，這裡放能實際跑的程式。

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
