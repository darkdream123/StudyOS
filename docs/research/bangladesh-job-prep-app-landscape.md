# Bangladesh Job-Preparation App Landscape

**Research date:** 2026-12-22  
**Method:** Public Google Play listing descriptions and public project pages. Feature claims and download/review metrics are publisher-provided listing data, not independently audited.

## Google Play apps reviewed

| App | Listing signal | Features worth learning from | Product gap/opportunity |
|---|---|---|---|
| [Live MCQ](https://play.google.com/store/apps/details?id=com.livemcq.livemcq) | 1M+ installs; 4.6 rating; 29.1K reviews shown in listing | Live exams, offline section, PDF/audio/video materials, groups, quiz games, bookstore, smart search, topic/job solutions, exam schedule and analytics | Strong benchmark, but paid/premium model and proprietary content; build an open, transparent, local-first alternative |
| [BCS Prostuti](https://play.google.com/store/apps/details?id=com.bcsprostuti.tanim.bcsprostuti) | 500K+ installs; 4.6 rating; ~7.9K reviews | 90k+/100k+ question claims, daily/weekly model tests, merit list, timed past papers, subject performance | Make provenance visible for every historical question and avoid unverified volume claims |
| [Somadhan](https://play.google.com/store/apps/details?id=com.somadhan.ai) | 10K+ installs; 4.7 rating; 585 reviews | BCS, bank, primary, non-cadre, NTRCA, ministry/agency question bank, daily GK, AI tools | Need independently auditable source/year metadata and non-AI answer verification |
| [Ochinpur](https://play.google.com/store/apps/details?id=com.ochinpur.app) | New listing; 100+ installs shown | Exam/year/organization shelves, grammar reading mode, live contest, streaks, weakness stats, mistake notebook | Strong information architecture; avoid requiring sign-in for core offline reading/practice |
| [Bidya](https://play.google.com/store/apps/details?id=com.goappsbd.bidyapp) | 5K+ installs shown | Prelim/written/viva, subject quizzes, short daily practice, analytics, Bengali UI | Add clear historical vs authored practice distinction |
| [BD Merit](https://play.google.com/store/apps/details?id=com.bdmerit.education) | 100K+ installs; 3.8 rating; ~550 reviews | Large question-bank claim, live tests, circulars, current affairs, smart search, ad-free claim | Strong filters, transparent sourcing and no ads |
| [BCS Prostuti / eStudyBD](https://play.google.com/store/apps/details?id=com.rtdev.jobSolution) | 5K+ installs shown | AI explanations, photo-question help, topic tests, daily quizzes, current affairs, CV builder | AI must cite references and be clearly optional; do not depend on paid AI for core study |
| [Prochesta](https://play.google.com/store/apps/details?id=com.minimaticsolutions.prochesta) | Recent listing | 20k+ original MCQ claim, live tests, 1v1 battle, performance analytics | Gamification can be optional and non-distracting |
| [Prostutii](https://play.google.com/store/apps/details?id=com.arstudio.prostuti) | Recent listing; 1K+ installs shown | Gamified roadmaps, XP/streaks, live exams, topic roadmap, weak-topic analytics | Use learner-controlled goals; don't imply XP equals exam readiness |
| [JobAim](https://play.google.com/store/apps/details?id=com.jobaim.livemcq) | Recent listing; 100+ installs shown | MCQ explanations, live tests, exam notices, practice history, leaderboard | Use official-source links for notices and no leaderboard requirement |
| [Job Solution Book BD](https://play.google.com/store/apps/details?id=com.classnotebd.jobsolution) | 100K+ installs; 4.2 rating; 906 reviews | Previous-year solutions, subject chapters, daily current affairs | Need exam/year/source locator and rights metadata |
| [Oddhoyon](https://play.google.com/store/apps/details?id=com.oddhoyon.ai) | 10K+ installs; 4.3 rating; 645 reviews | Large multi-level question bank, AI tutor, photo-based explanation, model tests | Keep this product focused on recruitment exams and use AI only as an assistive layer |
| [Porashona](https://play.google.com/store/apps/details?id=com.porashona.porashona) | New listing | 53k+ MCQ claim, Bangla lessons, timed tests, live quiz battles | Use quality/verified counts rather than raw quantity marketing |
| [MCQ Era](https://play.google.com/store/apps/details?id=com.algorixit.mcqera) | New listing | No ads/no subscription claim, question explanations, job circular notifications, BCS special papers | Aligns with free-first goal; check ongoing content provenance |
| [XAM BD](https://play.google.com/store/apps/details?id=xam.bd) | 500+ installs shown | Question database, AI explanations, live exam engine | Source and answer review workflow should be visible |

## Open-source reference

- [AnkiDroid](https://github.com/ankidroid/Anki-Android) — GPL-3.0; offline flashcards, spaced repetition (FSRS), detailed statistics, media support and portable decks. Borrow the learning pattern, not its interface or code unless license obligations are followed.
- [AnkiDroid on F-Droid](https://f-droid.org/packages/com.ichi2.anki/) — confirms its open-source distribution and flashcard workflow.

## Recommended original feature set

1. Exam track selector with separate shelves for BCS prelim/written/viva, BPSC non-cadre, bank, primary, NTRCA, ministry/directorate, railway, police, nursing, BJS/Bar Council and other public recruitment.
2. Common question bank with exam/year/source occurrence records; subject → chapter → topic filters.
3. Practice mode, timed quiz, full mock test, custom quiz and review mode.
4. Mistake notebook, bookmarks, difficult-question flags and spaced repetition.
5. Daily plan, recurring study blocks, exam countdown and weak-topic allocation.
6. Bengali-first concise notes, vocabulary, formulas, current-affairs reading list and PDF resource catalog.
7. Offline-first PWA, local backup/import, CSV/JSON export and accessible mobile interface.
8. Source audit view and confidence labels; no fake predictions or unverifiable repetition counts.

## Important limitations
- Google Play listing text is a feature inventory, not independent validation of content quality or question counts.
- Do not copy proprietary question banks, app screenshots, branding, lesson text or paid PDFs.
- The app must state it is independent and not affiliated with any government authority.

## Additional open-source and public-code projects

These repositories were inspected through their public README/license files on 2026-12-22:

- [9Th-Grade AI](https://github.com/9thgradeai/9th-grade-ai-next) — MIT-licensed application code; full-stack taxonomy, custom exam engine, question bank, mock tests, SRS flashcards, planner and bilingual AI tutor. The code license does not automatically settle the rights of every third-party question/content file.
- [BCS Console](https://github.com/SangbitDas/bcs-console) — GPL-3.0 application code; 10th–50th BCS practice, negative marking, timed full tests, mistake bank and subject analytics. Review GPL obligations before copying code.
- [Job Exam Helper](https://github.com/tbahsan/job-candidate-suite) — MIT code; offline Bengali-first PWA with eligibility/age tools, exam scoring, cadre preference and syllabus/circular tracking.
- [BCS Prep: Preliminary](https://github.com/AbirHasanPiash/bcs-prep) — public source and live PWA with topic notes, mock tests, flashcards and planner; no repository LICENSE file was verified in this review, so link only.
- [BCS Question Dataset](https://github.com/SangbitDas/bcs-dataset) — README claims 5,350 questions for 41 papers. Crucial: its separate DATA_LICENSE.md explicitly says the dataset is NOT MIT and underlying content rights remain with original publishers (primarily Uttoron and/or PSC). Do not bulk-copy or redistribute it without permission/legal clearance.

### Architecture lessons to adopt
- Deep syllabus taxonomy and subject/topic/subtopic filters.
- Full-length BCS mock simulation with 200 questions, 120-minute timer, +1/−0.5 scoring and answer review.
- SRS flashcards, bookmarks and mistake bank.
- Offline-first PWA and export/import.
- Evidence-aware content data separated from app code.

The existing Study OS implementation takes inspiration from these feature patterns only; it does not copy their code, UI assets, or question datasets.


## Open-source project review (GitHub, 2026-12-22)

| Project | License / architecture | Useful ideas | Reuse decision |
|---|---|---|---|
| [9Th-Grade AI](https://github.com/9thgradeai/9th-grade-ai-next) | MIT code; Next.js 16, React 19, Prisma/Postgres; Node 22+; AI provider configuration for tutor features | 330+ question bank claimed in README, 10-subject/348-node syllabus taxonomy, custom exam engine, mock tests, SM-2 flashcards, adaptive planner, bilingual AI tutor, question image solver, tests and API routes | Strongest full-stack architecture reference. Code may be reused under MIT terms, but evaluate dependencies and secrets before migration. It is not a drop-in static Vercel app. |
| [BCS Console](https://github.com/SangbitDas/bcs-console) | GPL-3.0 code; BCS-focused web app and Android APK link in README | Exam engine, syllabus-aware preparation, topic taxonomy, question bank and offline/mobile design | Reuse only if willing to comply with GPL-3.0 obligations for derivative distributions. Do not copy its branding. |
| [Job Exam Helper / Job Candidate Suite](https://github.com/tbahsan/job-candidate-suite) | MIT code; Bengali-first offline PWA | Teletalk photo/signature sizing, age/eligibility calculator, cadre preference strategy, offline syllabus tracking | Useful complementary tools; candidate personal data should remain local and secure. |
| [BCS Preliminary Question Bank dataset](https://github.com/SangbitDas/bcs-dataset) | Code is MIT, but **dataset is not MIT**. Its DATA_LICENSE.md says underlying questions, explanations and images remain copyrighted by original publishers and the repo does not grant a redistribution license. | Repository claims 5,350 questions across 41 BCS exams and documents its provenance | **Do not import or rehost its question data** without permission from the rights holders. This is a key example of why repository-level MIT badges do not automatically license datasets. |

### Architecture recommendation
The existing Study OS is a static, local-first PWA. Keep that lightweight edition as the free offline shell, but use 9Th-Grade AI as the strongest reference if/when a full multi-user version is built. A full-stack migration would require PostgreSQL/Supabase, secure environment variables, migrations, authentication or an explicit single-user mode, RLS/access rules, and a verified content pipeline. Do not assume AI API features are free simply because the repository is MIT.

### Content-rights finding
A repository can license its source code while explicitly withholding rights to the question dataset. Study OS must store separate code, question-content and PDF rights metadata. A public GitHub URL is not permission to copy the underlying exam content.
