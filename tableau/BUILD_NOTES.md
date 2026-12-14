# Tableau build

**Live dashboard:** [Tableau Public](https://public.tableau.com/app/profile/kanav.sachdeva1784/viz/ZonePrithviClubHealthDashboardsimulateddata/Dashboard1)

Built in Tableau Public from [`data/Zone_Club_Data.csv`](../data/Zone_Club_Data.csv): 108 rows, one per club per month (18 clubs × July–December).

## Calculated fields

| Field | Formula | Why |
| --- | --- | --- |
| Attendance Rate | `SUM([Avg Attendance]) / SUM([Members End])` | Share of members who turn up; the earliest warning sign |
| Member Growth % | `(SUM(IF [Month] = #2026-12-01# THEN [Members End] END) - SUM(IF [Month] = #2026-07-01# THEN [Members Start] END)) / SUM(IF [Month] = #2026-07-01# THEN [Members Start] END)` | Six-month growth per club |
| Watch List | `IF [Attendance Rate] < 0.4 OR SUM([Late Report]) >= 3 THEN "Watch" ELSE "On track" END` | The rule from the BRD: below 40% attendance or 3+ late reports |

## Sheets

1. **Membership Trend:** zone members by month (line)
2. **Club Growth Scorecard:** Member Growth % by club, sorted, coloured by Watch List
3. **Attendance Rate by Month:** shows the December dip
4. **Projects by Avenue:** club service, community service, international service, professional development
5. **Late Reports by Club:** sorted, coloured by Watch List

All five sit on one dashboard, *Zone Prithvi Club Health*.

## Checks

The Tableau totals match `analysis/analysis.py`: 988 members in December, 539 projects, 25 late reports, 5 clubs on the watch list.
