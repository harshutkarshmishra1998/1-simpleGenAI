import api_keys

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the question asked."),
        ("user", "Question: {question}")
    ]
)

# Streamlit UI
st.title("LangChain Demo with OpenAI")

input_text = st.text_input("What question do you have in mind?")

# OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",   # fast + cheap + good
    temperature=0.3
)

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# Run chain
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)
