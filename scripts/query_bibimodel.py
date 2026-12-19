#!/usr/bin/env python3
"""Zero-dependency CLI to inspect BiBi Score v2.0 AI image & video rankings.

Examples:
  python3 scripts/query_bibimodel.py --category video --top 10
  python3 scripts/query_bibimodel.py --category image --sort value --top 8
  python3 scripts/query_bibimodel.py --live --category video --top 5
"""
import argparse
import csv
import json
import pathlib
import urllib.request

LIVE_JSON = "https://www.bibimodel.com/data/v1/leaderboard.json"
LOCAL_CSV = pathlib.Path(__file__).resolve().parent.parent / "data" / "overall_leaderboard_v2.csv"


def load_rows(category: str, live: bool):
    if live:
        req = urllib.request.Request(LIVE_JSON, headers={"User-Agent": "BiBiModel-CLI/2.0 (+https://www.bibimodel.com/)"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        key = "overallImageRankings" if category == "image" else "overallVideoRankings"
        return [
            {
                "rank": int(r["rank"]),
                "model": r["model"],
                "tier": r["tier"],
                "overall": float(r["overallScore"]),
                "value": float(r["valueScore"]),
                "cost": r["costLabel"],
                "method": r["evalMethod"],
                "url": "https://www.bibimodel.com" + r["evidenceUrl"],
            }
            for r in data[key]
        ]

    rows = []
    with open(LOCAL_CSV, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("category", "").strip().lower() != category:
                continue
            rows.append({
                "rank": int(r["rank"]),
                "model": r["model"],
                "tier": r["tier"],
                "overall": float(r["overall_score"]),
                "value": float(r["value_score"]),
                "cost": f"${float(r['avg_cost_usd']):.3f}" if r.get("avg_cost_usd") else "",
                "method": r.get("eval_method", ""),
                "url": r.get("evidence_url", "https://www.bibimodel.com/leaderboard/"),
            })
    return rows


def main():
    p = argparse.ArgumentParser(description="Query BiBi Score v2.0 AI Model Rankings")
    p.add_argument("--category", choices=["image", "video"], default="video")
    p.add_argument("--sort", choices=["overall", "value"], default="overall")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--live", action="store_true", help="Fetch live JSON from bibimodel.com")
    args = p.parse_args()

    rows = load_rows(args.category, args.live)
    rows.sort(key=lambda r: r[args.sort], reverse=True)
    rows = rows[: max(1, args.top)]

    src = LIVE_JSON if args.live else str(LOCAL_CSV.name)
    print(f"BiBi Score v2.0 — {args.category.title()} Top {len(rows)} (sorted by {args.sort}, source: {src})")
    print("-" * 104)
    print(f"{'#':>3}  {'Model':<24} {'Tier':<4} {'Overall':>7} {'Value':>6}  {'USD Cost':<26} {'Eval Method'}")
    print("-" * 104)
    for i, r in enumerate(rows, 1):
        print(f"{i:>3}  {r['model']:<24} {r['tier']:<4} {r['overall']:>7.1f} {r['value']:>6.1f}  {r['cost']:<26} {r['method']}")
    print("-" * 104)
    print("Full side-by-side videos, images & USD calculators: https://www.bibimodel.com/leaderboard/")


if __name__ == "__main__":
    main()
