import streamlit as st
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()
api_key = os.getenv("GROQ_API_KEY")


st.set_page_config(
    page_title="AI Infinity Assistant",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Initialize LangChain Groq LLM
@st.cache_resource
def get_llm(temperature=0.7):
    """Creates and caches a LangChain ChatGroq model instance."""
    return ChatGroq(
        api_key=api_key,
        model_name="llama-3.1-8b-instant",
        temperature=temperature,
        max_tokens=512
    )

# Warning if API key is missing
if not api_key:
    st.error("GROQ_API_KEY is not set in the .env file. Please check your configuration.")
    st.stop()

llm_chat = get_llm(temperature=0.7)       # Higher temp for creative/variable answers
llm_summarize = get_llm(temperature=0.3)  # Lower temp for strict summarization

parser = StrOutputParser()

# App UI 
st.title("✨ AI Infinity Assistant")
st.markdown("A lightning-fast assistant powered by **Streamlit**, **LangChain**, and **Groq**.")
st.divider()

tab1, tab2 = st.tabs(["💬 Ask Anything", "✉️ Summarize Email"])

with tab1:
    st.subheader("Ask Something New")
    question = st.text_input("What would you like to know?", placeholder="e.g., Explain quantum computing in simple terms")
    
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", "Act like a helpful, intelligent personal assistant. You are concise and direct."),
        ("user", "{question}")
    ])
    
    qa_chain = qa_prompt | llm_chat | parser

    if st.button("Generate Answer", type="primary", key="ask_btn"):
        if question.strip():
            with st.spinner("Thinking..."):
                try:
                    answer = qa_chain.invoke({"question": question})
                    st.markdown("### Answer:")
                    st.info(answer)
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        else:
            st.warning("Please enter a question before submitting.")


with tab2:
    st.subheader("Email Summarizer")
    email_text = st.text_area("Paste your email content here...", height=200, placeholder="Dear John,\n\nI am writing to discuss...")
    
    sum_prompt = ChatPromptTemplate.from_messages([
        ("system", "Act like an expert executive email assistant producing clean, short overviews."),
        ("user", "Summarize the following email in 2-3 sentences:\n\n{email}")
    ])
    
    sum_chain = sum_prompt | llm_summarize | parser
    
    if st.button("Summarize", type="primary", key="sum_btn"):
        if email_text.strip():
            with st.spinner("Analyzing email contents..."):
                try:
                    # 3. Invoke the LangChain using the email input
                    summary = sum_chain.invoke({"email": email_text})
                    st.markdown("### Summary:")
                    st.success(summary)
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        else:
            st.warning("Please paste an email into the text box first.")
