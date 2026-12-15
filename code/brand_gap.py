"""
AI-market brand gap (paper section on brand rankings).

Compares a market ranking (by share or sales) with the order in which an AI
answer lists brands. Returns:
  - coverage: share of the market's top-N brands that appear in the AI answer
  - rho: Spearman rank correlation between market position and AI position
         (brands missing from the AI answer are placed after its last brand)

Usage:
    python code/brand_gap.py
"""
from scipy.stats import spearmanr


def ai_market_gap(market_rank, ai_rank, top_n=5):
    top = market_rank[:top_n]
    coverage = sum(1 for b in top if b in ai_rank) / len(top)
    missing_rank = len(ai_rank) + 1
    market_pos = list(range(1, len(top) + 1))
    ai_pos = [ai_rank.index(b) + 1 if b in ai_rank else missing_rank for b in top]
    rho, _ = spearmanr(market_pos, ai_pos)
    return coverage, float(round(rho, 2))


if __name__ == "__main__":
    # Illustrative input only, not measured data. Replace with your own rankings.
    market = ["Brand A", "Brand B", "Brand C", "Brand D", "Brand E"]
    ai = ["Brand B", "Brand A", "Brand C", "Brand E", "Brand D"]
    print(ai_market_gap(market, ai))  # (1.0, 0.8)
