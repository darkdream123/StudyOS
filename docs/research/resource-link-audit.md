# Resource Link Audit — 2026-12-22

A read-only browser audit checked the 21 resource links in the first resource catalog. These are observations from one browser environment, not a permanent guarantee that a website is available.

| Result | Count | Resources |
|---|---:|---|
| Loaded | 17 | BPSC portal, DPE, NTRCA, Teletalk All Jobs, Railway, Police, DGNM, BJSC, Constitution, OwlPrep, Somadhan, BD Government Jobs, Question Archive, PreliQuest, Biddabari, AnkiDroid, NCTB |
| Could not inspect | 2 | BCS preliminary and written direct PDF links; PDF inspection failed in the browser tool. The BPSC portal itself loaded. |
| Server rejected | 1 | Bangladesh Bank e-Recruitment returned a request-rejected response. |
| CAPTCHA blocked | 1 | Bangladesh Bar Council portal returned a Cloudflare challenge. |

## Follow-up handling
- Keep official portal links as fallbacks where direct PDF inspection fails.
- Do not mark an inaccessible PDF as a verified downloadable file; link status should be rechecked in an ordinary browser.
- A CAPTCHA or server rejection is an access limitation, not evidence that the resource does not exist.
- Never bypass CAPTCHA, login controls or access restrictions.
- The later expanded catalog adds open-source project links; those additional links were not included in the 21-link audit.

## Question dataset status
The catalog links to public question archives but does not copy their contents. In particular, the public BCS dataset repository inspected during research has a separate DATA_LICENSE.md stating that its question dataset is not MIT and that underlying rights remain with original publishers. Do not import or redistribute it without permission/legal clearance.
