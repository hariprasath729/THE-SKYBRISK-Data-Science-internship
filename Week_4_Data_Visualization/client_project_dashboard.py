"""
Week 4 Client Project: Feature Relationship Visualization Dashboard
-------------------------------------------------------------------
Generates a multi-panel visualization dashboard (scatter plot, histogram,
boxplot, and correlation heatmap) for a synthetic employee performance &
compensation dataset and saves the plots to the `plots/` folder.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def build_dataset(seed: int = 42) -> pd.DataFrame:
    """Create a synthetic employee analytics dataset."""
    rng = np.random.default_rng(seed)
    n = 150
    departments = rng.choice(["Engineering", "Sales", "Marketing", "Operations"], size=n)
    experience = np.round(rng.uniform(0.5, 15.0, size=n), 1)
    training_hours = np.round(rng.normal(35, 10, size=n).clip(10, 70), 1)
    performance_score = np.round(
        (55 + 2.1 * experience + 0.25 * training_hours + rng.normal(0, 5, size=n)).clip(40, 100),
        1,
    )
    salary_k = np.round(
        42 + 4.5 * experience + 0.35 * performance_score + rng.normal(0, 6, size=n),
        1,
    )
    return pd.DataFrame(
        {
            "department": departments,
            "experience_years": experience,
            "training_hours": training_hours,
            "performance_score": performance_score,
            "salary_k": salary_k,
        }
    )


def create_dashboard(df: pd.DataFrame, output_dir: Path) -> Path:
    """Create and save a 2x2 visualization dashboard."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="Set2")

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Employee Analytics Dashboard: Feature Relationships", fontsize=16, fontweight="bold")

    # 1. Scatter plot: Experience vs Salary by Department
    sns.scatterplot(
        data=df,
        x="experience_years",
        y="salary_k",
        hue="department",
        alpha=0.8,
        ax=axes[0, 0],
    )
    axes[0, 0].set_title("Experience vs. Salary by Department")
    axes[0, 0].set_xlabel("Experience (Years)")
    axes[0, 0].set_ylabel("Salary ($K)")

    # 2. Histogram: Salary Distribution
    sns.histplot(data=df, x="salary_k", kde=True, bins=20, color="steelblue", ax=axes[0, 1])
    axes[0, 1].set_title("Salary Distribution ($K)")
    axes[0, 1].set_xlabel("Salary ($K)")
    axes[0, 1].set_ylabel("Count")

    # 3. Boxplot: Performance Score by Department
    sns.boxplot(data=df, x="department", y="performance_score", hue="department", legend=False, ax=axes[1, 0])
    axes[1, 0].set_title("Performance Score by Department")
    axes[1, 0].set_xlabel("Department")
    axes[1, 0].set_ylabel("Performance Score")

    # 4. Correlation Heatmap
    corr = df.select_dtypes(include="number").corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=axes[1, 1])
    axes[1, 1].set_title("Numeric Feature Correlation Heatmap")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    dashboard_path = output_dir / "dashboard_feature_relationships.png"
    fig.savefig(dashboard_path, dpi=150)
    plt.close(fig)
    return dashboard_path


def main() -> None:
    df = build_dataset()
    plots_dir = Path(__file__).parent / "plots"
    saved_path = create_dashboard(df, plots_dir)
    print(f"Dashboard saved to: {saved_path}")


if __name__ == "__main__":
    main()

