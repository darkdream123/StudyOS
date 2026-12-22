# Resource Link Audit — 2026-12-22

A read-only browser audit checked the **37 unique resource cards** in the latest preview. The audit is a snapshot from one browser environment, not a permanent guarantee that a website is available.

| Result | Count | Handling |
|---|---:|---|
| Loaded in browser audit | 22 | Destination responded in the test browser; this does not validate every file's content, license or long-term availability. |
| PDF not inspected by browser | 2 | BCS preliminary and written syllabus PDFs. Both URLs are on the official BPSC domain, but the browser automation could not inspect the PDF documents. |
| Server rejected browser request | 1 | Bangladesh Bank e-Recruitment. This is an automated-browser access limitation, not evidence that the official portal is invalid. |
| CAPTCHA blocked | 1 | Bangladesh Bar Council. Do not attempt to bypass the challenge. |
| Not checked | 11 | Includes six newer additions: Army, Navy, Air Force, BCC, UGC and Bdjobs, plus two newer English/math study links; these links were not individually opened in the latest audit. |

## Latest UI smoke test
- Exactly 17 exam tracks were visible, including private bank, defence, ICT/technical, corporate/NGO and university recruitment.
- Exactly 37 unique resource cards were visible.
- New Army, Navy, Air Force, BCC, UGC, Bdjobs, British Council Grammar and Khan Academy Arithmetic cards display "not checked" status accurately.
- No visible runtime errors were observed.

## Follow-up handling
- Keep official portal links as fallbacks where direct PDF inspection fails.
- Do not mark a PDF as fully inspected merely because its URL is on an official domain.
- A CAPTCHA or server rejection is an access limitation, not evidence that the resource does not exist.
- Never bypass CAPTCHA, login controls, paywalls or access restrictions.
- Resource cards are deduplicated by URL where multiple research records point to the same project or dataset.

## Question dataset status
The catalog links to public question archives but does not copy their contents. The BCS dataset repository inspected during research has a separate DATA_LICENSE.md stating that its question dataset is not MIT and underlying rights remain with original publishers. Do not import or redistribute it without rights-holder permission.
