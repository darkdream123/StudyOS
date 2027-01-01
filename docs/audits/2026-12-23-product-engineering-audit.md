# Study OS — Engineering & Product Audit (2026-12-23)

## Verified baseline
- Default branch is a static HTML/CSS/JS PWA. No package.json or backend service was present at the audited root.
- Job Prep Studio is a second standalone HTML experience with localStorage-only state, five demo MCQs, a small hard-coded resource list and a 4-hour planner.
- The service worker caches the app shell. It does not run a server-side crawler, schedule background fetches, or deliver remote push notifications.
- The manifest currently declares an SVG icon only. There is no Android native project, signing setup, or APK build workflow.
- No authentication, cloud sync, admin moderation, content ingestion queue, structured historical question database, source review workflow, or user notification service is wired into production.

## Main gaps and risks
1. **Data coverage:** question bank is a tiny demo, not a verified nationwide historical archive. Missing exam/year/paper/page/provenance fields and answer-review lifecycle.
2. **Circular discovery:** no automated official-source monitor, normalized circular schema, duplicate detection, expiry handling, or review status.
3. **Trust:** source type, official verification, last checked time, corrections and rights status need first-class fields. Never relabel suggestions or generated questions as historical questions.
4. **Learning engine:** no timed exam engine, negative marking profiles, bookmarks, mistake notebook, spaced repetition, adaptive difficulty, written exam workflow or realistic analytics.
5. **Product architecture:** two disconnected experiences, duplicated navigation, localStorage-only data, no migration/versioning, no tests and no error telemetry.
6. **Accessibility and UX:** theme preference, font-size controls, keyboard flow, reduced motion, empty/error/loading states and install/update prompts need work.
7. **Android:** no APK pipeline, Android app ID, signing configuration, release channel or Play Store readiness checklist.
8. **Background updates:** browser background execution is not reliable for a long-running crawler. Scheduled server/CI jobs must collect data; clients then refresh from the published feed. Push alerts require a push service and explicit permission.

## Competitive feature analysis
- Live MCQ: broad exam coverage, live exams, offline study content, searchable question practice.
- BCS Prostuti: extensive question bank, timed/daily/weekly model tests, rank/merit context and weak-subject analytics.
- SOMADHAN: past-question coverage, daily GK, AI explanations and photo-question assistance.
- Chorcha: large practice catalogue, AI-generated custom sets, mock exams and progress tracking.

## Prioritized implementation roadmap
### P0 — trust and reliability
- Official circular feed, provenance, deduplication, last-checked timestamp, expiry/date validation.
- Theme system, responsive navigation, accessible controls and resilient offline state.
- Automated smoke tests, backup/restore validation and schema versioning.

### P1 — exam engine
- Timed mock tests, exam-specific negative marking, answer explanations, bookmarks, mistake notebook, review queue and topic-level analytics.
- Import workflow for CSV/JSON and a human verification queue for PDFs/OCR.

### P2 — intelligence
- AI explanations and question generation clearly marked as AI-generated; never inserted into verified PYQs.
- Adaptive revision using observed accuracy and spaced repetition.
- Optional cloud sync and admin moderation with least-privilege security.

### P3 — Android and scale
- CI-built Android wrapper APK, signing secrets and release automation.
- Push notifications backed by a server-side subscription store.
- Play Store privacy policy, data safety declaration, content rights audit and closed testing.

## Circular ingestion contract
Each record must carry: stable id, title, organization, category, source URL, source type, discovered timestamp, raw excerpt, optional published/deadline dates only when explicitly present, verification status, and content hash. Unknown values stay null. Automated extraction is discovery, not official verification. A human review must approve records before they are labelled verified.

## Android delivery status
A CI workflow can produce a debug APK artifact. A signed production APK/AAB requires owner-provided Android signing keystore and secrets. The app wrapper can load the deployed PWA so web releases appear without reinstalling, but offline behaviour remains limited by the PWA cache and network policy.
