"""CAF temporal aggregation prototype. Input: CSV date,archetype,category,domain,score,weight.
Scores and effective weights must come from a versioned external rule set.
Run: python3 temporal.py input.csv
"""
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from datetime import date

def analyze(rows, threshold=0.25, start=None, end=None):
    if (start is None) != (end is None) or (start is not None and start > end):
        raise ValueError('invalid analysis window')
    if not math.isfinite(threshold) or not 0 < threshold <= 1:
        raise ValueError("threshold must be in (0,1]")
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        day = date.fromisoformat(row["date"])
        if start is not None and not start <= day <= end:
            raise ValueError("date outside analysis window")
        if any(not row[k].strip() for k in ("archetype", "category", "domain")):
            raise ValueError("empty identifier")
        key = (row["archetype"], row["category"], day)
        identity = (*key, row["domain"])
        if identity in seen:
            raise ValueError(f"duplicate domain: {identity}")
        seen.add(identity)
        score, weight = float(row["score"]), float(row["weight"])
        if not math.isfinite(score) or not -1 <= score <= 1:
            raise ValueError("score outside [-1,1]")
        if not math.isfinite(weight) or weight < 0:
            raise ValueError("invalid weight")
        groups[key].append((score, weight))
    series = defaultdict(dict)
    for (archetype, category, day), values in groups.items():
        scale = max(w for _, w in values)
        if scale:
            values = [(s, w/scale) for s,w in values]
        total = math.fsum(w for _, w in values)
        if total:
            series[(archetype, category)][day] = math.fsum(s*w for s,w in values)/total
    output = []
    for (archetype, category), days in sorted(series.items()):
        scores = list(days.values())
        streak = longest = 0
        previous = None
        for day, score in sorted(days.items()):
            if score >= threshold:
                streak = streak + 1 if previous and (day-previous).days == 1 else 1
                longest = max(longest, streak)
            else:
                streak = 0
            previous = day
        first, last = (start, end) if start is not None else (min(days), max(days))
        span = (last-first).days+1
        quantiles = statistics.quantiles(scores, n=4, method='inclusive') if len(scores)>1 else scores*3
        output.append(dict(archetype=archetype, category=category,
            start=str(first), end=str(last), quartiles=quantiles, observed_days=len(days),
            missing_days=span-len(days), mean=statistics.mean(scores),
            variance=statistics.pvariance(scores),
            favorable_fraction=sum(s>=threshold for s in scores)/len(scores),
            unfavorable_fraction=sum(s<=-threshold for s in scores)/len(scores),
            longest_favorable_streak=longest))
    return output

if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        print(json.dumps(analyze(csv.DictReader(f)), indent=2, allow_nan=False))
