# Business Requirements Document: Zone Prithvi Club Performance Dashboard

**Owner:** Kanav Sachdeva, Zonal Rotaract Representative (ZRR), Zone Prithvi, RID 3011
**Version:** 1.0 · December 2026
**Status:** Portfolio project. The dashboard is built and tested on a sample dataset with anonymised club names; see the README.

## 1. Background

Zone Prithvi has 18 Rotaract clubs and roughly 800–1,000 members. Each month, every club sends the ZRR an activity report. Today there is no common format: reports arrive as WhatsApp messages, Word files and PDFs. The ZRR re-types the numbers into a spreadsheet, chases late clubs one by one, and has no running view of how each club is doing over time. Problems such as a club steadily losing members are noticed late, usually only when the club misses an event or a deadline.

## 2. Objective

Give the ZRR and the 18 club presidents one shared, always-current view of club health, and make monthly reporting a single standard step.

## 3. Stakeholders

| Stakeholder | Interest |
| --- | --- |
| Zonal Rotaract Representative | Spot struggling clubs early; report zone figures to the district without re-typing |
| Club presidents | See how their club compares with the zone; plan membership drives and projects |
| Club secretaries | Spend less time on monthly reporting |
| District office-bearers | Receive accurate zone totals on time |

## 4. Scope

**In scope:** monthly club-level metrics (members, attendance, projects by avenue, volunteer hours, funds raised, dues and reporting status); a standard monthly reporting form; a three-page dashboard; a watch list of clubs needing support.

**Out of scope:** individual member records and personal data; detailed club finances beyond funds raised; district-wide rollout beyond Zone Prithvi.

## 5. User stories

| ID | User story | Priority |
| --- | --- | --- |
| US-01 | As the ZRR, I want to see every club's health on one page so that I can spot struggling clubs early. | Must |
| US-02 | As the ZRR, I want clubs flagged automatically when attendance falls below 40% or they send 3+ late reports so that I know whom to support first. | Must |
| US-03 | As a club secretary, I want one standard monthly form so that reporting takes minutes, not hours. | Must |
| US-04 | As a club president, I want to compare my club's attendance and growth with the zone so that I know where we stand. | Must |
| US-05 | As the ZRR, I want to see which clubs have not reported this month so that I can send one reminder instead of chasing each club. | Should |
| US-06 | As a club president, I want to see membership trends over six months so that I can time membership drives. | Should |
| US-07 | As the ZRR, I want to filter by institute-based and community-based clubs so that I can compare like with like. | Should |
| US-08 | As a district office-bearer, I want zone totals for volunteer hours and funds raised so that I can report them upward. | Could |

## 6. Data requirements

One row per club per month, collected through the standard form:

| Field | Type | Notes |
| --- | --- | --- |
| Month | Date | First day of the reporting month |
| ClubID / ClubName | Text | From the club master list |
| MembersStart, NewMembers, MembersLeft, MembersEnd | Whole number | MembersEnd = MembersStart + NewMembers − MembersLeft |
| MeetingsHeld | Whole number | |
| AvgAttendance | Whole number | Average members present per meeting |
| Projects by avenue (4 fields) and TotalProjects | Whole number | Community, Professional Development, Club, International Service |
| VolunteerHours | Whole number | |
| FundsRaisedINR | Whole number | |
| DuesPaidOnTime | Yes / No | |
| ReportDueDate, ReportSubmittedDate, ReportOnTime | Date, Date, Yes / No | Due on the 10th of the following month |

## 7. KPIs

| KPI | Definition |
| --- | --- |
| Total members | Sum of MembersEnd in the latest month |
| Net member growth | New members − members left |
| Attendance rate | Average attendance ÷ members |
| Monthly churn | Members left ÷ members at start of month |
| Projects and volunteer hours | Sums for the period |
| Funds raised | Sum for the period, in ₹ |
| On-time reporting | Share of club-months reported by the 10th |

## 8. Functional requirements

1. **Zone overview page:** KPI cards, membership trend, attendance trend, projects by avenue, club-type filter.
2. **Club scorecard page:** one row per club with every KPI, colour-coded, sortable, with the watch-list flag (US-01, US-02, US-04).
3. **Reporting compliance page:** on-time reporting by month and late reports by club (US-05).
4. **Reporting form:** a Google Form with the fields in section 6, feeding one shared sheet (US-03).

## 9. Assumptions and risks

| Item | Mitigation |
| --- | --- |
| Clubs report late or skip months | Dashboard lists missing clubs; one standard reminder |
| Numbers entered inconsistently | Form validation (whole numbers, required fields) and a one-page guide for secretaries |
| Clubs uneasy about being compared | Share the full scorecard with the ZRR only; presidents see their own club against the zone average |
| Attendance self-reported | Treat as indicative; compare trends rather than single months |

## 10. Success measures

- All 18 clubs report through the standard form.
- On-time reporting reaches 90%.
- ZRR time spent compiling the monthly zone report falls measurably (baseline to be recorded before rollout).
- Watch-list clubs receive support within one month of being flagged.
