import argparse
import json
import re
from typing import List, Dict, Any, Optional
import requests
from bs4 import BeautifulSoup
import pandas as pd

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
}

def extract_shared_data(html: str) -> Optional[Dict[str, Any]]:
    """
    Essaie de récupérer un bloc JSON embarqué dans la page IG.
    (Instagram change souvent sa structure ; best-effort.)
    """
    soup = BeautifulSoup(html, "html.parser")
    for script in soup.find_all("script"):
        s = script.string
        if not s:
            continue
        if "ProfilePage" in s and "graphql" in s:
            m = re.search(r'({.*"ProfilePage".*})', s)
            if m:
                try:
                    return json.loads(m.group(1))
                except Exception:
                    pass
    return None

def parse_posts_from_graphql(shared: Dict[str, Any]) -> List[Dict[str, Any]]:
    posts = []
    try:
        profile_pages = shared.get("entry_data", {}).get("ProfilePage", [])
        if profile_pages:
            user = profile_pages[0]["graphql"]["user"]
            edges = user["edge_owner_to_timeline_media"]["edges"]
            for e in edges:
                node = e["node"]
                caption = ""
                try:
                    cap_edges = node.get("edge_media_to_caption", {}).get("edges", [])
                    if cap_edges:
                        caption = cap_edges[0]["node"].get("text", "")
                except Exception:
                    pass
                posts.append({
                    "id": node.get("id"),
                    "shortcode": node.get("shortcode"),
                    "timestamp": node.get("taken_at_timestamp"),
                    "likes": node.get("edge_liked_by", {}).get("count", 0),
                    "comments": node.get("edge_media_to_comment", {}).get("count", 0),
                    "caption": caption[:120] if caption else "",
                    "url": f"https://www.instagram.com/p/{node.get('shortcode')}/" if node.get("shortcode") else None
                })
    except Exception:
        pass
    return posts

def fetch_user_posts(username: str) -> pd.DataFrame:
    url = f"https://www.instagram.com/{username}/"
    r = requests.get(url, headers=HEADERS, timeout=15)
    if r.status_code != 200:
        raise RuntimeError(f"Echec de récupération de la page: HTTP {r.status_code}")
    shared = extract_shared_data(r.text)
    records = parse_posts_from_graphql(shared) if shared else []
    df = pd.DataFrame.from_records(records)
    if not df.empty:
        df["engagement"] = df["likes"].fillna(0) + df["comments"].fillna(0)
    return df

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--username", required=True, help="Nom d'utilisateur Instagram (profil public)")
    ap.add_argument("--out", default="data/posts_data.csv", help="Chemin de sortie CSV")
    args = ap.parse_args()

    df = fetch_user_posts(args.username)
    if df is None or df.empty:
        print("Avertissement: aucune donnée extraite. Utilisez data/sample_posts.csv pour la démonstration.")
        return
    import os
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    df.to_csv(args.out, index=False, encoding="utf-8")
    print(f"OK: {len(df)} posts enregistrés -> {args.out}")

if __name__ == "__main__":
    main()
