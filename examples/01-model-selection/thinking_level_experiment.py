"""Day 2 小實驗：同一題用 thinking_level low / high 各跑一次。

對應系列文第 1 篇「模型怎麼選、參數怎麼調」。
用法（不把金鑰寫進程式）：
    export GEMINI_API_KEY=your_api_key_here
    python thinking_level_experiment.py

預期學到的：簡單題目 low 可能就夠了，high 只是多花思考 token 和時間；
這正是 Day 2 的重點：先選夠用的，再調 thinking_level。
"""
import os
import time

from google import genai
from google.genai import types

MODEL = "gemini-3.8-flash"
PROMPT = "用繁體中文解釋什麼是遞迴，舉一個生活例子。"


def ask(client, thinking_level):
    start = time.perf_counter()
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPT,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_level=thinking_level),
        ),
    )
    seconds = time.perf_counter() - start
    usage = response.usage_metadata
    return {
        "level": thinking_level,
        "seconds": round(seconds, 1),
        "thinking_tokens": (usage.thoughts_token_count or 0) if usage else 0,
        "output_tokens": (usage.candidates_token_count or 0) if usage else 0,
        "total_tokens": (usage.total_token_count or 0) if usage else 0,
        "answer": response.text or "",
    }


def main():
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("請先設定 GEMINI_API_KEY 再跑")

    client = genai.Client()
    results = []
    for level in ("low", "high"):
        result = ask(client, level)
        results.append(result)
        print(f"\n===== thinking_level={level} =====")
        print(f"時間：{result['seconds']} 秒")
        print(f"思考 token：{result['thinking_tokens']}，回答 token：{result['output_tokens']}，合計：{result['total_tokens']}")
        print(f"回答字數：{len(result['answer'])}")
        print(result["answer"])

    low, high = results
    print("\n===== 對照表（填進今晚 Day 2 貼文的心得就好）=====")
    print(f"low：{low['seconds']} 秒，思考 {low['thinking_tokens']} token，回答 {low['output_tokens']} token")
    print(f"high：{high['seconds']} 秒，思考 {high['thinking_tokens']} token，回答 {high['output_tokens']} token")
    print("如果兩版答案差不多，代表這題 low 就夠了；只有難題才值得開 high。")


if __name__ == "__main__":
    main()
