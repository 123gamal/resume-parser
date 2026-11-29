import json

import pymupdf
import streamlit as st

from llm import extract_resume


st.set_page_config(page_title="Resume Parser", page_icon="📄")
st.title("Resume Parser")
st.write("Extract structured information from a PDF resume using a local Ollama model.")
uploaded_file = st.file_uploader("Choose a PDF resume", type="pdf")

if uploaded_file is not None and st.button("Extract details", type="primary"):
    try:
        with pymupdf.open(stream=uploaded_file.getvalue(), filetype="pdf") as document:
            resume_text = "\n\n".join(page.get_text() for page in document).strip()
        if not resume_text:
            st.error("No readable text was found. Try a text based PDF.")
        else:
            with st.spinner("Extracting resume details…"):
                result = extract_resume(resume_text)
            st.subheader("Extracted information")
            st.json(result)
            st.download_button(
                "Download JSON", json.dumps(result, indent=2),
                file_name="parsed-resume.json", mime="application/json",
            )
    except Exception as exc:
        st.error(f"Could not parse this resume: {exc}")
