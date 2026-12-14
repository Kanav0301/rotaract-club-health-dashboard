"""
Zone Prithvi club performance analysis (sample data).

Reads data/Zone_Prithvi_Data_PUBLIC_anonymised.xlsx and prints the zone KPIs,
the club scorecard and the watch list used in the dashboard and README.

Usage:  pip install pandas openpyxl
        python analysis/analysis.py
"""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data" / "Zone_Prithvi_Data_PUBLIC_anonymised.xlsx"

# Watch-list rules: a club is flagged if it meets either condition over the period
ATTENDANCE_FLOOR = 0.40      # average attendance below 40% of members
LATE_REPORT_LIMIT = 3        # 3 or more late monthly reports


def load():
    clubs = pd.read_excel(FILE, "Clubs")
    monthly = pd.read_excel(FILE, "Monthly", parse_dates=["Month"])
    return clubs, monthly.merge(clubs, on="ClubID")


def zone_by_month(d):
    z = d.groupby("Month").agg(
        members=("MembersEnd", "sum"), attendance=("AvgAttendance", "sum"),
        projects=("TotalProjects", "sum"), volunteer_hours=("VolunteerHours", "sum"),
        funds_inr=("FundsRaisedINR", "sum"),
        on_time=("ReportOnTime", lambda s: (s == "Yes").mean()),
        community=("CommunityServiceProjects", "sum"), professional=("ProfessionalDevProjects", "sum"),
        club_service=("ClubServiceProjects", "sum"), international=("InternationalServiceProjects", "sum"))
    z["attendance_rate"] = z.attendance / z.members
    return z


def scorecard(d):
    g = d.sort_values("Month").groupby(["ClubID", "ClubName", "ClubType"]).agg(
        members_start=("MembersStart", "first"), members_end=("MembersEnd", "last"),
        joined=("NewMembers", "sum"), left=("MembersLeft", "sum"),
        attendance=("AvgAttendance", "sum"), member_months=("MembersEnd", "sum"),
        projects=("TotalProjects", "sum"), volunteer_hours=("VolunteerHours", "sum"),
        funds_inr=("FundsRaisedINR", "sum"),
        late_reports=("ReportOnTime", lambda s: int((s == "No").sum())),
        dues_on_time=("DuesPaidOnTime", lambda s: (s == "Yes").mean())).reset_index()
    g["growth"] = (g.members_end - g.members_start) / g.members_start
    g["attendance_rate"] = g.attendance / g.member_months
    g["watch_list"] = (g.attendance_rate < ATTENDANCE_FLOOR) | (g.late_reports >= LATE_REPORT_LIMIT)
    return g.drop(columns=["attendance", "member_months"]).sort_values("growth")


def main():
    clubs, d = load()
    z = zone_by_month(d)
    s = scorecard(d)
    start = int(d[d.Month == d.Month.min()].MembersStart.sum())
    end = int(z.members.iloc[-1])
    shrinking = s[s.growth < 0]
    print(f"Zone members: {start} -> {end} ({(end - start) / start:+.1%})")
    print(f"Shrinking clubs: {len(shrinking)}; members {shrinking.members_start.sum()} -> {shrinking.members_end.sum()}")
    print(f"Late reports from shrinking clubs: {shrinking.late_reports.sum()} of {s.late_reports.sum()}")
    print(f"Attendance rate, shrinking clubs: {shrinking.attendance_rate.mean():.0%}; others: {s[s.growth >= 0].attendance_rate.mean():.0%}")
    print(f"Attendance Nov -> Dec: {z.attendance_rate.iloc[-2]:.0%} -> {z.attendance_rate.iloc[-1]:.0%}")
    print(f"Volunteer hours Nov -> Dec: {z.volunteer_hours.iloc[-2]:,} -> {z.volunteer_hours.iloc[-1]:,}")
    tot = z[["community", "professional", "club_service", "international"]].sum()
    print("Project mix:", (tot / tot.sum()).round(3).to_dict(), "total", int(tot.sum()))
    print("\nWatch list:\n", s[s.watch_list][["ClubID", "growth", "attendance_rate", "late_reports"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
