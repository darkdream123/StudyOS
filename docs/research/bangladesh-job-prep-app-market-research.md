# Bangladesh Job-Exam Preparation Apps — Product Research

Research date: 23 December 2026  
Product: Study OS / Bangladesh Job Prep Studio  
Scope: Google Play Store listings and publicly visible review excerpts. Store descriptions are publisher claims, not independently audited product capabilities.

## Executive summary

The category is crowded. Established products already offer large question banks, past-paper practice, timed/live mock tests, explanations, subject analytics, flashcards, video lessons, offline reading and leaderboards. Study OS should not compete by claiming a larger question count. Its strongest differentiator should be a transparent, source-audited preparation workspace that connects a candidate's chosen exams, verified question provenance, 4-hour study routine, revision and personal progress without locking core study data behind a subscription.

## Competitor scan

| Product | Store signals observed | Promoted capabilities | Product lesson |
|---|---|---|---|
| Live MCQ | 1M+ installs; 4.6 rating; about 29.1K reviews | Live exams, offline section, study materials, video/audio, groups, quiz games, smart search, job updates, flexible scheduling | Broad coverage and community/competition are strong retention mechanisms. |
| BCS Prostuti | 500K+ installs; 4.6 rating; about 7.9K reviews | 90K+ questions, weekly/daily tests, custom tests, detailed analytics, wrong-answer revision, e-books/video, bookmarks, dark mode | Personalised tests and post-test diagnosis are category expectations. |
| SOMADHAN | 10K+ installs; 4.7 rating; 585 reviews | Free positioning, past questions, live mock, AI helper, daily GK, notebook, planner, quiz battle | A genuinely useful free tier can be a strong positioning angle. |
| Chorcha Jobs | 50K+ installs; 4.4 rating; about 1.07K reviews | Practice, mock tests, flashcards, explanations, job circulars with source links | Source-linked notices and flashcard revision are useful; avoid restrictive practice limits. |
| Job Solution Book BD | 100K+ installs; 4.2 rating; 906 reviews | Previous questions and solutions, subject chapters, daily current affairs | Simple question-bank and daily update experience remains valuable. |
| BCS Question Bank (Tech Easy Life) | 50K+ installs | 22K+ solved MCQs claimed, exam/year organisation, subject-wise practice, timed negative-marking tests | Exam/year provenance should be visible on each question, not hidden in metadata. |
| Prochesta | Newly listed / early store presence | 20K+ MCQs claimed, live exams, 1v1 battles, analytics | Live and social practice are differentiators but should follow core quality and reliability. |
| MCQ Era | 100+ installs | Free/no-ad positioning, BCS past questions, circular alerts, topic practice | A light, low-data, ad-free study flow can appeal to budget-conscious candidates. |

## Public review signals

These are examples from the visible review excerpts, not a statistically representative review analysis:

- BCS Prostuti: one recent reviewer disliked a colourful UI update and preferred the previous minimal interface. Older excerpts raise subscription-price concerns and report perceived answer-key inconsistencies. Product response: restrained visual hierarchy, optional accent colour, visible answer-source/correction process, and affordable/free essential practice.
- SOMADHAN: a reviewer praised the free service but reported lag on older/low-powered phones and non-chronological current-affairs organisation. Product response: lightweight pages, local caching, pagination, chronological filters, and low-memory testing.
- Chorcha Jobs: a reviewer wanted more practice questions without extra payment; another reported an update loop that prevented opening the app. Product response: no artificial core-practice cap, safe service-worker updates, rollback-ready releases and smoke tests.
- Live MCQ: visible excerpts praise the learning experience; the listing highlights a broad feature set. Product response: build a focused, calm interface rather than cloning a crowded super-app.

## Strategic positioning for Study OS

**A transparent, low-cost, personal job-exam operating system — not another unverified mega question bank.**

1. Verified-question ledger: every historical question carries exam, year, organisation, paper/source URL, page or timestamp, verification state, answer reviewer and correction history.
2. Confidence labels: verified historical, historical claim needs verification, teacher recommended, syllabus core, AI prediction. Never present a prediction as a past question.
3. Cross-exam topic map: map BCS, bank, primary, NTRCA, non-cadre, ministry/directorate, railway and police topics to a shared syllabus graph.
4. Personal 4-hour planner: the current 240-minute routine, daily completion, weak-topic reallocation, spaced revision and exam-date countdown.
5. Question practice: learn mode, timed mode, full mock, negative marking by exam pattern, bookmarks, mistake notebook and repeat-wrong questions.
6. Resource vault: official syllabi, legal open resources, user-authorised uploads and links to original Facebook/YouTube/Drive sources. Do not mirror copyrighted paid books.
7. AI tutor with guardrails: explain a question from its source, solve an uploaded/photo question, generate practice variations, and clearly mark AI-generated content.
8. Offline-first, low-data mobile UX: small assets, no auto-playing video, searchable local cache, background sync only when a backend exists.
9. User-owned data: JSON backup/restore, export questions/notes, and optional cloud sync later. No mandatory login for local study.
10. Reliability and trust: report a wrong answer, show review status, maintain audit trail, and test every release on low-end Android viewport sizes.

## Recommended information architecture

- Home: today's 4-hour target, current exam goals, next session, due revisions, recent mock result.
- Exams: exam-family selection, syllabus progress, exam-specific pattern and date.
- Practice: subject → chapter → topic; learn/timed modes; filters for exam/year/source/verified status.
- Mock tests: official-pattern templates, custom tests, negative marking, review screen.
- Revision: wrong-answer notebook, bookmarks, flashcards, spaced repetition.
- Resources: official source directory, Facebook/YouTube source catalogues, PDFs and user uploads with rights/access metadata.
- Planner: 240-minute daily plan, weekly rotation, reminders and calendar.
- Analytics: accuracy by subject/topic, speed, mock trend, weak topics, revision due.
- Settings: Bangla/English, dark/light, font size, offline cache, backup/restore, privacy.

## Design principles

- Bangla-first, English technical terms where conventional.
- Quiet visual hierarchy: one primary action per screen, limited accent colours, no excessive gamification.
- Mobile-first bottom navigation; desktop sidebar.
- Large tap targets, adjustable type, high contrast and keyboard accessibility.
- Display provenance badges and confidence warnings close to each question.
- Separate official information from independent educational content.
- Keep the interface fast on low-end Android devices and unstable connections.

## Current prototype implementation

A new responsive job-prep.html prototype was added to the Study OS repository. It includes:
- Home dashboard with daily 240-minute progress.
- Exam goal selector for BCS, bank, primary, NTRCA, non-cadre, ministry, railway, police and other jobs.
- Daily 4-hour checklist.
- Demo MCQ practice with immediate explanations and local answer tracking.
- Resource directory with BPSC, competitor app listings and the Rasel Sir Facebook resources.
- Local progress analytics and JSON backup.
- Responsive desktop sidebar and mobile bottom navigation.

Prototype limitations:
- Sample MCQs are explicitly labelled demo content, not verified previous-year questions.
- No authentication, cloud database, cross-device sync, live leaderboard, live exams, OCR pipeline or automated Facebook crawler is connected.
- Resource cards are a manually curated starter set. Page-feed collection remains partial.
- Local progress is stored in this browser only.

## Next implementation priorities

P0 — trust and correctness:
- Add a canonical question schema and source/occurrence tables.
- Build question review/correction workflow.
- Add test fixtures and automated checks for timer, local date, backup import and rendering.

P1 — actual learning loop:
- Implement question bank ingestion, search, filters and exam/year metadata.
- Add timed test engine with configurable negative marking and detailed review.
- Add mistake notebook, bookmarks and spaced repetition.

P2 — durable platform:
- Add optional Supabase sync, user-owned data export/deletion and offline conflict handling.
- Add OCR/PDF extraction with human review and rights metadata.
- Add official circular feed with source links and deadline alerts.

P3 — community/AI:
- AI tutor with source-grounded explanations and confidence labels.
- Live exams, friend battles and leaderboards only after question quality and backend reliability are established.

## Sources

- Live MCQ: https://play.google.com/store/apps/details?id=com.livemcq.livemcq
- BCS Prostuti: https://play.google.com/store/apps/details?id=com.bcsprostuti.tanim.bcsprostuti
- SOMADHAN: https://play.google.com/store/apps/details?id=com.somadhan.ai
- Chorcha Jobs: https://play.google.com/store/apps/details?id=com.chorcha.jobs
- Job Solution Book BD: https://play.google.com/store/apps/details?id=com.classnotebd.jobsolution
- BCS Question Bank: https://play.google.com/store/apps/details?id=com.techeasylife.bcsallquestion
- Prochesta: https://play.google.com/store/apps/details?id=com.minimaticsolutions.prochesta
- MCQ Era: https://play.google.com/store/apps/details?id=com.algorixit.mcqera
- BCS Prostuti (THBD IT): https://play.google.com/store/apps/details?id=com.rtdev.jobSolution
