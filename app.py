import streamlit as st
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from PyPDF2 import PdfReader


load_dotenv()

st.title("Resume Analyzer")

file = st.file_uploader("Upload Candidate Resume", type="pdf")

text = ""

if file:
    text = "".join(page.extract_text() or "" for page in PdfReader(file).pages)

    st.success("Resume uploaded successfully!")

question = st.text_input("Ask me any question about the candidate")

if question and file:

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=os.getenv("GROQ_API_KEY")
    )

    prompt = f"""
    You are a Resume Analyzer.

    Analyze the given resume and answer the user's question
    based only on the information available in the resume.

    You can analyze:
    1. Technical and non-technical skills
    2. Educational qualifications
    3. Work experience and internships
    4. Projects and their descriptions

    Instructions:
    - Give short answers in bullet points.
    - Keep the answer under 250 words.
    - Do not make up any information.
    - If the information is not available in the resume,
      clearly mention "Not mentioned in the resume".

    Resume:
    {text}

    Question:
    {question}
    """

    st.write(llm.invoke(prompt).content)

elif question and not file:
    st.warning("Please upload a resume first.")
