"""
Week 4 Hands-On: Dataset Visualizations with Matplotlib & Seaborn
-----------------------------------------------------------------
Generates individual exploratory plots (bar chart & pairplot) and saves them
to `plots/` for dataset analysis.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def main() -> None:
    sns.set_theme(style="whitegrid", palette="Set2")
    rng = np.random.default_rng(42)
    n = 120

    df = pd.DataFrame({
        "department": rng.choice(["Engineering", "Sales", "Marketing", "Operations"], size=n),
        "experience_years": np.round(rng.uniform(0.5, 15.0, size=n), 1),
        "performance_score": np.round(rng.normal(78, 8, size=n).clip(50, 100), 1),
        "salary_k": np.round(rng.normal(85, 18, size=n).clip(45, 140), 1),
    })

    plots_dir = Path(__file__).parent / "plots"
    plots_dir.mkdir(parents=True, exist_ok=True)

    # 1. Matplotlib Bar Chart: Average Salary by Department
    dept_avg = df.groupby("department")["salary_k"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(dept_avg.index, dept_avg.values, color="teal", alpha=0.85)
    ax.set_title("Average Salary ($K) by Department")
    ax.set_xlabel("Average Salary ($K)")
    ax.set_ylabel("Department")
    plt.tight_layout()
    bar_path = plots_dir / "hands_on_salary_by_department.png"
    fig.savefig(bar_path, dpi=150)
    plt.close(fig)

    # 2. Seaborn Pairplot
    pair = sns.pairplot(df, hue="department", corner=True, diag_kind="kde")
    pair.fig.suptitle("Pairwise Feature Relationships by Department", y=1.02)
    pair_path = plots_dir / "hands_on_pairplot.png"
    pair.fig.savefig(pair_path, dpi=150, bbox_inches="tight")
    plt.close(pair.fig)

    print(f"Saved bar chart to: {bar_path}")
    print(f"Saved pairplot to : {pair_path}")


if __name__ == "__main__":
    main()

