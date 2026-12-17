from pathlib import Path

import numpy as np
import pandas as pd


SEED = 42
ROW_COUNT = 2_500


def generate_data(output_path: Path) -> pd.DataFrame:
    rng = np.random.default_rng(SEED)
    customers = 800
    customer_ids = np.arange(1, customers + 1)

    customer_tiers = rng.choice(
        ["new", "regular", "loyal"],
        size=customers,
        p=[0.50, 0.35, 0.15],
    )
    country_by_customer = rng.choice(
        ["China", "US", "UK", "Singapore", "Germany"],
        size=customers,
        p=[0.45, 0.20, 0.12, 0.13, 0.10],
    )
    customer_tier_map = dict(zip(customer_ids, customer_tiers))
    country_map = dict(zip(customer_ids, country_by_customer))

    order_dates = pd.to_datetime(
        "2024-01-01"
    ) + pd.to_timedelta(rng.integers(0, 730, size=ROW_COUNT), unit="D")

    data = pd.DataFrame(
        {
            "order_id": np.arange(1001, 1001 + ROW_COUNT),
            "customer_id": rng.choice(customer_ids, size=ROW_COUNT),
            "order_date": order_dates,
            "category": rng.choice(
                ["Electronics", "Home", "Beauty", "Fashion", "Sports"],
                size=ROW_COUNT,
                p=[0.24, 0.20, 0.18, 0.28, 0.10],
            ),
            "quantity": rng.integers(1, 5, size=ROW_COUNT),
            "unit_price": rng.normal(160, 85, size=ROW_COUNT).clip(20, 500).round(2),
            "discount_rate": rng.choice(
                [0.0, 0.05, 0.10, 0.15, 0.20],
                size=ROW_COUNT,
                p=[0.45, 0.20, 0.20, 0.10, 0.05],
            ),
        }
    )
    data["customer_tier"] = data["customer_id"].map(customer_tier_map)
    data["country"] = data["customer_id"].map(country_map)
    data["gross_revenue"] = (
        data["quantity"] * data["unit_price"]
    ).round(2)
    data["net_revenue"] = (
        data["gross_revenue"] * (1 - data["discount_rate"])
    ).round(2)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)
    return data


if __name__ == "__main__":
    generate_data(Path("data/ecommerce_orders.csv"))
