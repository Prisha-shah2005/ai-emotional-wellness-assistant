import streamlit as st
from src.predict import predict

st.set_page_config(page_title="AI Wellness Assistant")

st.title("🧠 AI Emotional Wellness Assistant")

user_input = st.text_area("💬 How are you feeling today?")

if st.button("Analyze"):
    if user_input.strip():
        result = predict(user_input)

        st.success("✅ Analysis Complete")

        st.markdown(f"### 🧠 Emotion: `{result['emotion']}`")

        # 🔥 SAFE INTENSITY DISPLAY
        try:
            intensity_val = float(result["intensity"])
            st.markdown(f"### 🔥 Intensity: `{round(intensity_val, 2)}`")
        except:
            st.markdown(f"### 🔥 Intensity: `{result['intensity']}`")

        st.markdown("### 💡 Recommendation")
        st.info(result["action"])

        st.markdown(f"### ⏱ When: `{result['timing']}`")

    else:
        st.warning("⚠️ Please enter something")