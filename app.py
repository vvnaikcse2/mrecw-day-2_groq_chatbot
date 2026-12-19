
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Streamlit page
st.title("Groq LLM Application")
st.write("Ask any question to Groq AI")

# User input
prompt = st.text_area("Enter your question")

if st.button("Generate Response"):

    if not api_key:
        st.error("Groq API key not found!")

    elif prompt:

        client = Groq(api_key=api_key)

        with st.spinner("Generating response..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        st.subheader("Groq Response")
        st.write(response.choices[0].message.content)

    else:
        st.warning("Please enter a question")
