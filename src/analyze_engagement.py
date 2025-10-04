import argparse
import pandas as pd

def analyze(infile: str, top_k: int, outfile: str):
    df = pd.read_csv(infile)
    if "engagement" not in df.columns:
        df["engagement"] = df["likes"].fillna(0) + df["comments"].fillna(0)
    top = df.sort_values("engagement", ascending=False).head(top_k)
    top.to_csv(outfile, index=False, encoding="utf-8")
    print("Top posts:")
    print(top[["shortcode","caption","likes","comments","engagement"]])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--infile", default="data/posts_data.csv")
    ap.add_argument("--top_k", type=int, default=5)
    ap.add_argument("--out", default="data/top_posts.csv")
    args = ap.parse_args()
    analyze(args.infile, args.top_k, args.out)

if __name__ == "__main__":
    main()
