import streamlit as st
from dotenv import load_dotenv
import os
from openai import OpenAI

# Load env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# ---------------- UI ---------------- #

st.set_page_config(page_title="LinkedIn Post Generator", page_icon="💼")

st.title("💼 LinkedIn Post Generator")
st.markdown("### ✨ Create powerful LinkedIn posts using Gen AI")
st.caption("Custom tone • Structured output • Ready to post")

st.divider()

# ---------------- Inputs ---------------- #

topic = st.text_input("💡 Main Topic", placeholder="e.g. Hackathon Experience")

subtopic = st.text_input("🔎 Subtopic / Context (optional)", placeholder="e.g. What you learned, team experience")

tone = st.text_input(
    "🎯 Describe tone (custom)",
    placeholder="e.g. professional, storytelling, bold, emotional, witty"
)

st.divider()

# ---------------- Button ---------------- #

if st.button("🚀 Generate Post"):

    if topic.strip() == "":
        st.warning("⚠️ Please enter at least a topic")
    else:

        prompt = f"""
You are an expert LinkedIn content creator.

Write a highly engaging LinkedIn post.

Main topic: {topic}
Subtopic/context: {subtopic}
Tone/style: {tone}

Structure:
- Strong hook (first 2 lines scroll-stopping)
- Short readable paragraphs
- 3-5 bullet point insights
- Personal reflection
- Call to action
- Relevant hashtags

Make it human, authentic, and not generic.
"""

        with st.spinner("⏳ Generating your post..."):

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            result = response.choices[0].message.content

        st.divider()

        # ✅ ONLY SHOW COPY BOX (no duplicate text)
        st.subheader("📋 Copy your post below:")
        st.code(result)

        st.success("✅ Post generated successfully!")