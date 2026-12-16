# SNSU Faculty Loading & Class Scheduling

A web system for Surigao del Norte State University that plans each semester's **faculty loads** and **class
schedules** for every college. A single schedule fills all three official forms, so they always match:

| Form | Code | One sheet per |
|---|---|---|
| Faculty Load | FM-SNSU-ACAD-07-2 | instructor |
| Class Program | FM-SNSU-ACAD-07-1 | section |
| Room Utilization | FM-SNSU-ACAD-07-3 | room |

Each form downloads as **Excel** (in the same layout as the office templates) or as **PDF**.

**Contents**

1. [Who uses it](#1-who-uses-it)
2. [Install it](#2-install-it): on one computer, on the school network, or online
3. [First-time setup](#3-first-time-setup-system-administrator) (system administrator)
4. [The semester flow](#4-the-semester-flow-program-chair) (program chair, step by step)
5. [What deans see](#5-what-deans-see)
6. [Classes taught by another college](#6-classes-taught-by-another-college-requests) (requests)
7. [Old and new curricula](#7-old-and-new-curricula)
8. [Reusing last year's schedule](#8-reusing-last-years-schedule)
9. [Auto-scheduler rules](#9-auto-scheduler-rules)
10. [Updating curricula, faculty and rooms](#10-updating-curricula-faculty-and-rooms)
11. [Backups](#11-backups)
12. [Troubleshooting](#12-troubleshooting)
13. [For developers](#13-for-developers)

---

## 1. Who uses it

| Role | Can do | Sees |
|---|---|---|
| **System administrator** | Everything: colleges, programs, accounts, rooms, terms | All colleges |
| **Dean** | View only | Their own college: every program, load and schedule |
| **Program chair** | Edits their own program: curriculum, sections, faculty loading, class program | Their own program, plus requests sent to their college |

Each program has one chair account. Each college has one dean account.

---

## 2. Install it

Pick **one** of the three options.

| Option | Use it when | Database |
|---|---|---|
| **A. One computer** | Trying it out, or one person does all the scheduling | File on that computer (`db.sqlite3`) |
| **B. School network** | Chairs and deans open it from their own computers inside the school | File on the server computer |
| **C. Online (Render + Neon)** | People need it from anywhere, including at home | Neon Postgres (cloud) |

### What you need (options A and B)

- **Windows 10 or 11.**
- **Python 3.12 or newer**, from <https://www.python.org/downloads/>. During installation, tick
  **"Add python.exe to PATH"**.
- **Git**, from <https://git-scm.com/download/win>. You can also download the code as a ZIP from GitHub
  (**Code → Download ZIP**) and extract it.
- **For PDF downloads:** Microsoft Excel, or the free LibreOffice (<https://www.libreoffice.org/>). Excel
  downloads work without either.

### Option A: one computer

Open **PowerShell** in the folder where you want the system, then run these commands in order:

```powershell
git clone https://github.com/jorizrule0915-arch/faculty-load.git
cd faculty-load

python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

.venv\Scripts\python manage.py migrate
```

Now load the school's data and create your administrator account. See [First-time setup](#3-first-time-setup-system-administrator).

To start the system:

```powershell
.venv\Scripts\python manage.py runserver
```

Then open <http://127.0.0.1:8000/> in a browser. Keep the PowerShell window open while you use the system;
closing it stops the system.

**Starting it again later:** open PowerShell in the `faculty-load` folder and run
`.venv\Scripts\python manage.py runserver`.

### Option B: school network (one server computer, everyone else uses a browser)

Choose one computer to be the **server**. It must stay on while people use the system.

1. On the server, do everything in **Option A**, including [First-time setup](#3-first-time-setup-system-administrator).
2. Find the server's IP address: run `ipconfig` and look for **IPv4 Address**, for example `192.168.1.20`.
3. Turn off debug mode and build the style files once:

   ```powershell
   $env:DEBUG = "False"
   $env:SECRET_KEY = "type-a-long-random-sentence-here-and-keep-it-private"
   $env:ALLOWED_HOSTS = "192.168.1.20,localhost,127.0.0.1"
   .venv\Scripts\python manage.py collectstatic --noinput
   ```

4. Start the system so other computers can reach it:

   ```powershell
   .venv\Scripts\python manage.py runserver 0.0.0.0:8000 --noreload
   ```

5. If Windows Firewall asks, click **Allow access** (Private networks).
6. On any other computer in the school, open `http://192.168.1.20:8000/`.

The `$env:` settings only last until the PowerShell window closes. Run steps 3 and 4 again each time you
start the server, or save them in a `.ps1` file and run that file.

> Don't set `PRODUCTION=true` on the school network. That setting forces HTTPS, which a plain network
> install doesn't have, and nobody would be able to sign in.

### Option C: online (Render + Neon)

The live site runs this way at <https://faculty-load.onrender.com>.

1. **Database:** create a free project at <https://neon.tech>. Copy its connection string
   (`postgresql://...`).
2. **Website:** on <https://render.com>, choose **New → Blueprint** and pick this GitHub repository. Render
   reads `render.yaml`. When it asks for `DATABASE_URL`, paste the Neon connection string. Render creates
   `SECRET_KEY` itself.
3. Render builds the Docker image, which includes LibreOffice for PDF downloads. The database tables are
   created automatically on start.
4. Load the data and create the administrator account from your own computer, pointed at the Neon database
   (see [First-time setup](#3-first-time-setup-system-administrator)):

   ```powershell
   $env:DATABASE_URL = "postgresql://...your Neon connection string..."
   .venv\Scripts\python manage.py migrate
   .venv\Scripts\python manage.py load_curriculum
   # ...the other setup commands...
   Remove-Item Env:DATABASE_URL     # so later commands go back to your local database
   ```

**Updating the live site:** every push to the `main` branch on GitHub redeploys automatically after about
1–2 minutes. Data stays in Neon; deploys never erase it.

> Keep the Neon connection string private. Never put it in a file that gets committed. `.env.local` is
> already ignored by git, so you can keep it there.

---

## 3. First-time setup (system administrator)

Run these once, from the `faculty-load` folder. Each step is safe to run again: it adds what is missing and
never deletes anyone.

```powershell
# 1. Your administrator account (asks for a username and password)
.venv\Scripts\python manage.py createsuperuser

# 2. All colleges, programs and official curricula (old and new prospectus)
.venv\Scripts\python manage.py load_curriculum

# 3. The faculty lists of each college
.venv\Scripts\python manage.py load_faculty_roster

# 4. College of Engineering rooms (Engineering Building, EB) and each program's priority rooms
.venv\Scripts\python manage.py setup_coe_rooms

# 5. Optional: open a semester and give every year level a section A
.venv\Scripts\python manage.py load_curriculum --sections 2026-2027:1st
```

What step 2 creates:

| College | Programs |
|---|---|
| COE: College of Engineering | BSCE, BSCPE, BSEE, BSECE and the BET programs (EET, ECT, MET tracks) |
| CCIS: College of Computing and Information Sciences | BSIT, BSCS, BSIS |
| CTE: College of Teacher Education | BEED, BECED, BPED, BSED (English, Filipino, Math, Science), BTVTED, BTLED-AFA |
| CBT: College of Business and Technology | BSHM, BSTM and the BIndTech programs |
| CAS: College of Arts and Sciences | BSES, BSMATH, ABEL, BHumServ |
| CAAS: College of Agri-fisheries and Allied Sciences | BSA, BSFI, BSAF, BSMB |
| GS: Graduate School | PhD-TEM, MAEd programs, MAME, MIE majors, MIT |

General-education subjects (GE…) in every non-CAS program are automatically marked **"Instructor from: CAS"**.
The CAS GE teachers belong to *faculty groups* (GE-…). These groups hold teachers but are not degree programs,
so they don't appear in program lists.

Then sign in with the administrator account and:

1. Open **Programs & Accounts**.
2. For each program, create the **Program Chair** account. For each college, create the **Dean** account.
   Give each person their username and password privately.
3. Open **Rooms** to add the other buildings and rooms: lecture rooms and laboratories, with capacity.
   Labs are only ever scheduled in laboratories.
4. Open **Programs & Accounts → Edit** (a program) to set its **priority rooms**, the rooms the scheduler
   tries first for that program.
5. For full control of any record, use the Django admin at `/admin/`. Form settings are there too:
   university name, signatories and form codes.

---

## 4. The semester flow (program chair)

Every new account gets a **guided tour** the first time it signs in. The **Tutorial** button in the top bar
replays it (**Guided tour**) or explains only the current page (**Explain this page**).

The term (school year and semester) is chosen at the top of the page. A new term can be opened from there.

```
Curriculum → Sections → Faculty → Faculty Loading → Class Program → Issues → Finalize → Print & Export
```

### Step 1: Curriculum
The program's courses are listed **by year and semester** (1st Year, 1st Sem; 1st Year, 2nd Sem; …) in the
prospectus order, with units, lecture/lab hours and the instructor.
- They come pre-loaded from the official prospectus. Check them; **Edit** fixes a course.
- 1 lecture unit = 1 hour a week; 1 lab unit = 3 hours a week.
- **Lab groups = 2** splits each section's lab in two (for example CPE1A1 and CPE1A2).
- Untick **Needs a room** for NSTP, PE, OJT and thesis (scheduled as TBA).
- The selector at the top switches between the **new** and **old** curriculum (see
  [section 7](#7-old-and-new-curricula)).
- To add many courses at once, use **Upload from Excel**. Download the template on the same page first.

### Step 2: Sections
Add the sections that will open (for example CPE1A, CPE1B). Each new section automatically gets its classes from
the curriculum that its batch follows.

### Step 3: Faculty
Check the program's instructors: rank, employment type (regular, part-time, guest), designation and deload.
Add missing people here or with **Upload from Excel**.
- On an instructor's page, set the **teaching load**, consultation, research and extension hours, and the
  times they are **unavailable**.

### Step 4: Faculty Loading
Assign an instructor to each class. Totals update as you go: regular load against teaching load.
- **Combine** classes that are taught together (for example CpE 344 for CPE3A and CPE3B). They count as one
  load and share one schedule.
- **Suggest** fills the Regular Load up to each instructor's teaching load. Anything beyond becomes
  **Extra Load**. Classes from other programs become **Service Credit**.
- GE classes marked *Instructor from: CAS* are sent to CAS automatically (see [section 6](#6-classes-taught-by-another-college-requests)).

### Step 5: Class Program
Build the timetable for each section, instructor or room.
- **Suggest a schedule:** the scheduler proposes times and rooms. You **review** the proposal first, and
  nothing changes until you accept it.
- **Auto-schedule:** places everything not yet scheduled.
- **By hand:** drag a class from *Needs scheduling* onto the grid, drag a block to move it, and **lock** a
  block to keep it fixed. Striped blocks belong to other programs.
- Every change is checked live against **all programs**. You can't double-book an instructor, a section or a
  room.

### Step 6: Issues
Lists anything still wrong: unscheduled classes, missing instructors, overloads and clashes. Each item comes
with the reason and a link to fix it.

### Step 7: Finalize
When **Issues** is empty, **Finalize** the schedule. It becomes read-only (marked **Final**) until it is
reopened for editing.

### Step 8: Print & Export
Download the **Faculty Load**, **Class Program** and **Room Utilization** forms, one at a time or all at once,
as Excel or PDF.

---

## 5. What deans see

The dean signs in to the **Dashboard** of their college: every program's progress, faculty loads, sections,
schedules and rooms. They can open everything and download the forms. Deans can't edit anything; edits are
made by the program chairs.

The administrator sees the same for **every** college, plus **Programs & Accounts**.

---

## 6. Classes taught by another college (requests)

Some classes are taught by teachers from another college. The most common case is GE subjects, which CAS
teaches for every college.

1. When a section is created, its GE classes become **requests to CAS** automatically. You can also mark any
   course as *Instructor from: (college)* on the Curriculum page.
2. Every CAS chair sees the request under **Requests**. The first one to accept assigns one of their own
   teachers.
3. The class then appears in that teacher's faculty load (as service credit) and in the requesting program's
   schedule.

---

## 7. Old and new curricula

New prospectuses (the **2025 Curricula**) start with the **freshmen of A.Y. 2026-2027**. Older batches keep
the curriculum they started with until they graduate.

The system handles this by batch:
- 1st year sections in 2026-2027 follow the **new** curriculum; 2nd to 4th year follow the **old** one.
- Every year, one more year level moves to the new curriculum, automatically.
- The Curriculum page shows which year levels follow which curriculum this term, and has a selector to view
  either curriculum.

---

## 8. Reusing last year's schedule

When a chair opens a new term (for example 1st Sem 2026-2027) and the program has nothing in it yet, a
welcome pop-up offers to copy **the same semester of the previous school year**. It copies sections,
faculty loading, teaching loads, unavailable times, combined classes and the timetable with rooms.

- Untick the sections that won't open this time.
- After copying, the dashboard lists **only what changed**: inactive instructors, closed rooms, curriculum
  hour changes, new curriculum courses and clashes with other programs. If the list is empty, the schedule
  is ready to finalize as it was.
- The source term is never changed.

---

## 9. Auto-scheduler rules

The scheduler uses Google OR-Tools (CP-SAT, open source).

**Never broken:**
- No instructor, section or room is double-booked, across **all** programs.
- The noon break (12:00–1:00) and the 5:00–5:30 break stay free.
- School hours are 7:00 AM to 8:30 PM.
- Labs go only in laboratories, and room capacity is respected.
- Lab groups are handled.
- Unavailable times and locked blocks are honoured.
- **Deloading rule:** regular load stays before 5 PM; extra load and service credit go after 5 PM.

**Preferred** (followed when possible):
- Labs are placed first.
- Rooms in the college's own building come first (for example EB for Engineering). Others are used when free.
- The same room all week.
- Fewer Saturdays and fewer 7 AM starts.

Every placement is saved with a plain-language reason. Anything that can't be placed is reported with its
cause.

---

## 10. Updating curricula, faculty and rooms

| To change… | Do this |
|---|---|
| One course | **Curriculum → Edit** in the app |
| Many courses | **Curriculum → Upload from Excel** |
| An official prospectus | Edit `academics/curricula.py`, `curricula_more.py` or `curricula_gs_caas.py`, then run `python manage.py load_curriculum PROGRAMCODE` |
| Faculty lists | **Faculty** in the app, or edit `academics/rosters.py` and run `python manage.py load_faculty_roster --dry-run` (preview), then without `--dry-run` |
| Rooms | **Rooms** in the app |
| Program search suggestions | `academics/catalog.py` |

Curriculum text format (in the `curricula*.py` files):

```
## 1 1st                                          <- year 1, 1st semester (1st / 2nd / summer)
CPE 100 | Computer Fundamentals and Programming | 0 | 2
NSTP 1 | National Service Training Program 1 | 3 | 0 | noroom
```

Each course line is `code | title | lecture units | lab units`, plus `| noroom` for courses scheduled without
a room.

`load_curriculum` updates courses in place, so existing classes keep working. It only deletes a course when no
class uses it.

To apply the change to the **online** database, run the same command with `DATABASE_URL` set to the Neon
connection string (as in [Option C](#option-c-online-render--neon)).

---

## 11. Backups

**Option A or B (database file):** close the system and copy `db.sqlite3` somewhere safe. To restore, copy
it back.

**Any option (including Neon):**

```powershell
# Save everything to one file
.venv\Scripts\python manage.py dumpdata --natural-foreign --exclude contenttypes --exclude auth.permission --exclude sessions -o backup.json

# Restore into an empty database
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py loaddata backup.json
```

Make a backup before every big change, such as loading new curricula or rosters, and at the end of every
semester.

---

## 12. Troubleshooting

| Problem | Fix |
|---|---|
| `python` is not recognized | Reinstall Python and tick **Add python.exe to PATH**, or use `py` instead of `python` |
| `running scripts is disabled` in PowerShell | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once |
| Page has no colours or styles (option B) | Run `collectstatic` again (step 3 of option B) |
| Other computers can't open the site | Use `0.0.0.0:8000` when starting, add the IP to `ALLOWED_HOSTS`, allow it in Windows Firewall, and check that both computers are on the same network |
| `Bad Request (400)` | The address isn't in `ALLOWED_HOSTS` |
| Sign-in fails right away (school network) | `PRODUCTION` must not be `true` without HTTPS |
| PDF download fails | Install Microsoft Excel or LibreOffice. For LibreOffice in an unusual folder, set `SOFFICE_PATH` to the full path of `soffice.exe` |
| Forgot a password | The administrator changes it in **Programs & Accounts**, or run `python manage.py changepassword USERNAME` |
| Live site is slow to open the first time | The free Render plan sleeps when unused; the first visit wakes it up in about 30–60 seconds |

---

## 13. For developers

**Settings (environment variables)**

| Variable | Meaning | Default |
|---|---|---|
| `DATABASE_URL` | Postgres connection string. If unset, `db.sqlite3` is used | — |
| `SECRET_KEY` | Django secret key; required outside development | development key |
| `DEBUG` | `True` or `False` | `True` (`False` when `PRODUCTION=true`) |
| `PRODUCTION` | `true` turns on HTTPS-only cookies and redirects (Render) | `false` |
| `ALLOWED_HOSTS` | Comma-separated host names or IPs | `*` |
| `CSRF_TRUSTED_ORIGINS` | Extra trusted origins, for example `https://example.com` | — |
| `PDF_CONVERTER` | `excel`, `libreoffice` or `auto` | `auto` |
| `SOFFICE_PATH` | Full path to LibreOffice `soffice` | — |

**Management commands**

| Command | What it does |
|---|---|
| `load_curriculum [CODES…] [--sections SY:SEM]` | Loads official curricula; creates missing colleges and programs; optionally opens a term with sections |
| `load_faculty_roster [--college CODE] [--dry-run]` | Loads the faculty lists in `academics/rosters.py` |
| `setup_coe_rooms [--dry-run]` | Creates the Engineering Building rooms and COE priority rooms |
| `import_legacy` / `import_pilot` | One-time imports from the previous system (needs `db_legacy.sqlite3` and the `Excel` folder) |

**Project layout**

```
accounts/     User (role: chair / dean / admin, program, college, signatory name)
academics/    College, Program, Building, Room, Faculty, Course, Term, Section, Institution (form settings)
              curricula*.py (official prospectuses), rosters.py (faculty lists), catalog.py (program list)
              management/commands/ (load_curriculum, load_faculty_roster, setup_coe_rooms, imports)
scheduling/   ClassOffering, Meeting, FacultyTermLoad, FacultyBlock, ProgramSchedule, SolverRun
              services.py (rules, conflicts, loads), solver.py (CP-SAT), suggest.py, reuse.py, grid.py,
              exporting/xlsx.py (the three forms), exporting/pdf.py
templates/    base layout (matte green, light/dark) and pages
Excel/        the official form templates
```

**Tests:** `python manage.py test`

**Deploy:** push to `main` → Render rebuilds the Docker image (`Dockerfile`) and runs migrations on start.
