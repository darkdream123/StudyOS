# Resource Link Audit — 2026-12-22

A read-only browser audit checked the 29 unique resource cards in the current preview. These are observations from one browser environment, not a permanent guarantee that a website is available.

| Result | Count | Handling |
|---|---:|---|
| Loaded in browser audit | 22 | The destination responded in the test browser. This does not validate every file's content, license or long-term availability. |
| PDF not inspected by browser | 2 | BCS preliminary and written syllabus PDFs. The URLs are on the official BPSC domain; the browser automation could not inspect the PDF document itself. |
| Server rejected browser request | 1 | Bangladesh Bank e-Recruitment. This is an automated-browser access limitation, not evidence that the official portal is invalid. |
| CAPTCHA blocked | 1 | Bangladesh Bar Council. Do not attempt to bypass the challenge. |
| Not checked | 3 | New official/reference resources were added after the first link audit. Recheck manually in an ordinary browser. |

## Follow-up handling
- Keep official portal links as fallbacks where direct PDF inspection fails.
- Do not mark a PDF as fully inspected merely because the URL is on an official domain.
- A CAPTCHA or server rejection is an access limitation, not evidence that the resource does not exist.
- Never bypass CAPTCHA, login controls, paywalls or access restrictions.
- The 29 cards are deduplicated by URL where multiple research records pointed to the same GitHub project or dataset.

## Question dataset status
The catalog links to public question archives but does not copy their contents. The BCS dataset repository inspected during research has a separate DATA_LICENSE.md stating that its question dataset is not MIT and underlying rights remain with original publishers. Do not import or redistribute it without rights-holder permission.
