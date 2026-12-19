# SmartDocs Invoice Validator

## The problem, in my words

Invoices come in PDF and image formats. Checking all the details manually can take time and sometimes mistakes may happen.

I created this project to extract invoice details and check whether an invoice is ready for approval or needs human review.

## Questions I had

- How should duplicate invoices be identified?
- What should happen if some invoice details are missing?
- What if the invoice total is incorrect?
- Should duplicate records be saved permanently?

I made some basic assumptions because these details were not fully specified in the challenge.

## Assumptions I made

- The application accepts PDF and image files.
- Important invoice details have recognizable labels.
- The total should match the amount plus tax.
- Duplicate invoices, missing details and incorrect totals need human review.
- Duplicate records are stored only during the current session.

## What I built and how to run it

I built this application using Python and Streamlit.

### Features

- Upload PDF and image invoices.
- Extract vendor name, invoice number and dates.
- Extract item, amount, tax and total.
- Check whether the invoice total is correct.
- Detect duplicate invoice numbers.
- Identify missing details.
- Show whether the invoice is ready for approval or needs human review.

### Technologies used

- Python
- Streamlit
- pdfplumber
- Tesseract OCR
- PyMuPDF
- Pillow

### How to run

1. Install Python.
2. Install Tesseract OCR separately.
3. Open the project folder in the terminal.
4. Install packages using:

   `pip install -r requirements.txt`

5. Run the application:

   `streamlit run app.py`

**Note:** Tesseract OCR must be installed separately. The Tesseract path in `app.py` may need to be changed according to your computer.

## How I tested the application

I tested the application with different invoices:

1. Valid invoice – details were extracted successfully.
2. Duplicate invoice – duplicate was detected.
3. Incorrect total – mismatch was identified.
4. Scanned PDF – details were extracted using OCR.
5. Missing vendor name – missing information was detected.
6. OCR spelling error – improved the extraction pattern to handle the error.

The test results are available in `verification_log.md`.

## How I used AI tools

I used ChatGPT to understand the requirements, get coding help, fix errors and improve my project.

I also tested the application with different invoices and checked the results.

My ChatGPT conversation links are available in `AI_Conversation_Links.md`.

## What I would improve next

- Save invoice records in a database.
- Improve OCR accuracy.
- Support more invoice formats.
- Allow users to correct extracted details.
- Deploy the application online.

## Demo

I will provide a screen recording of the application with the submission.