import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
matplotlib.use("Agg")
matplotlib.rcParams["font.family"] = "MS Gothic"

from pipeline.storage import load_from_db


def plot_rating_vs_price(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ratings = sorted(df["rating"].unique())
    data = [df[df["rating"] == r]["price"].values for r in ratings]
    bp = ax.boxplot(data, patch_artist=True, tick_labels=[f"★{r}" for r in ratings])
    colors = ["#fef3c7", "#fde68a", "#fbbf24", "#f59e0b", "#d97706"]
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color)
    ax.set_title("評価別の価格分布", fontsize=14, fontweight="bold")
    ax.set_xlabel("評価")
    ax.set_ylabel("価格 (£)")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("rating_vs_price.png", dpi=150)
    print("グラフを rating_vs_price.png に保存しました！")


def plot_price_range(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    counts = df["price_range"].value_counts().sort_index()
    bars = ax.bar(counts.index.astype(str), counts.values, color="#3b82f6", alpha=0.8)
    for bar, val in zip(bars, counts.values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                str(val), ha="center", va="bottom", fontsize=11)
    ax.set_title("価格帯ごとの冊数", fontsize=14, fontweight="bold")
    ax.set_xlabel("価格帯")
    ax.set_ylabel("冊数")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("price_range.png", dpi=150)
    print("グラフを price_range.png に保存しました！")


def plot_top_rated(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(9, 6))
    top = df[df["rating"] == 5].sort_values("price").head(10)
    ax.barh(top["title"].str[:30], top["price"], color="#10b981", alpha=0.8)
    ax.set_title("★5評価の本（価格が安い順）", fontsize=14, fontweight="bold")
    ax.set_xlabel("価格 (£)")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig("top_rated.png", dpi=150)
    print("グラフを top_rated.png に保存しました！")


if __name__ == "__main__":
    df = load_from_db()
    plot_rating_vs_price(df)
    plot_price_range(df)
    plot_top_rated(df)