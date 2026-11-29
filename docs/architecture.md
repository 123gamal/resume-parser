# Design notes

The Streamlit interface extracts text from an uploaded PDF in memory, sends the text to the configured local Ollama chat model, then parses the response as JSON. No sample resumes or extracted personal data are included.
