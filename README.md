# Resume Parser

![Python](https://img.shields.io/badge/Python-3-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B)

A Streamlit application that extracts structured information from PDF resumes with a locally hosted Ollama model. Uploaded documents are processed in memory and are not written to the project directory.

## Features

- PDF text extraction with PyMuPDF
- Structured JSON for contact details, education, work history, projects, and skills
- Downloadable JSON results
- Configurable local Ollama model and endpoint

## Stack

Python, Streamlit, PyMuPDF, LangChain, Ollama

## Setup

Install Ollama and pull a model (`ollama pull qwen3`). Create a virtual environment, install `requirements.txt`, and copy `.env.example` to `.env`.

```bash
python -m venv .venv
pip install -r requirements.txt
```

## Usage

Run `streamlit run src/app.py` from this directory, open the local URL, and upload a text based PDF. Scanned documents need OCR before extraction.

## Screenshots

_Add screenshots here._


## Author

123gamal


