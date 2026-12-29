import streamlit as st
import  groq

st.title("AI QUIZ GENERATOR")

GROQ_API_KEY = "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"
client = groq.Groq(api_key=GROQ_API_KEY)
col1,col2=st.columns(2)


with col1:
  question=st.selectbox('number of qustion:',['1','2','3','4','5'])

  level=st.selectbox('DIFFICTLY LEVEL:',['easy','mieduam','hard'])



with col2:
  enter=st.text_input(("Topic (e.g., Python basics):"))

type=st.selectbox('type qustion:',['choice','essay','correct'])

if st.button("Generate Quiz"):
    
    if not enter:
         st.warning("Please enter a topic first.")
   
   
    else:
        prompt = f"Create a {question}-question {level} quiz about '{enter}'. Question type: {type}. Format clearly with Markdown and add an answer key at the end."
        with st.spinner("Generating quiz..."):
            try:
                chat = client.chat.completions.create(
                    model= "openai/gpt-oss-20b",
                    messages=[{"role": "user", "content": prompt}],
                )
                result = chat.choices[0].message.content
            except Exception as e:
                result = f"Error: {e}"
        st.markdown(result)
        prompt = f"Create a {question}-question {level} quiz about '{enter}'. Question type: {type}. Format clearly with Markdown and add an answer key at the end."
        with st.spinner("Generating quiz..."):
            try:
                chat = client.chat.completions.create(
                    model= "openai/gpt-oss-20b",
                    messages=[{"role": "user", "content": prompt}],
                )
                result = chat.choices[0].message.content
            except Exception as e:
                result = f"Error: {e}"
        st.markdown(result)