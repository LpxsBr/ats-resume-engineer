# ATS audit protocol

## Requirement mapping
For each requirement record exact wording, priority (mandatory/preferred), status (confirmed/partial/absent/unknown), supporting evidence and proposed action. Separate work authorization, location and experience duration. Coverage = confirmed requirements / total requirements, reported separately for mandatory and preferred. Unknown remains in denominator; list counts. Coverage is an editorial measure, not a vendor score or hiring probability. No job description = no job coverage percentage.

## Manual checklist
- One column, readable text, no tables or graphics; no contact data in header/footer.
- Standard headings: Professional Experience, Technical Skills, Projects, Education, Languages; localized equivalents are acceptable.
- Dates consistent, most recent experience first, historical titles intact.
- Every claim supported, no fabricated metrics, placeholders or hidden keyword text.
- Skills match relevant evidence; avoid copying entire job descriptions.
- Relevant links open if checking is possible; verify contact spelling.
- Text extraction preserves order and characters; compare against source document.
- Inspect every rendered page for clipped text, awkward page breaks and unreadable type.
- Use requested format and sensible filename, e.g. First_Last_Software_Engineer.pdf.

## Optional editorial rubric (100 points)
Format 15; job relevance 20; evidence specificity 20; outcomes 20; technical context 10; positioning 5; projects or equivalent supporting evidence 5; proofreading 5. Award points proportionally with written justification. No job description: omit job relevance, report denominator 80. A lack of numeric metrics alone must not penalize supported functional outcomes. Never report this as an ATS score.

## Technical checks
`pdftotext resume.pdf resume.txt` then inspect resume.txt. Run bundled audit utility against text. A keyword hit does not establish skill, duration, proficiency, or parsing compatibility. A miss may indicate a synonym or extraction issue. Neither script nor rubric simulates a proprietary ATS. Record manual checks separately.
