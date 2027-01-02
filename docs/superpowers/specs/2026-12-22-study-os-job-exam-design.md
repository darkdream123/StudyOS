# Study OS Job Exam Platform — Product Design

**Date:** 2026-12-22  
**Status:** Implementation brief for the Study OS repository

## Intent
Turn Study OS from a personal study dashboard into a mobile-first, Bengali-first, free/open-source preparation workspace for Bangladesh competitive recruitment exams. It should help one learner choose exam tracks, discover legal study resources, practise questions, review mistakes, and follow a daily plan. It is an independent educational product, not a government service.

## Current state found
- The existing application is a static PWA built with HTML, CSS and one large JavaScript file.
- Dashboard, planner, subjects, manually entered question bank, manual mock-test score log, Pomodoro, notes, URL resource vault, basic analytics and JSON backup exist.
- Study records are stored only in browser localStorage; there is no cloud database, account system, PDF reader or ingestion pipeline.
- A Job Exam Library page was added on main in the previous task. It is currently a small external-resource directory, not a verified question database.
- There are no automated tests. The existing code has inline event handlers, weak imported JSON validation, URL scheme validation gaps and UTC-based date selection.

## Audience and outcome
Primary user: Bangladesh job candidate preparing for multiple public recruitment exams on a phone, with intermittent connectivity and a preference for free materials. Success means the learner can select target exams, practise real-source questions, understand explanations, track mistakes, and see a realistic daily routine without paying or needing a powerful device.

## Goals
1. Cover BCS, BPSC non-cadre, bank recruitment, primary teacher, NTRCA, ministry/directorate, railway, police, BJS/Bar Council, nursing and other public recruitment exam families.
2. Provide separate exam shelves and a shared common-subject question bank.
3. Store source provenance for every historical question: exam, year, source URL, source type, page/section locator, verification status and answer-review status.
4. Distinguish verified historical questions from secondary-source claims, syllabus-core items, teacher recommendations and AI predictions.
5. Use transparent importance scoring; never invent repetition counts or promise likely exam appearance.
6. Provide practice, timed mock tests, explanations, bookmarks, mistake notebook, revision scheduling and progress analytics.
7. Provide an organized resource directory with official syllabus/circular links and legally accessible books/PDFs. Do not copy paid/copyrighted books into the app.
8. Provide a daily plan generated from target exams, available study time, weak areas and revision needs.
9. Keep the app free, open-source, low-bandwidth, installable and useful offline.
10. Preserve the existing Study OS features and provide JSON export/import.

## Non-goals for the first release
- Reproducing competitor branding, layouts, proprietary question banks or paid courses.
- Scraping behind logins, paywalls or private social groups.
- Rehosting copyrighted books, video classes or paid course materials.
- Claiming that a question will appear in a future exam.
- Requiring an account, paid AI API, or paid infrastructure for core local study functions.
- Public multiplayer/live contests, payment, ads, and large-scale social features.

## Approaches considered
1. **Static PWA + local-first data (recommended for first usable release):** keep the current zero-dependency stack, add focused modules and versioned JSON data files, persist user activity locally, allow import/export, and link to external source documents. It deploys cheaply on Vercel and works offline after first visit. Limitation: no automatic multi-device sync or shared user accounts.
2. **Next.js + Supabase:** stronger multi-device sync, accounts, storage, ingestion APIs and admin curation. Better long-term multi-user platform, but requires database configuration, RLS, migrations, storage policies and ongoing free-tier quota management. Not a responsible silent upgrade without provisioning/credentials.
3. **Native Android-first:** strongest device integration and Play Store packaging, but duplicates the web product and slows delivery. A responsive PWA can be installed on Android first; native packaging can follow.

**Chosen implementation:** Approach 1 now, designed so data schemas and services can later migrate to Supabase without changing question provenance semantics. This preserves the current deployed app and avoids inventing cloud credentials.

## Product information architecture
- Home / Today: daily study plan, quick practice, due revisions, next deadlines.
- Exam Tracks: BCS preliminary/written/viva; BPSC non-cadre; banks; primary; NTRCA; ministry/directorate; railway; police; nursing; BJS/Bar Council; other recruitment.
- Question Bank: exam → subject → chapter → topic; filter by year, source status and importance.
- Practice: untimed practice, timed quiz, full mock, custom quiz.
- Review: answer explanation, bookmark, mark difficult, mistake notebook, spaced repetition.
- Study Materials: concise original notes, formulas, vocabulary, current-affairs reading list and external video/official sources.
- Resource Library: PDFs/books/official circulars with access and rights metadata; open externally or use browser PDF viewer where a direct public PDF exists.
- Planner: daily routine, recurring study blocks, exam countdown, revision intervals.
- Analytics: accuracy by subject/topic, attempt history, streak, weak areas, time spent.
- Settings: Bengali/English, export/import, offline status, data provenance and privacy.

## Competitor research and product lessons
Google Play listings reviewed on 2026-12-22:
- Live MCQ: live exams, offline section, video/PDF/audio materials, study groups, quiz games, job circulars, bookstore and analytics.
- BCS Prostuti: 90k+/100k+ question claims, daily/weekly tests, merit lists, timed past papers and weak-subject statistics.
- Somadhan: multi-exam historical question banks, daily GK/current affairs and AI learning tools.
- Ochinpur: exam/year/organization shelves, grammar reading mode, live contest, streaks, weak-topic stats and mistake notebook.
- Bidya: subject quizzes, prelim/written/viva, analytics and short daily practice.
- BD Merit: large question-bank claim, live model tests, circulars, current affairs and smart search.
- eStudyBD: topic-wise tests, AI explanations/photo question helper, daily tests, current affairs and CV builder.
- Prochesta/Prostutii: gamification, live tests, leaderboards, roadmap and weak-topic analytics.
- Open-source reference: AnkiDroid (GPL-3.0) demonstrates spaced repetition, offline decks, detailed stats and portable flashcards.

These are feature references only. User interface and data must be original; Play Store descriptions and download counts are claims by their developers, not independently audited content volume.

## Data quality and ranking rules
Each question record must retain:
- stable ID, original wording, normalized wording, subject/chapter/topic, type, options, answer, explanation;
- exam name, stage, year and occurrence records;
- source title, creator/authority, canonical URL, source type, accessed date and locator;
- provenance class: verified_historical, historical_claim_needs_verification, teacher_recommended, syllabus_core, AI_prediction;
- answer status: verified, needs_review, disputed;
- license/access note and confidence.

Importance score out of 100:
- repetition frequency 30;
- spread across distinct exam papers 20;
- recency 15;
- syllabus importance 15;
- relevance across target exam families 10;
- verified teacher recommendation 10.
75–100 = highest priority; 50–74 = important; below 50 = potential/low evidence. AI predictions never receive historical repetition points. Show score coverage and confidence.

## Technical design
- Keep HTML/CSS/vanilla JS for this release; avoid runtime dependencies.
- Separate app modules into files rather than extending the existing monolithic app.js.
- Use versioned static JSON for public curated data and localStorage/IndexedDB for learner records.
- Validate imported data and all outbound URLs; allow only https/http.
- Use browser-native PDF open links; do not claim local PDF storage where none exists.
- Provide a documented JSON schema and CSV/JSON import/export.
- Add automated Node tests for pure question ranking, deduplication and schedule generation; add browser smoke tests when the repo can support them.
- Keep all content data source-attributed and license-aware.

## Release gates
- No fabricated historical questions, year labels, repetition counts, or answer keys.
- No copyrighted bulk book copies.
- Core practice, mock, review, planner, resource links, backup and offline shell must work on mobile.
- All public source links must be clearly labeled as external and independently verified before being marked official.
- Open-source license and contribution guidelines must cover code and distinguish third-party content rights.
