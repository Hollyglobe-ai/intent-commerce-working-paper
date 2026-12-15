"""
Illustration for the memory section: one way an assistant could handle
conflicting memories for the same slot (e.g. home size, children) instead of
silently picking an old detail.

This is a design sketch for discussion, not code from any platform.

Usage:
    python code/memory_resolve.py
"""


def resolve(memories, slot):
    """Return ("use", memory) when one value is clearly current, else ("ask", values)."""
    items = [m for m in memories if m["type"] == slot]
    values = {m["fact"] for m in items}
    if len(values) <= 1:
        return ("use", items[0] if items else None)
    latest = max(items, key=lambda m: m["stated_at"])
    if latest["confidence"] >= 0.8 and latest.get("supersedes"):
        return ("use", latest)
    return ("ask", sorted(values))  # ask the user before recommending


if __name__ == "__main__":
    memories = [
        {"id": "m1", "type": "home", "fact": "two-storey house", "stated_at": "2026-10-02T10:00:00+08:00",
         "confidence": 0.7},
        {"id": "m2", "type": "home", "fact": "60 m2 rented flat", "stated_at": "2026-12-11T20:15:00+08:00",
         "confidence": 0.9},
    ]
    print(resolve(memories, "home"))  # ('ask', ['60 m2 rented flat', 'two-storey house'])
