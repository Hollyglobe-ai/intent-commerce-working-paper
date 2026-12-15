"""
Answer-level metrics for the Intent Commerce working paper.

Reads a coded answer file (CSV, one row per first-turn AI answer) and prints,
per platform: clarifying-question rate, recommend-before-ask rate, ad rate,
product-card rate, and brand mention / first-pick rates.

Usage:
    python code/metrics.py data/sample_answers.csv
    python code/metrics.py data/sample_answers.csv --brand "La Roche-Posay"

Column definitions: see data/codebook.csv.
"""
import argparse
import csv
from collections import defaultdict


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def share(rows, cond):
    rows = list(rows)
    return sum(1 for r in rows if cond(r)) / len(rows) if rows else 0.0


def brands(row):
    raw = row.get("brands_mentioned", "") or ""
    return [b.strip() for b in raw.split(";") if b.strip() and b.strip().lower() != "none"]


def platform_summary(rows):
    by_platform = defaultdict(list)
    for r in rows:
        by_platform[r["platform"]].append(r)
    out = {}
    for platform, items in sorted(by_platform.items()):
        asked = [r for r in items if r["asked_followup"] == "yes"]
        # "not applicable" (knowledge questions with nothing to recommend) is excluded
        applicable = [r for r in asked if r["recommend_before_ask"] in ("yes", "no")]
        out[platform] = {
            "n": len(items),
            "clarifying_question_rate": share(items, lambda r: r["asked_followup"] == "yes"),
            "recommend_before_ask_rate": share(applicable, lambda r: r["recommend_before_ask"] == "yes"),
            "ad_rate": share(items, lambda r: r["has_ad"] == "yes"),
            "product_card_rate": share(items, lambda r: int(float(r["product_cards"] or 0)) > 0),
        }
    return out


def mention_and_first(rows, brand):
    """Mention rate, first-pick rate, and first-pick-to-mention ratio for one brand."""
    n = len(rows)
    mentioned = sum(1 for r in rows if brand in brands(r))
    first = sum(1 for r in rows if (r.get("first_brand") or "").strip() == brand)
    return {
        "mention_rate": mentioned / n if n else 0.0,
        "first_pick_rate": first / n if n else 0.0,
        "first_given_mention": first / mentioned if mentioned else 0.0,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv_path")
    p.add_argument("--brand", help="report mention and first-pick rates for this brand")
    a = p.parse_args()
    rows = load(a.csv_path)
    for platform, m in platform_summary(rows).items():
        print(f"{platform} (n={m['n']})")
        print(f"  clarifying questions   {m['clarifying_question_rate']:.0%}")
        print(f"  recommend before ask   {m['recommend_before_ask_rate']:.0%}")
        print(f"  labeled ad shown       {m['ad_rate']:.0%}")
        print(f"  product cards shown    {m['product_card_rate']:.0%}")
    if a.brand:
        m = mention_and_first(rows, a.brand)
        print(f"{a.brand}: mentioned {m['mention_rate']:.0%}, first pick {m['first_pick_rate']:.0%}, "
              f"first pick when mentioned {m['first_given_mention']:.0%}")


if __name__ == "__main__":
    main()
