"""Private operator CSV export. Run on the Railway service, never expose as a public route."""
import csv
import datetime
import sys
import reviews


def safe_cell(value):
    # Prevent spreadsheet formula execution in user-submitted comments.
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(["submitted_utc", "duration_minutes", "rating", "comment"])
    with reviews.db() as con:
        for stamp, duration, rating, comment in con.execute(
                "SELECT submitted,duration,rating,comment FROM interview_feedback WHERE submitted IS NOT NULL ORDER BY submitted DESC"):
            writer.writerow([datetime.datetime.fromtimestamp(stamp, datetime.timezone.utc).isoformat(),
                             duration, rating, safe_cell(comment or "")])


if __name__ == "__main__":
    main()
