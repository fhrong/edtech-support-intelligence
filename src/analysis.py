"""Support intelligence analysis for an EdTech help desk dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["created_at", "closed_at"])
    return df


def validate(df: pd.DataFrame) -> pd.DataFrame:
    checks = []
    checks.append({
        "check": "Null ticket IDs",
        "result": int(df["ticket_id"].isna().sum()),
        "status": "PASS" if df["ticket_id"].isna().sum() == 0 else "FAIL",
    })
    checks.append({
        "check": "Negative response times",
        "result": int((df["first_response_hours"] < 0).sum()),
        "status": "PASS" if (df["first_response_hours"] < 0).sum() == 0 else "FAIL",
    })
    checks.append({
        "check": "Negative resolution times",
        "result": int((df["resolution_time_hours"] < 0).sum()),
        "status": "PASS" if (df["resolution_time_hours"] < 0).sum() == 0 else "FAIL",
    })
    checks.append({
        "check": "Null created_at dates",
        "result": int(df["created_at"].isna().sum()),
        "status": "PASS" if df["created_at"].isna().sum() == 0 else "FAIL",
    })
    checks.append({
        "check": "Null issue types",
        "result": int(df["issue_type"].isna().sum()),
        "status": "PASS" if df["issue_type"].isna().sum() == 0 else "FAIL",
    })
    return pd.DataFrame(checks)


def summarize(df: pd.DataFrame) -> dict:
    total = len(df)
    resolved = int((df["status"] == "resolved").sum())
    open_tickets = int(df["status"].isin(["open", "pending_customer"]).sum())
    avg_first_response = round(df["first_response_hours"].mean(), 2)
    avg_resolution = round(df["resolution_time_hours"].mean(), 2)
    sla_rate = round(df["sla_breached"].mean() * 100, 2)
    top_issue = df["issue_type"].value_counts().idxmax()
    top_issue_pct = round(df["issue_type"].value_counts(normalize=True).max() * 100, 2)
    return {
        "total_tickets": total,
        "resolved_tickets": resolved,
        "open_tickets": open_tickets,
        "avg_first_response_hours": avg_first_response,
        "avg_resolution_hours": avg_resolution,
        "sla_breach_rate_pct": sla_rate,
        "top_issue_type": top_issue,
        "top_issue_share_pct": top_issue_pct,
    }


def build_report(df: pd.DataFrame) -> str:
    metrics = summarize(df)
    by_issue = df.groupby("issue_type").agg(
        ticket_count=("ticket_id", "count"),
        avg_first_response_hours=("first_response_hours", "mean"),
        avg_resolution_hours=("resolution_time_hours", "mean"),
        sla_breach_rate=("sla_breached", "mean"),
    ).sort_values("ticket_count", ascending=False).reset_index()

    by_team = df.groupby("assigned_team").agg(
        ticket_count=("ticket_id", "count"),
        sla_breach_rate=("sla_breached", "mean"),
    ).sort_values("ticket_count", ascending=False).reset_index()

    lines = [
        "# Executive Summary",
        "",
        f"- Total tickets analyzed: **{metrics['total_tickets']}**",
        f"- Resolved tickets: **{metrics['resolved_tickets']}**",
        f"- Open/pending tickets: **{metrics['open_tickets']}**",
        f"- Average first response: **{metrics['avg_first_response_hours']} hours**",
        f"- Average resolution time: **{metrics['avg_resolution_hours']} hours**",
        f"- SLA breach rate: **{metrics['sla_breach_rate_pct']}%**",
        f"- Most frequent issue type: **{metrics['top_issue_type']}** ({metrics['top_issue_share_pct']}%)",
        "",
        "## Top issue categories",
        "",
    ]
    for _, row in by_issue.head(5).iterrows():
        lines.append(
            f"- {row['issue_type']}: {int(row['ticket_count'])} tickets | "
            f"avg first response {row['avg_first_response_hours']:.2f}h | "
            f"SLA breach rate {row['sla_breach_rate']*100:.1f}%"
        )

    lines += ["", "## Team load", ""]
    for _, row in by_team.iterrows():
        lines.append(
            f"- {row['assigned_team']}: {int(row['ticket_count'])} tickets | "
            f"SLA breach rate {row['sla_breach_rate']*100:.1f}%"
        )

    return "\n".join(lines) + "\n"


def generate_figures(df: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # 1) Ticket volume by issue type
    issue_counts = (
        df["issue_type"]
        .value_counts()
        .sort_values(ascending=True)
    )
    plt.figure(figsize=(10, 6))
    plt.barh(issue_counts.index, issue_counts.values)
    plt.title("Ticket Distribution by Issue Type")
    plt.xlabel("Tickets")
    plt.ylabel("Issue Type")
    plt.tight_layout()
    plt.savefig(output_dir / "issue_distribution.png", dpi=180)
    plt.close()

    # 2) Resolution time by issue type
    issue_order = df["issue_type"].value_counts().index.tolist()
    grouped = [df.loc[df["issue_type"] == issue, "resolution_time_hours"].dropna() for issue in issue_order]
    plt.figure(figsize=(12, 6))
    plt.boxplot(grouped, tick_labels=issue_order, vert=True)
    plt.title("Resolution Time by Issue Type")
    plt.xlabel("Issue Type")
    plt.ylabel("Resolution Time (hours)")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "resolution_by_issue.png", dpi=180)
    plt.close()

    # 3) SLA breach by severity
    sla_by_severity = (
        df.groupby("severity")["sla_breached"]
        .mean()
        .reindex(sorted(df["severity"].dropna().unique()))
    )
    plt.figure(figsize=(8, 5))
    plt.bar(sla_by_severity.index.astype(str), sla_by_severity.values)
    plt.title("SLA Breach Rate by Severity")
    plt.xlabel("Severity")
    plt.ylabel("SLA breach rate")
    plt.tight_layout()
    plt.savefig(output_dir / "sla_by_severity.png", dpi=180)
    plt.close()

    # 4) Weekly ticket trend
    weekly = (
        df.set_index("created_at")
        .resample("W")
        .size()
        .reset_index(name="tickets")
    )
    plt.figure(figsize=(12, 5))
    plt.plot(weekly["created_at"], weekly["tickets"], marker="o")
    plt.title("Weekly Ticket Trend")
    plt.xlabel("Week")
    plt.ylabel("Tickets")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(output_dir / "weekly_trend.png", dpi=180)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("data/tickets.csv"))
    parser.add_argument("--output", type=Path, default=Path("outputs/executive_summary.md"))
    parser.add_argument("--checks", type=Path, default=Path("outputs/data_quality_checks.csv"))
    parser.add_argument("--figures", type=Path, default=Path("docs/figures"))
    args = parser.parse_args()

    df = load_data(args.input)
    checks = validate(df)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.checks.parent.mkdir(parents=True, exist_ok=True)

    args.checks.write_text(checks.to_csv(index=False), encoding="utf-8")
    args.output.write_text(build_report(df), encoding="utf-8")
    generate_figures(df, args.figures)

    print(f"Report written to {args.output}")
    print(f"Validation checks written to {args.checks}")
    print(f"Figures written to {args.figures}")


if __name__ == "__main__":
    main()
