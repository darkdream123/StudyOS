# Study OS

A personal, installable, offline-first study dashboard. This first release is a static PWA and requires no account, database, or paid service.

## Features
- Dashboard with study task overview and subject progress
- Study planner with due dates, subject and priority
- Subject tracker with weekly goals and completed hours
- Question bank with answers and topics
- Mock-test score history
- Pomodoro focus timer and session log
- Notes and resource links
- Basic analytics
- JSON export/import backup
- English/Bangla interface toggle
- Responsive layout and offline service-worker cache

## Run locally
Open `index.html` in a browser. For PWA installation and service-worker support, serve this directory over HTTP, e.g. `python -m http.server 8000`, then visit `http://localhost:8000`.

## Deploy
Import this repository into Vercel as a static project. No build command is required; the output directory is the project root.

## Data and privacy
Data is stored in browser `localStorage` on the device. It is not synced across devices and can be lost if browser storage is cleared. Use Settings & backup to export JSON regularly. This version intentionally has no authentication or cloud database.

## Roadmap
- Cloud sync with explicit opt-in
- Calendar integration and recurring plans
- Timed quiz engine and question import
- Charts and subject-level analytics
- Accessibility and automated test coverage

## License
MIT
