# SmartDocs Invoice Validator

## About the Project
I created this project using Python and Streamlit to extract and check details from invoices.

Users can upload PDF or image invoices. The application extracts invoice details and checks whether the invoice is valid or needs manual review.

## Features
- Upload PDF and image invoices.
- Extract invoice details using text extraction and OCR.
- Check vendor name, invoice number, dates and amounts.
- Check whether the invoice total is correct.
- Detect duplicate invoices.
- Identify missing invoice details.
- Show whether an invoice is ready for approval or needs human review.

## Technologies Used
- Python
- Streamlit
- pdfplumber
- Tesseract OCR
- PyMuPDF
- Pillow

## How to Run

1. Install Python on your computer.
2. Install Tesseract OCR separately.
3. Open the project folder in the terminal.
4. Install the required Python packages:

   `pip install -r requirements.txt`

5. Run the application:

   `streamlit run app.py`

**Note:** Tesseract OCR must be installed separately for image and scanned PDF text extraction. Update the Tesseract executable path in `app.py` according to your computer.

## Testing
I tested the application with different invoices, including valid invoices, duplicate invoices, incorrect totals, scanned PDFs and invoices with missing details.

The test results are available in `verification_log.md`.

## What I Learned
Through this project, I learned how to extract invoice details, use OCR, validate invoice amounts and identify invoices that need human review.