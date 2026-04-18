import streamlit as st
import os
from zhipuai import ZhipuAI
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ZHIPUAI_API_KEY")
if not api_key:
    st.error("请在 .env 文件中设置 ZHIPUAI_API_KEY")
    st.stop()

client = ZhipuAI(api_key=api_key)

st.set_page_config(page_title="商品评论情感分析")
st.title("📊 商品评论情感分析助手")

def analyze_sentiment(review: str):
    prompt = f"""你是一个电商营销助手。请分析以下商品评论的情感倾向，并给出回复建议。

评论：{review}

请输出 JSON 格式，包含：
- sentiment: "positive" / "neutral" / "negative"
- reply: 针对该评论的回复建议（20字以内）

只输出 JSON，不要其他解释。"""
    response = client.chat.completions.create(
        model="glm-4-flash",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content

review_text = st.text_area("请输入商品评论", height=150)
if st.button("分析情感"):
    if review_text.strip():
        with st.spinner("分析中..."):
            result = analyze_sentiment(review_text)
            # 提取 JSON（简单处理）
            import json
            try:
                start = result.find("{")
                end = result.rfind("}") + 1
                if start != -1 and end != 0:
                    data = json.loads(result[start:end])
                    sentiment = data.get("sentiment", "未知")
                    reply = data.get("reply", "")
                    st.success(f"情感倾向：{sentiment}")
                    st.info(f"回复建议：{reply}")
                else:
                    st.error("解析失败，请重试")
            except:
                st.error("解析失败，请重试")
    else:
        st.warning("请输入评论")