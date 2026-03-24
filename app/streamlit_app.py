from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="EdTech Support Intelligence",
    page_icon="📊",
    layout="wide",
)

DATA_PATH = Path("data/tickets.csv")

@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["created_at", "closed_at"])
    return df


def kpi_card(label: str, value: str, subtitle: str | None = None) -> None:
    st.metric(label, value, subtitle if subtitle else None)


def main() -> None:
    st.title("EdTech Support Intelligence")
    st.caption("Synthetic support operations dashboard for portfolio use.")

    if not DATA_PATH.exists():
        st.error(f"Dataset not found at {DATA_PATH}. Run the data generation step first.")
        return

    df = load_data(DATA_PATH)

    st.sidebar.header("Filters")
    min_date = df["created_at"].min().date()
    max_date = df["created_at"].max().date()

    date_range = st.sidebar.date_input("Created at", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    issue_filter = st.sidebar.multiselect("Issue type", sorted(df["issue_type"].unique()), default=sorted(df["issue_type"].unique()))
    status_filter = st.sidebar.multiselect("Status", sorted(df["status"].unique()), default=sorted(df["status"].unique()))
    severity_filter = st.sidebar.multiselect("Severity", sorted(df["severity"].unique()), default=sorted(df["severity"].unique()))

    filtered = df[
        (df["created_at"].dt.date >= start_date) &
        (df["created_at"].dt.date <= end_date) &
        (df["issue_type"].isin(issue_filter)) &
        (df["status"].isin(status_filter)) &
        (df["severity"].isin(severity_filter))
    ].copy()

    if filtered.empty:
        st.warning("No tickets match the selected filters.")
        return

    total = len(filtered)
    resolved = int((filtered["status"] == "resolved").sum())
    open_tickets = int(filtered["status"].isin(["open", "pending_customer"]).sum())
    sla_rate = filtered["sla_breached"].mean() * 100
    avg_first = filtered["first_response_hours"].mean()
    avg_res = filtered["resolution_time_hours"].mean()

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        kpi_card("Tickets", f"{total}")
    with c2:
        kpi_card("Resolved", f"{resolved}")
    with c3:
        kpi_card("Open/Pending", f"{open_tickets}")
    with c4:
        kpi_card("Avg first response", f"{avg_first:.2f} h")
    with c5:
        kpi_card("SLA breaches", f"{sla_rate:.1f}%")

    st.divider()

    left, right = st.columns((2, 1))
    with left:
        issue_counts = filtered.groupby("issue_type").size().reset_index(name="tickets")
        fig = px.bar(issue_counts, x="issue_type", y="tickets", title="Ticket volume by issue type")
        st.plotly_chart(fig, width='stretch')

    with right:
        severity_counts = filtered.groupby("severity")["sla_breached"].mean().reset_index(name="sla_breach_rate")
        fig = px.bar(severity_counts, x="severity", y="sla_breach_rate", title="SLA breach rate by severity")
        st.plotly_chart(fig, width='stretch')

    col1, col2 = st.columns(2)
    with col1:
        trend = filtered.set_index("created_at").resample("W").size().reset_index(name="tickets")
        fig = px.line(trend, x="created_at", y="tickets", markers=True, title="Weekly ticket trend")
        st.plotly_chart(fig, width='stretch')

    with col2:
        team_table = filtered.groupby("assigned_team").agg(
            tickets=("ticket_id", "count"),
            sla_breach_rate=("sla_breached", "mean"),
            avg_first_response_hours=("first_response_hours", "mean"),
        ).sort_values("tickets", ascending=False).reset_index()
        st.dataframe(team_table, width='stretch', hide_index=True)

    st.subheader("Data quality checks")
    quality_checks = pd.DataFrame(
        [
            {"check": "Null ticket IDs", "result": int(filtered["ticket_id"].isna().sum()), "status": "PASS" if filtered["ticket_id"].isna().sum() == 0 else "FAIL"},
            {"check": "Negative first response times", "result": int((filtered["first_response_hours"] < 0).sum()), "status": "PASS" if (filtered["first_response_hours"] < 0).sum() == 0 else "FAIL"},
            {"check": "Negative resolution times", "result": int((filtered["resolution_time_hours"] < 0).sum()), "status": "PASS" if (filtered["resolution_time_hours"] < 0).sum() == 0 else "FAIL"},
        ]
    )
    st.dataframe(quality_checks, width='stretch', hide_index=True)

    st.subheader("Raw tickets")
    st.dataframe(
        filtered.sort_values("created_at", ascending=False).head(50),
        use_container_width=True,
        hide_index=True,
    )


if __name__ == "__main__":
    main()
