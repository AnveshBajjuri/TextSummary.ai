# Text Summarizer

A Streamlit web application that summarizes text and PDF documents using Groq's LLaMA 3.3 70B model.

## Features

- **Text Input**: Enter text directly via chat input
- **PDF Upload**: Upload PDF files for automatic text extraction and summarization
- **AI-Powered**: Uses Groq's LLaMA 3.3 70B model for accurate, concise summaries

## Prerequisites

- Python 3.8+
- Groq API key

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd textsummary
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your browser. You can:
- Type or paste text in the chat input, or
- Upload a PDF file using the sidebar

## Project Structure

```
textsummary/
├── app.py              # Main Streamlit application
├── textsummary.py      # Core summarization and PDF extraction logic
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked in git)
└── README.md          # Project documentation
```

## Dependencies

- streamlit
- groq
- python-dotenv
- pdfplumber

## License

MIT
