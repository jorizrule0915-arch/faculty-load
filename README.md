# SNSU Faculty Loading & Class Scheduling

A Django system for **Program Chairs** (edit their own program) and **Deans** (view-only for their college).
One authoritative schedule produces the three official forms, so they always agree:

| Form | Code | One sheet per |
|---|---|---|
| Faculty Load | FM-SNSU-ACAD-07-2 | instructor |
| Class Program | FM-SNSU-ACAD-07-1 | section |
| Room Utilization | FM-SNSU-ACAD-07-3 | room |

Each form downloads as **Excel** (same layout as the office templates) or **PDF**.

## Quick start (Windows)

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py import_legacy   # users, college, program, courses from db_legacy.sqlite3
.venv\Scripts\python manage.py import_pilot    # BSCPE 2nd Sem 2025-2026 from the Excel folder
.venv\Scripts\python manage.py runserver
```

Sign in at http://127.0.0.1:8000/ with an existing chair or dean account.
The system administrator uses `/admin/` to add colleges, programs, buildings, users and form settings.

## How a chair works

1. **Curriculum**: courses with lecture/lab units and hours (1 lec unit = 1 h, 1 lab unit = 3 h) and lab groups.
2. **Sections**: adding a section creates its classes from the curriculum, including lab groups (CPE1A1, CPE1A2).
3. **Faculty Loading**: assign instructors; regular-vs-teaching-load totals update live. Classes can be
   **combined** (e.g. CpE 344 for CPE3A/3B), which counts as one load.
4. **Faculty load hours**: designation and deload, teaching load, consultation, research, extension, etc.
   "Suggest" fills Regular Load up to the teaching load, the rest becomes Extra Load, and other programs' classes become Service Credit.
5. **Scheduler**: auto-schedule, or click the grid to add, move or lock blocks. Every edit is conflict-checked live.
6. **Finalize**: the schedule becomes read-only. **Print & Export** produces the three forms.

## Adding another program (any college)

1. Sign in as the system administrator → **Programs & Accounts** → *Add program* (e.g. BSIT under CCIS).
2. Create its **Program Chair** account (one chair per program) and, if missing, the college **Dean** account.
3. The chair signs in, gets the guided tour, and fills **Curriculum** and **Faculty** with *Upload from Excel*
   (download the template on each page). Then: Sections → Faculty Loading → Scheduler → Print & Export.

Every new account sees the guided tour once. The **Tutorial** button in the top bar replays it or explains the
current page; the administrator can also press *Replay tour* for any account.

## Reusing last year's schedule

When a chair opens a new term (e.g. 1st Sem 2026-2027) and the program has nothing in it yet, a welcome pop-up
offers to carry over the same semester of the previous school year: sections, faculty loading (instructor and
category), teaching loads, unavailable times, combined classes and the timetable with rooms. The chair can untick
sections that won't open. After copying, the dashboard lists only what changed: inactive instructors, closed
rooms, curriculum hour changes, new curriculum courses and clashes with other programs. If the list is empty,
the schedule is ready to finalize as it was. The source term is never modified.

## Auto-scheduler (open source: Google OR-Tools CP-SAT)

These rules are never broken: no instructor, section or room double-booking across *all* programs, lab groups
are handled, noon break 12–1 and 5:00–5:30 break are kept free, school hours are 7:00 AM–8:30 PM, labs go only
in laboratories, room capacity is respected, unavailable times and locked blocks are honoured, regular load stays
before 5 PM, and extra load or service credit goes after 5 PM (deloading rule).

Preferences: labs first, rooms in the college's own building first (EB for College of Engineering, others
allowed when free), the same room all week, fewer Saturdays and 7 AM starts.

Every placement is saved with a plain-language reason. Anything that cannot be placed is reported with its cause.

## PDF export

PDF is converted from the generated Excel file so the layout is identical:
Microsoft Excel (Windows, via `pywin32`), otherwise LibreOffice (`soffice`, e.g. on a Linux server).
Set `PDF_CONVERTER=excel|libreoffice|auto` and optionally `SOFFICE_PATH`.

## Project layout

```
accounts/     User (role: chair / dean / admin, program, college, signatory name)
academics/    College, Program, Building, Room, Faculty, Course, Term, Section, Institution (form settings)
              management/commands/import_legacy.py, import_pilot.py
scheduling/   ClassOffering, Meeting, FacultyTermLoad, FacultyBlock, ProgramSchedule, SolverRun
              services.py (rules, conflicts, loads), solver.py (CP-SAT), grid.py,
              exporting/xlsx.py (the three forms), exporting/pdf.py
templates/    base layout (matte green, light/dark) and pages
```

Run the tests with `python manage.py test scheduling`.

The ESP32/fingerprint files at the project root belong to the retired attendance feature and are not used.
The old system is preserved in `db_legacy.sqlite3` and the backup archive made before the rebuild.
