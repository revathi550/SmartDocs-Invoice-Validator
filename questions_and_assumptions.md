# SmartDocs Invoice Validator – Questions & Assumptions

## Questions

1. Should duplicate invoices be checked only using the invoice number, or should vendor name and invoice date also be considered?
2. Should the application support different invoice formats and currencies?
3. Should invoices with unclear or low-confidence OCR results always be sent for human review?
4. Should duplicate records be stored permanently in a database?

## Assumptions

1. The application accepts PDF, PNG, JPG and JPEG invoice files.
2. Invoice details are extracted using PDF text extraction and OCR for scanned documents and images.
3. The invoice contains recognizable labels such as Vendor Name, Invoice Number, Invoice Date, Due Date, Amount, Tax and Total.
4. The total amount is validated by adding the amount and tax.
5. An invoice with a duplicate invoice number, missing important information or an incorrect total is flagged for human review.
6. Duplicate invoice information is maintained during the current application session. It is not permanently stored in a database.
7. The application supports basic invoice formats. Different layouts and unclear extracted information may require manual verification.

## Human Review

The application is designed to assist invoice checking, not to approve payments automatically. Invoices with validation issues are flagged for human review before approval.