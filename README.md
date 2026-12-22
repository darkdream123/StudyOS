# Study OS

Free, open-source, Bengali-first study dashboard and Bangladesh job-exam preparation PWA.

## Current modules
- Personal dashboard, study planner, subjects, notes, Pomodoro and analytics.
- Job Exam Prep: exam tracks, official/public resource directory, local question practice, question-pack JSON import, mistake tracking, daily routine generator and Study OS planner handoff.
- Question provenance and importance scoring core.
- Timed mock test engine with negative marking and score review.
- Spaced-repetition flashcards with next-review dates.
- Local JSON backup and offline-first PWA shell.

## Exam coverage
BCS, BPSC non-cadre, public and private banks, primary teacher, NTRCA, ministries/directorates, railway, police, defence, nursing/health, ICT/technical, corporate/NGO, public universities, Bangladesh Judicial Service, Bar Council and other public recruitment.

## Run locally
Serve the repository root over HTTP (required for ES modules and service workers):
```bash
python -m http.server 8000
```
Open `http://localhost:8000` and `http://localhost:8000/job-prep.html`.

## Tests
Requires Node.js 20+:
```bash
npm test
npm run check
```

## Content quality and legal use
Historical questions require exam, year and inspectable source evidence. AI prediction, syllabus-core, teacher recommendation and verified historical records are distinct. Third-party books and paid materials are not copied or rehosted. See `docs/research/content-rights-and-sourcing.md`.

## Data and privacy
This release is local-first. Study records live in browser storage on the device; there is no cloud sync or account system. Export JSON backups regularly. Never store passwords, NID or sensitive identity information.

## Deployment
Static Vercel deployment; no build command or paid API required.

## License
Application code is MIT licensed. Third-party content has its own license and is not automatically covered by the code license.
