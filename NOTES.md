# TEKS Lookup — maintainer notes

Single-file tool: everything lives in `index.html`, with released-item images in `items/`. The older `Accelerated_Grade_6_TEKS_Lookup.html` and `Grades_6-8_TEKS_Lookup.html` are earlier versions kept for reference.

## Courses now in the tool
Middle school: 6th Advanced (`g6`), 7th Advanced (`a7`), Grade 8 (`g8`), Algebra I MS (`a1ms`).
High school: Algebra I HS (`a1hs`), Algebra I HS Advanced (`a1hsadv`), Geometry (`geo`), Geometry Advanced (`geoadv`), Algebra II (`a2`), Algebra II Advanced (`a2adv`). All have Q1–Q4 IPCs.
Vocabulary, scaffold, IPCs and Example items are loaded for every course. `TIG`: course → lesson id → Google Drive file id of the teacher version, read from the weekly IPCs through the Google Drive connector: every paced lesson, Q1–Q4. Sources: the 2026-27 weeklies where posted (Grade 6 Advanced has all of Q4); Geometry and Algebra II from the HS Carnegie TIG folders (each file matches the IPC Teacher link); Grade 7 Advanced Q4 and Algebra I Module 5 (End of Course performance tasks) from the 2025-26 Q4 weeklies; lessons Grade 7 Advanced and Grade 8 share (same Grade 8 lesson) reuse each other's file. Only lessons no IPC paces have no link: Gr 6 Adv M1.T1.L3, M1.T2.L1, M1.T4.L2, M3.T1.L5, M3.T2.L1, M4.T1.L5; Gr 7 Adv M2.T5.L1; Gr 8 M2.T3.L1, M3.T1.L4; Algebra I M1.T2.L4, M2.T3.L6.

## Where the data lives in index.html
| Constant | What it holds | Source |
|---|---|---|
| `COURSES` | per course: modules, lessons, TEKS marks (TEKS chart), IPC pacing and calendar | Carnegie TEKS chart + 2026-27 IPCs |
| `TEKS` | student expectation text | 19 TAC §111 |
| `PERF` | released STAAR items by TEKS: % correct, answer choices, `img` path | lead4ward IQ Tool (2025, 2026) |
| `DIST`, `DIST_META` | Dallas ISD results on released STAAR items (2026: Grade 6, Grade 8, Algebra I EOC; 2025: Algebra I EOC), keyed `<grade>_<year>_<item #>`: `p` % correct (full credit), `w` most-chosen wrong answer, `part` % partial credit | SchoolCity Item Analysis – All Items, Assessment Level State, 2025-26 roster |
| `SCAF` (+ `SCAF_HS`) | vertical alignment clusters | lead4ward TEKS Scaffold (Grades 6–8, Algebra I, Geometry, Algebra II) |
| `VOCAB` | academic vocabulary by TEKS (HS blocks appended right after it) | lead4ward Academic Vocabulary (Grades 6–8, Algebra I, Geometry, Algebra II) |
| `MOVES` | Teaching moves (look-fors, misconceptions, CRA, tiered questions, stems) for 279 TEKS, Grade 6–Algebra II | written for the tool; general best practice |
| `GEO_DATA`, `A2_DATA` + `Object.assign(COURSES, …)` | high school courses (on-level and Advanced share one TEKS Overview) | Carnegie TEKS Overviews + 2026-27 IPCs |
| `ACP`, `ACP_SETS` | Dallas ISD ACP Example items 2025-26 (Semesters 1 and 2) by TEKS: key, type, `img` | Assessment Department Example Sets |
| `HELP` | How to use guides | — |
| `COURSE_ORDER`, `SAMPLE`, `FOOT`, `SUB`, `TESTS` | per-course labels and settings | — |

## Item images
`items/<grade>_<year>_Q<n>.jpg` — e.g. `g6_2025_Q19.jpg`, `gA_2026_Q12.jpg`. Every `img` in `PERF` must have a file here.
ACP Example items: `items/acp_<set>_Q<nn>.jpg` — sets `geo_s1`, `geo_s2`, `a2_s1`, `a2_s2`, `a2adv_s1`, `a2adv_s2` (2025-26); Geometry and Geometry Advanced share the geo sets. Published with the Grade 6 coordinator's approval; they are example items, not ACP items.

## To add a course, provide
1. Carnegie TEKS chart (TEKS Overview) for the course
2. 2026-27 IPCs (all quarters; every version if the course has more than one)
3. lead4ward TEKS Scaffold for the course
4. lead4ward Academic Vocabulary (optional)
5. Item screenshots + data, if any (Geometry and Algebra II have no STAAR EOC)

## Vertical performance
`vertPerf(code)` groups the released items of every standard in `familyOf(code)` (lead4ward scaffold clusters) into grade bands 6, 7, 8 and Algebra I, with Texas and Dallas ISD averages. It appears above the STAAR performance table when a standard is selected and as the "Performance across grade bands" section in By standard.

## District data
To add a year: in SchoolCity run Item Analysis – All Items with Assessment Level **State** for each test (Grade 6, Grade 8, Algebra I EOC) and save as Excel. Item numbers must match the released test in the IQ Tool. The "DISTRICT STAAR 24-25" reports are a different district test (different item order and count) and cannot be matched to the released items.

## Year at a Glance topic TEKS
`yag/yag_2627.json` holds the topic TEKS from the 2026-27 YAGs (6th Advanced, 7th Advanced). `python3 yag/add_yag.py index.html` adds a YAG TEKS to every lesson of a topic, as ◇ (kind `Y`), when no lesson in that topic carries it from the TEKS chart or IPC. This fills 7.6C, 7.6D, 7.6F, 7.6G, 7.8B, 7.12A, 7.12B, 7.12C in 7th Advanced and 6.2C, 6.2D in 6th Advanced M1 T4. Coordinator version only.

## Ground rules
- Every view stays on the course chosen in the dropdown: run `python3 course_lock.py index.html` after any rebuild (safe to run twice). Teaching moves lists only the course's standards with a plain Builds on / Leads to line; Vertical alignment and Performance across grade bands show other codes as labels, not links.
- STAAR performance with a TEKS selected shows only that TEKS, then Vertical performance with a Taught in line (lessons by course) under each related standard: run `python3 perf_focus.py index.html` after `course_lock.py`.
- Teaching moves are look-fors and suggestions: not a complete list, not for evaluating teacher instruction or performance.
- Test every change in a real browser (desktop and phone width) before pushing.
- Fractions in student-facing text are stacked, never with a slash; no vocabulary in parentheses in student-facing text.

Bridge: run `python3 bridge.py index.html carnegie coord` last. Codes from the other tool's grades in Vertical alignment and Teaching moves get an "Eureka lookup tool ↗" link that opens the standard in the other tool (new tab, same audience). Carnegie Vertical alignment for Grades 6–8 starts at Grade 3.

Item cards: `python3 item_taught.py index.html` (after `perf_focus.py`, before `bridge.py`) adds a "Where … is taught" line under each item in Items across grade bands.

**Across grades (By standard):** `python3 ladder.py index.html carnegie` (after course_lock.py, before bridge.py) replaces Vertical alignment and the Across grades/courses table with one ladder: each grade's related standards and the lessons that teach them, with Teacher/TIG links that open in a new tab. No Open buttons, no Follow lens.

**CRA diagrams:** `python3 cra_vis.py index.html g6` (last step) adds, under Concrete / Representational / Abstract in Teaching moves, a diagram drawn in code (SVG, no publisher content), a worked example and a printable student template. Diagram types: `cra/cra_lib.js`; content: `cra/cra_<grade>.js` (Grade 6 TEKS so far, used in 6th Grade Advanced). Fractions are always stacked.

## IPC revisions

- Dec 4, 2026: 7th Advanced Q3 re-paced from the revised "26-27 Q3 7th Adv Math" IPC (Jackie Malone, edited Dec 3). `python3 ipc_updates/update_a7_q3.py index.html` replaces the Q3 weeks in `COURSES.a7` (calendar and pacing); other quarters are untouched. M3.T3.L3 Roller Rink Rockin' is no longer paced in Q3.

## District SMC results (coordinator only)

`smc/smc_data.json` holds district-level SMC item results (SchoolCity item analysis, as annotated in the department's SMC folder): per course, per administration, each item's TEKS, % correct and the most-chosen wrong answers with their likely reasons. No item content is stored; each administration links to its annotated PDF on Drive (district sign-in). By standard shows them in **District SMC results**, after STAAR performance.

To add SMC2: export each annotated PDF to text (`pdftotext -layout`), add its file and Drive id to `FORMS` in `smc/make_smc_data.py` with admin `SMC2`, run it, then `python3 smc/smc_vis.py index.html smc/smc_data.json` (re-runnable; it replaces its own block). Run it again after any rebuild from a base file.

## Internal label

`python3 internal_label.py index.html` adds the "Internal · Mathematics Department" strip above the header and "Internal ·" to the browser tab title. Run it after any rebuild from a base file (safe to run twice). Never run it on the teacher tools.
- Dec 15, 2026: 6th Grade Advanced Q4 re-paced from the Q4 weekly IPCs (26-27_Q4_W1–W11_Gr6Adv_Math). Adds the Tier 1 review lessons in Weeks 2–5 (M3.T2.L4, M4.T1.L1, M4.T3.L1, M4.T4.L1, M1.T3.L3, M3.T1.L4, M6.T2.L2, M4.T5.L1) with the Data-Driven Reteach and STAAR Spiral Review days, and Learning Check 7 on Mar 12. `python3 ipc_updates/update_quarter.py index.html g6 4 ipc_updates/g6_q4_2026-12-15.json` (generic: any course key and quarter).
