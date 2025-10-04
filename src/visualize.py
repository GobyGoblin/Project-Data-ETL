import argparse
import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_top(infile: str, outfile: str):
    df = pd.read_csv(infile)
    labels = df["caption"].fillna("").apply(lambda s: (s[:30] + "…") if len(s) > 30 else s)
    values = df["engagement"]
    plt.figure(figsize=(10,6))
    plt.bar(range(len(values)), values)
    plt.xticks(range(len(values)), labels, rotation=45, ha="right")
    plt.ylabel("Engagement (likes + commentaires)")
    plt.title("Top posts par engagement")
    os.makedirs(os.path.dirname(outfile), exist_ok=True)
    plt.tight_layout()
    plt.savefig(outfile, dpi=200)
    print(f"Chart saved -> {outfile}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--infile", default="data/top_posts.csv")
    ap.add_argument("--out", default="outputs/top_posts.png")
    args = ap.parse_args()
    plot_top(args.infile, args.out)

if __name__ == "__main__":
    main()
