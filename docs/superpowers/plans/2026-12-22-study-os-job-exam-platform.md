# Study OS Job Exam Platform Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver a mobile-first, Bengali-first, free/open-source Bangladesh job-exam preparation PWA built on the existing Study OS static app.

**Architecture:** Keep the zero-dependency HTML/CSS/JavaScript app and add isolated Job Exam modules with versioned, source-attributed JSON datasets. Learner data remains local-first with safe import/export; external PDFs and books are linked with rights metadata, not copied.

**Tech Stack:** HTML5, CSS, vanilla JavaScript, JSON, Node built-in test runner, Vercel static hosting.

**Spec:** `docs/superpowers/specs/2026-12-22-study-os-job-exam-design.md`

## Global Constraints
- Core functionality must not require paid APIs, accounts, ads or subscriptions.
- Public historical questions require inspectable exam/year/source evidence.
- Never fabricate answer keys, occurrence counts or prediction confidence.
- Do not scrape behind logins/paywalls or rehost copyrighted books/courses.
- External links must be HTTP(S) only.
- Preserve existing Study OS modules and local JSON backup compatibility where possible.
- All learner-specific state stays in the browser in this release.

## Review Focus
- Malformed/imported JSON and older backup versions must not crash or silently erase data.
- URLs using javascript:, data: or other unsafe schemes must never be rendered as clickable resources.
- Bangladesh local date must be used for daily plan and exam countdown.
- Questions without verified exam/year/source must never count as historical repetitions.
- Mobile screens and offline-first usage must remain usable with a slow connection.

---

### Task 1: Document competitor research and data rights

**Files:**
- Create: `docs/research/bangladesh-job-prep-app-landscape.md`
- Create: `docs/research/content-rights-and-sourcing.md`

**Interfaces:**
- Produces: feature benchmark and content acceptance policy for later modules.

- [x] Write source-backed benchmark for Live MCQ, BCS Prostuti, Somadhan, Ochinpur, Bidya, BD Merit, eStudyBD, Prochesta/Prostutii and AnkiDroid.
- [x] Record which features are product inspiration vs prohibited content copying.
- [x] Document rights metadata, official-source preference, and historical-question evidence rules.
- [x] Review that every competitor claim links to its Play Store/source listing.

### Task 2: Add testable exam data and scoring core

**Files:**
- Create: `data/exams.json`
- Create: `data/resources.json`
- Create: `data/questions.schema.json`
- Create: `src/job-exam-core.js`
- Create: `tests/job-exam-core.test.js`

**Interfaces:**
- Exports: `normalizeQuestionText(text)`, `getVerifiedOccurrences(question)`, `scoreQuestion(question, context)`, `filterResources(resources, filters)`.
- Question records preserve occurrence-level exam/year/source and provenance classes.

- [x] Write failing tests for normalization, verified-only occurrence counts, score calculation and resource filtering.
- [x] Run `node --test tests/job-exam-core.test.js`; confirm expected failures.
- [x] Implement only the pure functions required by tests.
- [x] Run the test again and require all tests to pass.
- [x] Add official exam authority/resource metadata and source catalog; do not create fake historical question records.

### Task 3: Build job exam preparation workspace

**Files:**
- Create: `job-prep.html`
- Create: `job-prep.css`
- Create: `job-prep.js`
- Modify: `index.html`

**Interfaces:**
- Consumes: `data/exams.json`, `data/resources.json`, `src/job-exam-core.js`.
- Produces: separate exam tracks, resource filters, daily plan preview, question-practice shell, and navigation from Study OS.

- [x] Add a failing browser-independent test for resource URL validation and schedule generation before implementation.
- [x] Implement responsive Bengali-first screens with English toggle, search, exam filters and external-resource access.
- [x] Ensure no login, paid API or remote runtime dependency is required.
- [x] Run all Node tests and syntax checks.

### Task 4: Add daily routine and revision engine

**Files:**
- Create: `src/study-scheduler.js`
- Create: `tests/study-scheduler.test.js`
- Modify: `job-prep.js`

**Interfaces:**
- Exports: `buildDailyPlan({availableMinutes, examTracks, weakTopics, dueReviews, date})`.
- Produces: prioritized schedule blocks; never invents exam dates.

- [x] Test exact time-budget allocation, no negative durations, due-review priority and empty input.
- [x] Implement deterministic scheduler with transparent reasons per block.
- [x] Add user-adjustable daily availability and save plan locally.
- [x] Run all tests.

### Task 5: Secure data and preserve existing Study OS

**Files:**
- Modify: `app.js`
- Create: `src/storage.js`
- Create: `tests/storage.test.js`

**Interfaces:**
- Exports validated import/export helpers and safe URL validation.
- Existing dashboard, planner, subjects, notes, focus and resource vault remain available.

- [x] Write failing tests for invalid backup schema and unsafe resource URL schemes.
- [x] Implement validation and HTTP(S)-only links.
- [x] Use Bangladesh local date in date-dependent logic.
- [x] Keep backward compatibility with existing `studyos-v1` local backup.
- [x] Run all tests and syntax checks for new modules; legacy `app.js` receives browser smoke test.

### Task 6: Quality, accessibility, PWA and release documentation

**Files:**
- Modify: `README.md`, `manifest.webmanifest`, `sw.js`, `LICENSE`
- Create: `CONTRIBUTING.md`, `PRIVACY.md`, `docs/RELEASE-CHECKLIST.md`

**Interfaces:**
- Produces: reproducible local setup, content contribution rules, PWA install guidance and deployment checklist.

- [x] Add keyboard focus, semantic labels (basic controls and labels; full accessibility audit remains pending). and responsive/mobile smoke checks.
- [x] Version service-worker cache and ensure failed asset fetches do not return HTML for non-navigation requests.
- [x] Document that current release is local-first and has no cloud sync.
- [x] Run unit tests and preview browser smoke test; production merge/deploy verification remains pending.
- [ ] Report unresolved items honestly; do not call Play Store publication complete until an Android package and Play Console release are approved.


## Execution notes (2026-12-22)
- Implemented on branch `feature/job-exam-prep-platform`; not merged to `main`.
- Unit tests: 14 passing across question scoring, mock engine, URL validation, spaced repetition, backup validation and scheduler.
- Preview deployment reached READY and browser smoke test verified the Job Prep page, exam cards, resource filtering, routine generation, and Practice Lab navigation.
- The historical question dataset remains empty by design until records can be independently verified against exam/year/source evidence. This is the main content blocker for full exam practice.
- The full timed mock test and flashcard UI use imported/local questions; no nationwide historical question collection has been ingested yet.


## Scope extension (2026-12-22)
- Expanded the catalog from 12 to 17 tracks: private banks/financial institutions, defence/armed forces, ICT/technical recruitment, corporate/NGO/development sector, and public university/education institution jobs.
- Added Army, Navy, Air Force, BCC, UGC and Bdjobs resources. Their browser audit status is explicitly `not_checked` until individually verified.
- Current resource catalog: 35 unique links.


## Starter practice pack (2026-12-22)
- Added 30 original MCQs across Bangla, English, Mathematics, Bangladesh Affairs, ICT and Science.
- Every item is explicitly marked `authored_practice`, has zero historical occurrences, and is marked `needs_review` pending educator review.
- Each item includes an educational reference link. These are starter practice questions, not reconstructed or claimed past papers.


## First-run question seed fix (2026-12-22)
- Fixed a missing `data/questions.json` fetch in the Job Prep initializer that had left the UI at 0 questions despite the starter pack being present in the repository.
- Added a one-time seed helper shared by Job Prep and Practice Lab; it preserves existing user questions and does not re-seed after a user intentionally clears a previously seeded bank.
- Added three regression tests for first-run seeding, existing-data preservation and cleared-bank behavior.
