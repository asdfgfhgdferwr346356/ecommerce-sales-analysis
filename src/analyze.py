from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def load_data(input_path: Path) -> pd.DataFrame:
    data = pd.read_csv(input_path, parse_dates=["order_date"])
    data["order_month"] = data["order_date"].dt.to_period("M").astype(str)
    data["year"] = data["order_date"].dt.year
    return data


def build_summary(data: pd.DataFrame) -> dict:
    summary = {
        "orders": len(data),
        "customers": data["customer_id"].nunique(),
        "net_revenue": data["net_revenue"].sum(),
        "average_order_value": data.groupby("order_id")["net_revenue"].sum().mean(),
        "repeat_customer_rate": (
            data.groupby("customer_id").size().gt(1).mean()
        ),
    }

    category = (
        data.groupby("category", as_index=False)
        .agg(net_revenue=("net_revenue", "sum"), orders=("order_id", "nunique"))
        .sort_values("net_revenue", ascending=False)
    )
    country = (
        data.groupby("country", as_index=False)
        .agg(net_revenue=("net_revenue", "sum"), customers=("customer_id", "nunique"))
        .sort_values("net_revenue", ascending=False)
    )
    monthly = (
        data.groupby("order_month", as_index=False)
        .agg(net_revenue=("net_revenue", "sum"), orders=("order_id", "nunique"))
    )
    return {
        "summary": summary,
        "category": category,
        "country": country,
        "monthly": monthly,
    }


def write_report(results: dict, output_path: Path) -> None:
    summary = results["summary"]
    category = results["category"]
    country = results["country"]

    top_category = category.iloc[0]
    top_country = country.iloc[0]
    report = (
        "# Analysis Report\n\n"
        "## Executive summary\n\n"
        f"- Orders: **{summary['orders']:,}**\n"
        f"- Unique customers: **{summary['customers']:,}**\n"
        f"- Net revenue: **${summary['net_revenue']:,.2f}**\n"
        f"- Average order value: **${summary['average_order_value']:,.2f}**\n"
        f"- Repeat customer rate: **{summary['repeat_customer_rate']:.1%}**\n\n"
        "## Key findings\n\n"
        f"- **{top_category['category']}** is the largest revenue category "
        f"with ${top_category['net_revenue']:,.2f} in net revenue.\n"
        f"- **{top_country['country']}** is the largest market "
        f"with ${top_country['net_revenue']:,.2f} in net revenue.\n"
        "- Retention and category performance should be monitored by cohort "
        "and acquisition month rather than as a single blended number.\n\n"
        "## Recommended actions\n\n"
        "1. Prioritize the top-performing category in paid campaigns and merchandising.\n"
        "2. Create a repeat-purchase campaign for customers with only one order.\n"
        "3. Segment pricing and promotions by country and customer tier.\n"
        "4. Track monthly net revenue, repeat purchase rate, and AOV in a dashboard.\n"
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")


def save_charts(results: dict, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    category = results["category"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(category["category"], category["net_revenue"], color="#2F80ED")
    ax.set_title("Net Revenue by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Net Revenue")
    ax.ticklabel_format(axis="y", style="plain")
    fig.tight_layout()
    fig.savefig(output_dir / "revenue_by_category.png", dpi=150)
    plt.close(fig)

    monthly = results["monthly"]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(monthly["order_month"], monthly["net_revenue"], marker="o")
    ax.set_title("Monthly Net Revenue")
    ax.set_xlabel("Month")
    ax.set_ylabel("Net Revenue")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(output_dir / "monthly_revenue.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    data = load_data(Path("data/ecommerce_orders.csv"))
    results = build_summary(data)
    write_report(results, Path("reports/summary.md"))
    save_charts(results, Path("reports"))
