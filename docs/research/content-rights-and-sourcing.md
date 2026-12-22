# Content Sourcing and Rights Policy

## Allowed
- Official public syllabi, notices, recruitment circulars and government publications, linked to the original issuing authority.
- Publicly accessible question papers where the source's terms permit reuse; retain source and locator.
- Open-license materials where the exact license and attribution requirements are recorded.
- Original explanations, notes, quizzes and practice questions authored for Study OS.
- External links to publishers' product pages or lawful reading/purchase access for copyrighted books.

## Not allowed
- Copying or rehosting paid books, commercial job guides, paid coaching notes, course packs, videos or proprietary app databases without permission.
- Bypassing paywalls, account controls, private groups, download restrictions or robots/access rules.
- Removing watermarks or attribution.
- Presenting a coaching-center reconstruction as an official historical paper.
- Claiming a question appeared in an exam without an inspectable exam/year/source record.

## Required metadata
Every resource: title, author/authority, publisher/creator, resource type, exam relevance, subjects, canonical URL, published/edition date if known, accessed date, language, access type (free/open/public link/paid), license/rights note, verification status.

Every historical question: original text where permitted, normalized text, exam authority, exam name, stage, year, source title, source URL, page/section/timestamp locator, answer key source, answer review status, provenance class, confidence.

## Provenance classes
- `verified_historical`: identifiable exam and year with inspectable primary/strong source.
- `historical_claim_needs_verification`: secondary site claims it is historical but original paper/year evidence is incomplete.
- `teacher_recommended`: attributed educator recommendation, not historical evidence.
- `syllabus_core`: aligned to an official syllabus, not claimed as past paper.
- `AI_prediction`: generated hypothesis; never counts as an occurrence.

## Importance scoring
Score 0–100:
- repeat frequency 30;
- spread across distinct papers 20;
- recency 15;
- official syllabus relevance 15;
- cross-exam relevance 10;
- verified expert recommendation 10.

Only verified historical occurrences may contribute to repeat frequency and paper spread. AI predictions do not receive historical points. Display evidence coverage and confidence beside every score. Scores prioritize revision; they do not forecast an exam with certainty.

## Answer verification
- Prefer official answer keys where available.
- Otherwise compare with authoritative textbooks, official law/constitution portals, recognized standards or reputable primary references.
- Keep uncertain or conflicting answers marked `needs_review`; never silently pick one.
- Current affairs records must include an as-of date.

## Attribution and licensing
The Study OS code license does not automatically license third-party content. Store content license per resource/question. For open-licensed content, preserve author, source, license name, license URL and required notices. For copyrighted material, store only metadata and a link unless written permission grants redistribution.


## Specific third-party repository warning

The public [SangbitDas/bcs-dataset](https://github.com/SangbitDas/bcs-dataset) repository has a separate `DATA_LICENSE.md`. It explicitly states that its dataset is not MIT, that underlying question text, explanations and images remain with original publishers, and that the uploader does not warrant a separate publisher license. The app may link to this repository for research, but must not bulk-import or redistribute its dataset until permission/legal clearance is obtained.

MIT/GPL application-code licenses from other repositories do not automatically license third-party question data stored in those repositories. Review code and content licenses separately.
