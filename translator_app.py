import streamlit as st
from googletrans import Translator, LANGUAGES

# Initialize translator
translator = Translator()

st.title("🌍 Universal Language Translator")

# Create two columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("Source")
    source_lang = st.selectbox("From Language:", 
                              options=['auto'] + list(LANGUAGES.keys()),
                              format_func=lambda x: 'Auto Detect' if x == 'auto' else LANGUAGES.get(x, x).title())
    
    source_text = st.text_area("Enter text to translate:", height=200)

with col2:
    st.subheader("Translation")
    target_lang = st.selectbox("To Language:", 
                              options=list(LANGUAGES.keys()),
                              format_func=lambda x: LANGUAGES.get(x, x).title(),
                              index=list(LANGUAGES.keys()).index('en'))

if source_text:
    try:
        # Translate text
        result = translator.translate(source_text, src=source_lang, dest=target_lang)
        
        with col2:
            st.text_area("Translation:", value=result.text, height=200, disabled=True)
            
        # Show detected language if auto-detect was used
        if source_lang == 'auto':
            detected_lang = LANGUAGES.get(result.src, result.src).title()
            st.info(f"Detected language: {detected_lang}")
            
    except Exception as e:
        st.error(f"Translation error: {str(e)}")

st.markdown("---")
st.markdown("**Supported Languages:** 100+ languages including Urdu, Hindi, English, Arabic, Chinese, etc.")