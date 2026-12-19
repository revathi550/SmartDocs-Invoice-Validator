
import streamlit as st
import pdfplumber
import re
import pytesseract
import fitz
import io
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Application heading
st.title("SmartDocs Invoice Validator")
st.write("Welcome to my invoice processing application!")

# Invoice upload section
st.header("Upload Invoice")

uploaded_file = st.file_uploader(
    "Choose an invoice",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    st.success("Invoice uploaded successfully!")
    st.write("File name:", uploaded_file.name)

    # Extract text from PDF or Image
    extracted_text = ""

    if uploaded_file.type in ["image/png", "image/jpeg"]:

        image = Image.open(uploaded_file)
        extracted_text = pytesseract.image_to_string(image)

    elif uploaded_file.name.lower().endswith(".pdf"):

        with pdfplumber.open(uploaded_file) as pdf:

            for page in pdf.pages:
                text = page.extract_text()

                if text:
                    extracted_text += text + "\n"

        # OCR for scanned PDF
        if not extracted_text.strip():

            pdf_document = fitz.open(
                stream=uploaded_file.getvalue(),
                filetype="pdf"
            )

            for page in pdf_document:
                pix = page.get_pixmap()

                image = Image.open(
                    io.BytesIO(pix.tobytes("png"))
                )

                extracted_text += pytesseract.image_to_string(image) + "\n"

            pdf_document.close()

    # Display extracted text only once
    st.subheader("Extracted Invoice Text")
    st.text(extracted_text)

    # Extract invoice number
    invoice_number = re.search(
        r"Invoice\s*(?:Number|Nlimber|No\.?)\s*[:.]?\s*(INV-\d+)",
        extracted_text,
        re.IGNORECASE
    )

    # Extract vendor name
    vendor = re.search(
        r"Vendor\s*Name\s*:\s*(.*?)(?=\s+Invoice\s*(?:Number|Nlimber|No\.?)|[\n\r]|$)",
        extracted_text,
        re.IGNORECASE
    )

    # Extract invoice date
    invoice_date = re.search(
        r"Invoice\s*Date\s*:\s*(\d{2}-\d{2}-\d{4})",
        extracted_text,
        re.IGNORECASE
    )

    # Extract due date
    due_date = re.search(
        r"Due\s*Date\s*:\s*(\d{2}-\d{2}-\d{4})",
        extracted_text,
        re.IGNORECASE
    )

    # Extract line item
    item = re.search(
        r"Item\s*:\s*(.*?)(?=\s+Amount\s*:|[\n\r]|$)",
        extracted_text,
        re.IGNORECASE
    )

    # Extract amount
    amount = re.search(
        r"Amount\s*:\s*(\d+)",
        extracted_text,
        re.IGNORECASE
    )

    # Extract tax
    tax = re.search(
        r"Tax\s*:\s*(\d+)",
        extracted_text,
        re.IGNORECASE
    )

    # Extract total
    total = re.search(
        r"Total\s*:\s*(\d+)",
        extracted_text,
        re.IGNORECASE
    )

    # Display extracted invoice details
    st.subheader("Invoice Details")

    if invoice_number:
        st.write("Invoice Number:", invoice_number.group(1))
    else:
        st.warning("Invoice number not found.")

    if vendor:
        st.write("Vendor Name:", vendor.group(1).strip())
    else:
        st.warning("Vendor name not found.")

    if invoice_date:
        st.write("Invoice Date:", invoice_date.group(1))
    else:
        st.warning("Invoice date not found.")

    if due_date:
        st.write("Due Date:", due_date.group(1))
    else:
        st.warning("Due date not found.")

    if item:
        st.write("Item:", item.group(1).strip())
    else:
        st.warning("Item not found.")

    if amount:
        st.write("Amount:", amount.group(1))
    else:
        st.warning("Amount not found.")

    if tax:
        st.write("Tax:", tax.group(1))
    else:
        st.warning("Tax not found.")

    if total:
        st.write("Total Amount:", total.group(1))
    else:
        st.warning("Total amount not found.")

    # Invoice Total Validation
    calculated_total = None
    total_value = None

    if amount and tax and total:

        amount_value = int(amount.group(1))
        tax_value = int(tax.group(1))
        total_value = int(total.group(1))

        calculated_total = amount_value + tax_value

        if calculated_total == total_value:
            st.success("Invoice total is correct!")
        else:
            st.error("Invoice total is incorrect!")
            st.write("Calculated Total:", calculated_total)
            st.write("Invoice Total:", total_value)

    else:
        st.warning("Cannot validate total because some amounts are missing.")

    # Duplicate Invoice Detection
    if "processed_invoice_numbers" not in st.session_state:
        st.session_state.processed_invoice_numbers = []

    if "duplicate_results" not in st.session_state:
        st.session_state.duplicate_results = {}

    invoice_no = invoice_number.group(1) if invoice_number else None

    if st.button("Check Duplicate"):

        if invoice_no:

            if invoice_no in st.session_state.processed_invoice_numbers:
                st.session_state.duplicate_results[invoice_no] = True
                st.error("Duplicate Invoice Detected!")

            else:
                st.session_state.processed_invoice_numbers.append(invoice_no)
                st.session_state.duplicate_results[invoice_no] = False
                st.success("This is a new invoice.")

        else:
            st.warning("Invoice number is missing.")

    duplicate_status = (
        st.session_state.duplicate_results.get(invoice_no)
        if invoice_no else None
    )

    is_duplicate = duplicate_status is True

    # Missing Information Detection
    missing_fields = []

    if not invoice_number:
        missing_fields.append("Invoice Number")

    if not vendor:
        missing_fields.append("Vendor Name")

    if not invoice_date:
        missing_fields.append("Invoice Date")

    if not due_date:
        missing_fields.append("Due Date")

    if not total:
        missing_fields.append("Total Amount")

    if missing_fields:
        st.error("Important invoice details are missing!")
        st.write("Missing fields:", missing_fields)
    else:
        st.success("All important invoice details are available.")

    # Final Approval Decision
    if is_duplicate:
        st.error("Human Review Required - Duplicate Invoice")

    elif missing_fields:
        st.error("Human Review Required - Missing Information")

    elif calculated_total is not None and calculated_total != total_value:
        st.error("Human Review Required - Incorrect Total")

    elif duplicate_status is None:
        st.warning("Please check duplicate status before approval.")

    else:
        st.success("Ready for Approval")
