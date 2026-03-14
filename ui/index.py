import streamlit as st
import time
from app.emotion_detector import EmotionDetector
from app.tts_engine import TTSEngine


st.set_page_config(
    page_title="The Empathy Engine",
    page_icon="🎙️",
    layout="centered",
)


@st.cache_resource
def get_engines():
    return EmotionDetector(), TTSEngine()

detector, tts = get_engines()


st.title("The Empathy Engine")
st.markdown("Choose a preset message or type your own. The engine will detect the emotion and generate responsive speech.")

preset_options = {
    "HAPPY (Gold Medal)": "Oh my god, I got a gold medal in the global olympics! This is the best day of my life!",
    "NEUTRAL (Results Info)": "The results from the global olympics have been posted on the bulletin board.",
    "SAD/FRUSTRATED (Lost Match)": "I can't believe I lost the match after training so hard. This is completely unfair and frustrating.",
    "Custom (Type your own)": ""
}

selected_option = st.radio("Choose a message:", list(preset_options.keys()), index=3)

if selected_option == "Custom (Type your own)":
    input_text = st.text_area("Your message", placeholder="Type your own message here...")
else:
    input_text = preset_options[selected_option]
    st.info(f'**Text to synthesize:** "{input_text}"')

if st.button("Generate Speech", type="primary"):
    if not input_text.strip():
        st.warning("Please enter some text to generate speech.")
    else:
        with st.spinner("Analyzing emotion and generating speech..."):
            try:
                emotion = detector.detect_emotion(input_text)
                
                start_time = time.time()
                audio_path = tts.generate_speech(input_text, emotion)
                duration = time.time() - start_time
                
                st.success("Speech generated successfully!")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Detected Emotion", emotion)
                with col2:
                    st.metric("Generation Time", f"{duration:.2f}s")
                
                st.audio(str(audio_path))
                
            except Exception as e:
                st.error(f"An error occurred during generation: {e}")

st.divider()
st.caption("Made by O. Vinay Reddy, AD23B1039")