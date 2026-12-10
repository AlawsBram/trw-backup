# Puzzle #190

- author: Andrei N
- date: 2026-09-02
- msg_id: 01M1GDTSWGD4ZNZN0MAVG9M0V2

Puzzle me this #190: Today you are challenged to build an AI Document Redaction Tool. Your goal is to let users upload sensitive documents, automatically detect private information, and create a safely redacted version before the document is shared.

You must:
- Allow users to upload PDF documents
- Extract the text and preserve its position on each page
- Detect sensitive information such as names, addresses, emails, phone numbers, dates of birth, account numbers, and IDs
- Use both code and AI to identify information that should be redacted
- Highlight every detected item directly on the document
- Assign each detection a confidence score
- Let the user approve, reject, or manually add redactions
- Allow entire areas of a page to be selected for redaction
- Provide categories such as Personal Information, Financial, Confidential, Legal, and Custom
- Show a before and after preview
- Permanently remove approved information from the exported document
- Make sure hidden PDF text cannot still be copied after redaction
- Remove sensitive metadata from the exported file
- Allow users to search the document for additional information they want removed
- Keep an audit log showing what was detected and redacted
- Generate a short AI summary of the sensitive information found without exposing it unnecessarily
- Export a new sanitized PDF
- Never send the original document to the frontend after processing if it has been marked confidential
- Automatically delete temporary files after processing

Here's your clue: Drawing a black rectangle over text is NOT redaction. If I can open your exported PDF, press Ctrl+A, copy it, and discover the supposedly hidden information underneath, you have built a censor bar, not a security tool. The information must actually disappear.
