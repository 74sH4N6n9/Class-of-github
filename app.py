import streamlit as st
from pdf_utils import extract_chunks_from_pdf, find_relevant_chunks
from llm_utils import generate_answer

st.set_page_config(page_title="PDF Assistant", page_icon="📄", layout="wide")
st.title("📄 Smart PDF Chat Tool")

# Sidebar - API Key and File Upload
with st.sidebar:
    st.header("1. Setup & Upload")
    api_key = st.text_input("OpenAI API Key", type="password")
    uploaded_file = st.file_uploader("Upload a PDF Document", type=["pdf"])
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []

# Initialize Session States
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_chunks" not in st.session_state:
    st.session_state.pdf_chunks = None

# Process PDF when uploaded
if uploaded_file and api_key:
    if st.session_state.pdf_chunks is None or st.session_state.get("current_file") != uploaded_file.name:
        with st.spinner("Parsing and indexing PDF..."):
            st.session_state.pdf_chunks = extract_chunks_from_pdf(uploaded_file)
            st.session_state.current_file = uploaded_file.name
            st.sidebar.success(f"Indexed {len(st.session_state.pdf_chunks)} chunks!")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "sources" in message:
            with st.expander("🔍 View Context Sources"):
                for src in message["sources"]:
                    st.caption(f"**Page {src['page']}**: {src['text'][:150]}...")

# Chat Input & Reaction Flow
if user_query := st.chat_input("Ask a question about your document..."):
    if not api_key:
        st.error("Please enter your OpenAI API key in the sidebar.")
    elif not st.session_state.pdf_chunks:
        st.error("Please upload a valid PDF document first.")
    else:
        # User message
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        # Retrieve & Answer
        with st.chat_message("assistant"):
            with st.spinner("Analyzing document..."):
                top_chunks = find_relevant_chunks(user_query, st.session_state.pdf_chunks)
                answer = generate_answer(user_query, top_chunks, api_key)
                
                st.markdown(answer)
                with st.expander("🔍 View Context Sources"):
                    for src in top_chunks:
                        st.caption(f"**Page {src['page']}**: {src['text'][:150]}...")

        # Save assistant message
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": top_chunks
        })
