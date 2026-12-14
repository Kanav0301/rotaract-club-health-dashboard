# Rotaract Zonal Club Health Dashboard

**A business analysis project for Rotaract Zone Prithvi (RID 3011):** requirements, process redesign and a KPI dashboard tracking 18 clubs and about 1,000 members.

**[Live Tableau dashboard →](https://public.tableau.com/app/profile/kanav.sachdeva1784/viz/ZonePrithviClubHealthDashboardsimulateddata/Dashboard1)**

![Dashboard](screenshots/dashboard_full.png)

> **About the data:** the dataset is a sample modelled on the zone's structure, with club names anonymised (Club 01–18). The data model, KPIs and process are built so the clubs' real monthly reports can replace the sample file without changing the dashboard.

## The problem

As Zonal Rotaract Representative for Zone Prithvi, I receive a monthly report from each of 18 clubs. Reports arrive in different formats over WhatsApp and email, get re-typed into a spreadsheet, and late clubs are chased one by one. There is no running view of club health, so a club that is losing members is noticed late.

## What I built

| Piece | File |
| --- | --- |
| Business requirements document with 8 user stories, KPIs and success measures | [`docs/BRD.md`](docs/BRD.md) |
| Current (as-is) and proposed (to-be) reporting process maps | [`docs/process_current.png`](docs/process_current.png), [`docs/process_proposed.png`](docs/process_proposed.png) |
| Data model: club table + monthly fact table (18 clubs × 6 months), as Excel and CSV | [`data/`](data) |
| HTML dashboard with filter, KPI cards, trends, sortable club scorecard and watch list | [`dashboard/index.html`](dashboard/index.html) |
| Tableau Public dashboard: calculated fields, growth scorecard and watch list | [`tableau/`](tableau/BUILD_NOTES.md) |
| Analysis script that reproduces every number below | [`analysis/analysis.py`](analysis/analysis.py) |

## Findings

1. **The zone grew 22%** (808 members at the start of July to 988 in December), **but 4 clubs shrank 23%** (211 to 163 members) while the other 14 grew.
2. **Low attendance and late reports flag trouble early.** The 4 shrinking clubs averaged 36% attendance against 53% for the rest and sent 15 of the zone's 25 late reports.
3. **December is the weak month.** Attendance fell from 51% to 43% and volunteer hours halved (2,177 to 1,101) during exam season.
4. **International service is almost absent:** 13 of 539 projects (2%).

## Recommendations

- **Watch list:** flag any club below 40% attendance or with 3+ late reports, and pair it with a strong club for mentoring. Five clubs meet the rule today.
- **Plan December lighter:** schedule online meetings and short projects during exam season instead of expecting normal activity.
- **One standard Google Form** for monthly reporting, feeding the dashboard directly, to remove re-typing and make late reports visible automatically.
- **A zone-level international service project** in the second half of the year, since clubs are not starting their own.

## Process: before and after

| | Before | After |
| --- | --- | --- |
| Report format | Each club's own (message, Word, PDF) | One 13-field form |
| Data entry | ZRR re-types every report | Automatic into one sheet |
| Late reports | Chased club by club | Listed on the dashboard; one reminder |
| Club health | No running view | Scorecard + watch list |

## How to run

```bash
pip install pandas openpyxl
python analysis/analysis.py          # prints the findings above
open dashboard/index.html            # or double-click; works offline
```

How the Tableau version is built: [`tableau/BUILD_NOTES.md`](tableau/BUILD_NOTES.md).

## Tools

Tableau · Excel · Python (pandas) · Chart.js · Graphviz · business requirements and process mapping

---
**Kanav Sachdeva** · [Portfolio](https://kanav-sachdeva.vercel.app) · [LinkedIn](https://www.linkedin.com/in/kanav-sachdeva)
