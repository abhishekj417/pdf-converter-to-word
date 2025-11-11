# PDF to Word Converter

This is a simple Streamlit app that converts PDF documents into Word (.docx) files.

## Setup Instructions

1. Clone or download this repository.

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the app:
   ```
   streamlit run app.py
   ```

4. Upload a PDF file in the app and download the converted Word document.

## Notes

- This tool extracts only the text content from PDF pages. Complex formatting, images, or tables may not be preserved.
- Suitable for simplifying document processing workflows.

## Deployment

You can deploy this app on Streamlit Cloud:
1. Push all files to a GitHub repository
2. Go to https://share.streamlit.io/
3. Connect your GitHub repo and deploy

## Files Included

- `app.py` - Main Streamlit application
- `pdf_to_word.py` - PDF to Word conversion logic
- `requirements.txt` - Python dependencies
- `README.md` - This file
