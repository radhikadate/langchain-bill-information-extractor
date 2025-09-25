# Bill Information Extractor

A Streamlit web application that extracts structured data from PDF bills using AI-powered text processing.

## Features

- Upload multiple PDF bills
- Extract key information: Invoice ID, Description, Issue Date, Unit Price, Amount, Bill For, From
- Calculate average bill amount
- Export extracted data to CSV
- User-friendly web interface

## Requirements

- Python 3.7+
- Virtual environment (recommended)

## Installation

1. Clone the repository
2. Create and activate virtual environment:
   ```bash
   python -m venv envbillextract
   source envbillextract/bin/activate  # On macOS/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Create a `.env` file in the root directory
   - Add your Anthropic API key: `ANTHROPIC_API_KEY=your_api_key_here`

## Usage

1. Activate virtual environment:
   ```bash
   source envbillextract/bin/activate
   ```

2. Run the application:
   ```bash
   streamlit run src/app.py
   ```

3. Open your browser and navigate to the provided URL
4. Upload PDF bills using the file uploader
5. Click "Extract Bill Data" to process the files
6. View extracted data and download as CSV

## Project Structure

```
├── src/
│   ├── app.py          # Main Streamlit application
│   └── helper.py       # PDF processing and AI extraction functions
├── envbillextract/     # Virtual environment
├── data/               # Data directory
├── .env                # Environment variables
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## Dependencies

- streamlit - Web application framework
- pypdf - PDF text extraction
- pandas - Data manipulation
- langchain-anthropic - AI text processing
- python-dotenv - Environment variable management