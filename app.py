import streamlit as st
from textsummary import summarize_text,extract_text_pdf

st.title("Text Summarizer")

text=st.chat_input("enter the text")

with st.sidebar:
    file_uploader=st.file_uploader("upload the PDF file",
                                   type=["pdf"]
                                   )

input_text=None
if text:
    input_text=text
elif file_uploader is not None:
    input_text=extract_text_pdf(file_uploader)


if input_text:
    summary=summarize_text(input_text)
    st.write("### summary:")
    st.write(summary)
