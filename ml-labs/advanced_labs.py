"""Executable, independent toy cases for lessons 07–18. Standard library only."""
import argparse
import json
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime


def sql():
    """Select the intended station without silently deleting unmatched meter rows."""
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
            CREATE TABLE meter(t INTEGER PRIMARY KEY, kwh REAL NOT NULL);
            CREATE TABLE weather(t INTEGER, station TEXT, temperature REAL NOT NULL,
                                 PRIMARY KEY(t, station));
            INSERT INTO meter VALUES (10,12), (11,8), (12,6);
            INSERT INTO weather VALUES (10,'A',24), (10,'B',25), (11,'A',27);
        """)
        unsafe_n, unsafe_kwh = db.execute("""
            SELECT count(*), sum(kwh) FROM meter JOIN weather USING(t)
        """).fetchone()
        rows = db.execute("""
            SELECT m.t, m.kwh, w.temperature FROM meter AS m LEFT JOIN weather AS w
            ON m.t = w.t AND w.station = 'A' ORDER BY m.t
        """).fetchall()
    return {"unsafe_rows": unsafe_n, "unsafe_total_kwh": unsafe_kwh,
            "meter_rows": len(rows), "meter_total_kwh": sum(r[1] for r in rows),
            "unmatched_hours": [r[0] for r in rows if r[2] is None]}


def clock():
    """Get the latest visible version per event, not the final corrected one."""
    decision = datetime.fromisoformat("2026-08-01T10:05:00+08:00")
    snapshots = [
        ("manual", "2026-07-31T13:00:00+08:00", "2026-08-01T10:30:00+08:00", 3),
        ("sensor", "2026-08-01T10:00:00+08:00", "2026-08-01T10:03:00+08:00", 6),
        ("sensor", "2026-08-01T10:00:00+08:00", "2026-08-01T11:00:00+08:00", 7),
    ]
    chosen = {}
    excluded = 0
    for name, observed, available, value in snapshots:
        observed = datetime.fromisoformat(observed)
        available = datetime.fromisoformat(available)
        if not observed <= available <= decision:
            excluded += 1
            continue
        key = (name, observed)
        if key not in chosen or available > chosen[key][0]:
            chosen[key] = available, value
    return {"visible": {f"{name}@{t.isoformat()}": pair[1]
                        for (name, t), pair in chosen.items()}, "excluded": excluded}


def prob():
    """Evaluate probabilities and use a constant as an explicit baseline."""
    predictions = [(0.9, 1), (0.8, 0), (0.3, 1), (0.2, 0)]
    bins = defaultdict(list)
    for p, y in predictions:
        bins["high" if p >= 0.5 else "low"].append((p, y))
    return {"brier": sum((p-y)**2 for p, y in predictions) / len(predictions),
            "constant_brier": sum((0.5-y)**2 for _, y in predictions) / len(predictions),
            "bins": {k: {"n": len(v), "mean_p": sum(p for p, _ in v)/len(v),
                         "observed": sum(y for _, y in v)/len(v)}
                     for k, v in bins.items()}}


def roll():
    """Run chronological splits and require complete labels before fitting."""
    actual = (12, 10, 11, 13, 16, 15, 14, 17, 18, 14, 16, 20)
    label_span = 3
    labels = {i: sum(actual[i:i+label_span]) for i in range(len(actual)-label_span+1)}
    folds = []
    for start in (5, 7, 9):
        train = [i for i in labels if i + label_span <= start]
        last = max(train)
        pred = labels[last]
        folds.append({"test_start": start, "last_train_start": last,
                      "last_train_end_exclusive": last+label_span,
                      "forecast": pred, "actual": labels[start],
                      "absolute_error": abs(pred-labels[start])})
    return {"folds": folds, "mae": sum(row["absolute_error"] for row in folds)/len(folds)}


def energy():
    """Integrate observed intervals and avoid labeling partial observations as totals."""
    kw_by_quarter = {0: 4, 1: 8, 3: 4}
    if not set(kw_by_quarter) <= set(range(4)):
        raise ValueError("Invalid quarter-hour index")
    observed = sum(kw_by_quarter.values()) * 0.25
    return {"observed_kwh": observed, "coverage": len(kw_by_quarter) / 4,
            "hour_total_kwh": observed if len(kw_by_quarter) == 4 else None,
            "missing_quarters": sorted(set(range(4)) - kw_by_quarter.keys())}


def search():
    """Tiny auditable token search baseline. Not a vector model or factual QA."""
    documents = {
        "D01": "负荷 缺测 空值 不等于 零",
        "D02": "停机 电表 零 实测",
        "D03": "节电 电量 单价 账单",
    }
    questions = [("缺测 零", {"D01"}), ("账单 单价", {"D03"}), ("保修 期限", set())]
    per_query = []
    for query, relevant in questions:
        q = Counter(query.split())
        scores = [(sum((q & Counter(t.split())).values()), ident)
                  for ident, t in documents.items()]
        ranked = [ident for score, ident in sorted(scores, key=lambda x: (-x[0], x[1]))
                  if score > 0][:2]
        first = next((i for i, doc in enumerate(ranked, 1) if doc in relevant), None)
        per_query.append({"query": query, "ranked": ranked, "first_relevant": first,
                          "unanswerable": not relevant,
                          "recall_at_2": len(set(ranked) & relevant)/len(relevant) if relevant else None,
                          "reciprocal_rank": (1/first if first else 0.0) if relevant else None})
    return {"queries": per_query, "mrr_answerable": sum(
        r["reciprocal_rank"] for r in per_query if not r["unanswerable"]) /
        sum(not r["unanswerable"] for r in per_query)}


LABS = {fn.__name__: fn for fn in (sql, clock, prob, roll, energy, search)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=[*LABS, "all"], default="all", nargs="?")
    args = parser.parse_args()
    result = {name: fn() for name, fn in LABS.items()} if args.lab == "all" else LABS[args.lab]()
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
