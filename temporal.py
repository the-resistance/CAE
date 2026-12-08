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

def analyze(rows, threshold=0.25):
    if not math.isfinite(threshold) or not 0 < threshold <= 1:
        raise ValueError("threshold must be in (0,1]")
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        day = date.fromisoformat(row["date"])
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
        span = (max(days)-min(days)).days+1
        output.append(dict(archetype=archetype, category=category,
            start=str(min(days)), end=str(max(days)), observed_days=len(days),
            missing_days=span-len(days), mean=statistics.mean(scores),
            variance=statistics.pvariance(scores),
            favorable_fraction=sum(s>=threshold for s in scores)/len(scores),
            unfavorable_fraction=sum(s<=-threshold for s in scores)/len(scores),
            longest_favorable_streak=longest))
    return output

if __name__ == "__main__":
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        print(json.dumps(analyze(csv.DictReader(f)), indent=2, allow_nan=False))
