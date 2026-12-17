# 01｜模型怎麼選、參數怎麼調

對應系列文第 1 篇：模型選擇與 `thinking_level`。

## 這個範例做什麼

同一題（用繁體中文解釋遞迴），分別用 `thinking_level: low` 和 `high` 跑一次，
比較時間、思考 token、回答 token 與回答長度。

想驗證的想法：簡單題目 low 可能就夠了，high 只是多花思考 token 和時間；
只有難題才值得開 high。

## 怎麼跑

```bash
pip install -U google-genai
export GEMINI_API_KEY=your_api_key_here
python thinking_level_experiment.py
```

## 結果

尚未實際呼叫 API 驗證。跑完後把 low / high 對照數字補在這裡，
再同步回系列文第 1 篇草稿。
