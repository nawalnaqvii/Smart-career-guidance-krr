"""
evaluate.py
-----------
Evaluates the recommendations against the expert-defined judgements in
profiles.py and writes results/evaluation_report.md and results/results.csv.

Metrics
  Hit@1          the top recommendation is one the expert considers relevant
  Precision@3    share of the top-3 recommendations that are relevant
  Recall@3       share of relevant careers found in the top 3
                 (denominator = min(3, number of relevant careers))
  Constraint     no "must_not_match" career is shown as Strong/Good Match
  Gap accuracy   Jaccard similarity between the system's missing core skills
                 and the expert's expected gaps for the target career
  Engine agreement  Pellet (OWL+SWRL) and the Python rule engine infer
                 identical facts

Run:  python evaluate.py            (uses Pellet, falls back to Python)
      python evaluate.py --python   (Python engine only, no Java needed)
"""
import csv
import os
import sys

from profiles import PROFILES
from reasoner import get_index, infer_python, infer_pellet
from recommender import recommend, evaluate_career

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")


def jaccard(a, b):
    a, b = set(a), set(b)
    return 1.0 if not a and not b else len(a & b) / len(a | b)


def main():
    use_pellet = "--python" not in sys.argv
    engine = "pellet" if use_pellet else "python"
    idx = get_index()
    L = idx.label
    rows, details = [], []

    for case in PROFILES:
        p = case["profile"]
        facts, recs = recommend(p, engine=engine)
        top = [r.career for r in recs]
        top3 = top[:3]
        relevant = set(case["relevant"])

        if relevant:
            hit1 = 1.0 if top and top[0] in relevant else 0.0
            p3 = len([c for c in top3 if c in relevant]) / max(len(top3), 1) if top3 else 0.0
            r3 = len([c for c in top3 if c in relevant]) / min(3, len(relevant))
        else:   # expert says "nothing fits yet": correct if no Strong/Good match
            ok = not any(r.tier in ("Strong Match", "Good Match") for r in recs)
            hit1 = p3 = r3 = 1.0 if ok else 0.0

        strong_good = {r.career for r in recs if r.tier in ("Strong Match", "Good Match")}
        violations = sorted(set(case["must_not_match"]) & strong_good)

        target = evaluate_career(case["gap_target"], p, facts, idx)
        gap_acc = jaccard(target.missing_core, case["expected_gaps"])

        agree = None
        if use_pellet and facts.engine == "pellet":
            py = infer_python(p, idx)
            agree = (py.skills == facts.skills and py.qualifies_for == facts.qualifies_for
                     and py.interest_aligned == facts.interest_aligned)

        rows.append({
            "profile": p.name, "engine": facts.engine,
            "top3": "; ".join(f"{L(r.career)} ({r.tier}, {r.score})" for r in recs[:3]) or "(none)",
            "hit@1": hit1, "precision@3": round(p3, 3), "recall@3": round(r3, 3),
            "constraint_ok": not violations, "violations": "; ".join(L(v) for v in violations),
            "gap_target": L(case["gap_target"]),
            "system_gaps": "; ".join(L(s) for s in target.missing_core),
            "expert_gaps": "; ".join(L(s) for s in case["expected_gaps"]),
            "gap_jaccard": round(gap_acc, 3),
            "engines_agree": "" if agree is None else agree,
        })
        details.append((p, case, recs, facts))
        print(f"{p.name:42s} hit@1={hit1:.0f} P@3={p3:.2f} R@3={r3:.2f} "
              f"constraints={'OK' if not violations else 'FAIL'} gaps={gap_acc:.2f}"
              + ("" if agree is None else f" agree={agree}"))

    n = len(rows)
    summary = {
        "Hit@1": sum(r["hit@1"] for r in rows) / n,
        "Precision@3": sum(r["precision@3"] for r in rows) / n,
        "Recall@3": sum(r["recall@3"] for r in rows) / n,
        "Constraint satisfaction": sum(r["constraint_ok"] for r in rows) / n,
        "Gap detection (mean Jaccard)": sum(r["gap_jaccard"] for r in rows) / n,
    }
    agrees = [r["engines_agree"] for r in rows if r["engines_agree"] != ""]
    if agrees:
        summary["Pellet vs Python agreement"] = sum(agrees) / len(agrees)

    print("\nSummary")
    for k, v in summary.items():
        print(f"  {k:32s} {v:.1%}")

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "results.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    with open(os.path.join(OUT, "evaluation_report.md"), "w", encoding="utf-8") as f:
        f.write("# Evaluation report — Smart Career Guidance System\n\n")
        f.write(f"Reasoning engine: **{rows[0]['engine']}**  ·  Profiles: **{n}**\n\n")
        f.write("## Summary\n\n| Metric | Value |\n|---|---|\n")
        for k, v in summary.items():
            f.write(f"| {k} | {v:.1%} |\n")
        f.write("\n## Per-profile results\n\n")
        f.write("| Profile | Top 3 recommendations | Hit@1 | P@3 | R@3 | Constraints | Gap target | System gaps | Expert gaps | Gap Jaccard |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            cons = "OK" if r["constraint_ok"] else "FAIL: " + r["violations"]
            f.write(f"| {r['profile']} | {r['top3']} | {r['hit@1']:.0f} | {r['precision@3']:.2f} | "
                    f"{r['recall@3']:.2f} | {cons} | {r['gap_target']} | {r['system_gaps'] or '—'} | "
                    f"{r['expert_gaps']} | {r['gap_jaccard']:.2f} |\n")
        f.write("\n## Explanations for each profile's top recommendation\n")
        for p, case, recs, facts in details:
            f.write(f"\n### {p.name}\n\n")
            inferred = sorted(L(s) for s in facts.skills - set(p.skills))
            f.write(f"- Inferred skills: {', '.join(inferred) or 'none'}\n")
            if not recs:
                f.write("- No career reached the recommendation thresholds.\n")
                continue
            r = recs[0]
            f.write(f"- **{r.label}** — {r.tier}, score {r.score}\n")
            for rule, text in r.explanation:
                f.write(f"  - `{rule}` {text}\n")
    print(f"\nWrote {os.path.join(OUT, 'evaluation_report.md')} and results.csv")


if __name__ == "__main__":
    main()
