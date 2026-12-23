from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

import streamlit as st
from langchain_groq import ChatGroq

st.set_page_config(page_title="Movie Information Extractor", page_icon="🎬")

model = ChatGroq(model = "openai/gpt-oss-120b")


class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", """
        Extract movie information from the paragraph
        {format_instructions}
        """),
        ("human", "{paragraph}"),
    ]
)

st.title("🎬 Movie Information Extractor")

para = st.text_area("Give your paragraph :", height=220, placeholder="Paste a movie paragraph here")

if st.button("Extract information", type="primary"):
    if para.strip():
        with st.spinner("Extracting..."):
            final_prompt = prompt.invoke(
                {"paragraph": para,
                 "format_instructions": parser.get_format_instructions()
                 })
            response = model.invoke(final_prompt)

        st.code(response.content, language="json", wrap_lines=True)
    else:
        st.warning("Please enter a paragraph first.")