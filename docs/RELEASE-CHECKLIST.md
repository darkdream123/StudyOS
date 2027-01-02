# Release Checklist

## Product
- [x] Job exam tracks and resource directory added.
- [x] Local question creation and JSON question-pack import added.
- [x] Evidence-based question scoring and daily plan core added.
- [x] Mistake notebook and Study OS planner handoff added.
- [x] Timed mock-test grading engine and negative marking added.
- [x] Spaced-repetition flashcard scheduler added.
- [ ] Import a curated, independently verified historical question dataset. Current starter pack contains 30 original authored-practice MCQs, not historical past-paper questions.
- [x] Add timed mock-test engine and negative marking; [ ] add richer per-question review/explanations.
- [x] Add flashcards and SM-2-style spaced repetition scheduling.
- [ ] Add PDF viewer, bookmarks, highlights and OCR pipeline.
- [ ] Add automatic circular/deadline monitor and source refresh workflow.
- [ ] Complete English localization and accessibility audit.

## Quality
- [x] Node unit tests for question scoring, schedule generation, URL validation and backup validation.
- [ ] Browser end-to-end tests on Android viewport and desktop.
- [ ] Verify offline navigation and service-worker update behavior.
- [ ] Verify all official source links and each historical question's provenance.
- [ ] Security review of all user-generated content and import paths.

## Release
- [ ] Merge approved feature branch into main.
- [ ] Verify Vercel production deployment and custom domain.
- [ ] Prepare Android TWA/Capacitor wrapper, signing key, screenshots, privacy URL and Play Store metadata.
- [ ] Complete Play Console policy review and publish only after owner approval.

## Current release status
The Job Exam Prep module is a browser-tested early-stage local-first PWA workspace, question-pack practice tool, timed mock-test/flashcard lab and resource catalog. It is not yet a complete national question bank, full mock-test platform, PDF ingestion system, multi-device cloud app or Play Store release.
