
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

import streamlit as st

from src.ingestion import process_document

from src.vector_store import add_documents

from src.agent import ask_agent


st.set_page_config(
    page_title="FinPilot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 FinPilot")

st.subheader(
    "Agentic Financial Research Assistant"
)

st.write(
    "Upload annual reports and ask financial questions."
)


uploaded_file = st.file_uploader(
    "Upload company annual report",
    type=["pdf"]
)


if uploaded_file:

    if st.button("Process Document"):

        with st.spinner("Processing report..."):

            chunks = process_document(
                uploaded_file
            )

            count = add_documents(
                chunks,
                uploaded_file.name
            )

        st.success(
            f"Successfully indexed {count} chunks."
        )


st.divider()

question = st.text_input(
    "Ask a financial question"
)


if st.button("Ask FinPilot"):

    if question:

        with st.spinner("Analyzing..."):

            answer = ask_agent(question)

        st.markdown("### Answer")

        st.write(answer)
