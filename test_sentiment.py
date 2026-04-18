import requests
import json

# 如果你的 Streamlit 应用没有暴露 API，可以调用智谱 API 直接测试
# 但这里模拟直接调用你的分析函数（需要将分析逻辑抽成独立函数）
# 或者你可以在本地用 Python 直接调用函数

# 以下为模拟测试，实际使用时请替换为你的 API 端点或函数调用

def test_sentiment(review):
    # 这里直接调用你的 analyze_sentiment 函数（需先导入）
    # 假设你已经将 analyze_sentiment 写在单独模块中
    from app import analyze_sentiment
    import json
    result_str = analyze_sentiment(review)
    # 提取 JSON
    start = result_str.find("{")
    end = result_str.rfind("}") + 1
    if start != -1 and end != 0:
        data = json.loads(result_str[start:end])
        return data.get("sentiment"), data.get("reply")
    else:
        return "error", "解析失败"

test_cases = [
    ("这个产品质量太好了，包装也很精美，下次还会回购！", "positive"),
    ("垃圾！发货慢，客服态度差，再也不会买了。", "negative"),
    ("东西还行，对得起这个价格吧。", "neutral"),
]

for review, expected in test_cases:
    sentiment, reply = test_sentiment(review)
    print(f"评论: {review[:30]}... | 预期: {expected} | 实际: {sentiment} | 回复: {reply}")