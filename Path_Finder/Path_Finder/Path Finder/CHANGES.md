# PathFinder — What's New

This build adds the features you asked for on top of the existing PathFinder app.

## 1. Login & Signup
- New `/login` and `/signup` pages (see `frontend/src/pages/Login.jsx`, `Signup.jsx`).
- Accounts are stored locally in the browser (`frontend/src/services/auth.js`) — this
  is a prototype auth layer, not a production auth system. Sign up once on a device,
  then log in with the same email/password.
- All dashboard routes (`/dashboard`, `/careers`, `/learning-path`, etc.) and
  `/onboarding` now require login, enforced by `ProtectedRoute`.
- Logging out is available from the top-right icon in the dashboard topbar.

## 2. Assessment Scoring (already existed, verified working)
- Taking any quiz under **Assessments** grades it immediately and shows a
  results screen with your score, pass/fail status, and a topic-by-topic
  breakdown.

## 3. Study Streak — now actually turns on
- The streak used to be a fixed, fake number. Now it starts at **0 / inactive**
  and only switches on the moment you submit your first assessment. It then
  increments once per additional day of activity (`applyStreakUpdate` in
  `frontend/src/services/api.js`). You'll see it reflected on the Dashboard,
  Progress page, and the Assessment results screen.

## 4. Notifications
- The bell icon in the topbar is now a live notifications dropdown
  (`NotificationsPanel.jsx`) with an unread-count badge. You'll get a
  notification when you attempt an assessment, when your streak updates, and
  when you apply to a job.

## 5. Jobs section
- New **Jobs** page in the sidebar, showing open roles filtered by your
  selected career domain (from onboarding), with the ability to switch domains
  and "Apply" to a role (mock — records a notification).

## 6. "Steps to reach your goal"
- The Learning Path page now shows a live "Still X steps to reach your goal"
  banner, both in the top readiness strip and inside each module's detail
  panel — it recalculates from your actual completion progress.
- The Assessment results screen and the Progress page show the same stat.

---

## Running it locally

### Frontend
```bash
cd "Path Finder/frontend"
npm install
npm run dev       # http://localhost:5173
```

A production build is already included in `frontend/dist/` — you can preview
it directly with:
```bash
cd "Path Finder/frontend"
npm install
npm run preview   # http://localhost:4173
```

### Backend (optional)
The frontend works standalone (all data is mocked locally), but if you want
the FastAPI backend running too:
```bash
cd "Path Finder/backend"
pip install -r requirements.txt
uvicorn main:app --reload
```

### First run
1. Open the app → **Get Started** → **Sign Up**.
2. Complete onboarding (pick a career, rate your skills, set your pace).
3. Explore the Dashboard, take an Assessment to trigger your streak, check
   Notifications, and visit the new Jobs page.
