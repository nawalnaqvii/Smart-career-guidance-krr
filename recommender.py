"""
recommender.py
--------------
Closed-world recommendation rules (R5-R10) applied on top of the facts that
the reasoner inferred with R1-R4.

Why a second layer? OWL reasons under the Open World Assumption: it cannot
conclude that a student *lacks* a skill, and SWRL has no counting or negation.
But "identify missing skills" and "what fraction of the required skills do
you have" need closed-world reasoning. So the facts from the ontology are taken
as complete for this student, and these rules are applied:

  R5  Skill Coverage     core / optional coverage = matched / required
  R6  Skill Gap          missing = requiresSkill(career) - hasSkill(student)
  R7  Match Classification
        Strong Match : qualifiesFor AND core coverage >= 0.75
        Good Match   : qualifiesFor AND core coverage >= 0.50
        Growth Option: (qualifiesFor AND interestAlignedWith AND core >= 0.25)
                       OR (NOT qualifiesFor AND core coverage >= 0.75)
        otherwise    : Not Suitable
  R8  Certification Suggestion  suggest certificates (not held) that certify a
                                missing skill or a specialization of it
  R9  Career Pathway     next roles via leadsTo / canProgressTo (transitive)
  R10 Ranking            eligible careers first, then by score =
                         100 x (0.60 core + 0.15 optional + 0.20 interest
                                + 0.05 holds a certification the career values)

Each recommendation carries the list of rules that fired, so the result is
explainable.
"""
from dataclasses import dataclass, field

from reasoner import StudentProfile, InferenceResult, get_index, infer

TIERS = ["Strong Match", "Good Match", "Growth Option", "Not Suitable"]
LEVELS = {1: "Intermediate", 2: "Bachelor's", 3: "Master's", 4: "PhD"}

RULES_DOC = {
    "R1": "Skill Generalization (SWRL): a specialised skill implies its broader skill.",
    "R2": "Certification Evidence (SWRL): a held certification implies the skills it certifies.",
    "R3": "Interest Alignment (SWRL): a career in a domain you are interested in is interest-aligned.",
    "R4": "Qualification Eligibility (SWRL): an accepted field at or above the minimum degree level makes you eligible.",
    "R5": "Skill Coverage: fraction of the career's core and preferred skills you have.",
    "R6": "Skill Gap: required skills you do not have yet.",
    "R7": "Match Classification: Strong / Good / Growth Option / Not Suitable from eligibility, coverage and interest.",
    "R8": "Certification Suggestion: certificates that would close your skill gaps.",
    "R9": "Career Pathway: roles this career leads to (transitive canProgressTo).",
    "R10": "Ranking: eligible careers first, then score = 60% core coverage + 15% preferred + 20% interest + 5% relevant certification.",
}


@dataclass
class Recommendation:
    career: str
    label: str
    tier: str
    score: float
    core_coverage: float
    optional_coverage: float
    qualified: bool
    interest_aligned: bool
    matched_core: list
    missing_core: list
    matched_optional: list
    missing_optional: list
    suggested_certs: list            # [(cert_id, [skills it closes])]
    pathway: list
    explanation: list = field(default_factory=list)   # [(rule_id, text)]


def _ancestors(skill, idx):
    """skill plus every broader skill above it."""
    out, stack = {skill}, [skill]
    while stack:
        for p in idx.skill_parent.get(stack.pop(), []):
            if p not in out:
                out.add(p); stack.append(p)
    return out


def _classify(qualified, interest, core_cov):
    if qualified and core_cov >= 0.75:
        return "Strong Match", "eligible and core coverage >= 75%"
    if qualified and core_cov >= 0.50:
        return "Good Match", "eligible and core coverage >= 50%"
    if qualified and interest and core_cov >= 0.25:
        return "Growth Option", "eligible, interest-aligned, core coverage >= 25%"
    if not qualified and core_cov >= 0.75:
        return "Growth Option", "skills fit well (>= 75%) but the qualification requirement is not met"
    return "Not Suitable", "does not meet the eligibility/coverage thresholds"


def evaluate_career(career, profile: StudentProfile, facts: InferenceResult, idx=None) -> Recommendation:
    idx = idx or get_index()
    c = idx.careers[career]
    L = idx.label
    S = facts.skills
    exp = []

    # R4 qualification
    qualified = career in facts.qualifies_for
    if qualified:
        q_ok = [q for q in profile.qualifications
                if q in idx.qual_info and idx.qual_info[q]["field"] in c["fields"]
                and idx.qual_info[q]["level"] >= c["min_level"]]
        exp.append(("R4", f"Eligible: {', '.join(L(q) for q in q_ok)} is in an accepted field "
                          f"({', '.join(L(f) for f in c['fields'])})."))
    else:
        levels = [idx.qual_info[q]["level"] for q in profile.qualifications if q in idx.qual_info]
        in_field = [q for q in profile.qualifications
                    if q in idx.qual_info and idx.qual_info[q]["field"] in c["fields"]]
        if not profile.qualifications:
            why = "no qualification entered"
        elif not in_field:
            why = f"none of your qualifications is in an accepted field ({', '.join(L(f) for f in c['fields'])})"
        else:
            why = f"requires a {LEVELS[c['min_level']]} degree or above; your highest relevant " \
                  f"qualification is {LEVELS[max(idx.qual_info[q]['level'] for q in in_field)]}"
        exp.append(("R4", f"Not eligible: {why}."))

    # R3 interest
    interest = career in facts.interest_aligned
    if interest:
        exp.append(("R3", f"Matches your interest in {L(c['domain'])}."))

    # R5 coverage (+ R1/R2 provenance for inferred skills)
    matched_core = [s for s in c["core"] if s in S]
    missing_core = [s for s in c["core"] if s not in S]
    matched_opt = [s for s in c["optional"] if s in S]
    missing_opt = [s for s in c["optional"] if s not in S]
    core_cov = len(matched_core) / len(c["core"]) if c["core"] else 1.0
    opt_cov = len(matched_opt) / len(c["optional"]) if c["optional"] else 0.0
    exp.append(("R5", f"You have {len(matched_core)}/{len(c['core'])} core skills "
                      f"({core_cov:.0%}) and {len(matched_opt)}/{len(c['optional'])} preferred skills."))
    for s in matched_core + matched_opt:
        if s in facts.provenance:
            rule, why = facts.provenance[s]
            exp.append((rule, f"{L(s)} was inferred: {why}."))

    # R6 gaps
    if missing_core:
        exp.append(("R6", "Missing core skills: " + ", ".join(L(s) for s in missing_core) + "."))

    # R8 certificate suggestions
    suggestions = []
    if missing_core:
        for cert, cert_sk in idx.cert_skills.items():
            if cert in profile.certifications:
                continue
            closes = set()
            for cs in cert_sk:
                closes |= _ancestors(cs, idx)
            hit = [m for m in missing_core if m in closes]
            if hit:
                suggestions.append((cert, hit))
        # prefer certificates valued by this career, then those closing more gaps
        suggestions.sort(key=lambda x: (x[0] not in c["certs"], -len(x[1]), L(x[0])))
        suggestions = suggestions[:3]
        for cert, hit in suggestions:
            exp.append(("R8", f"{L(cert)} would cover: {', '.join(L(h) for h in hit)}."))

    # R7 tier
    tier, reason = _classify(qualified, interest, core_cov)
    exp.append(("R7", f"Classified as {tier}: {reason}."))

    # R9 pathway
    path = idx.pathway(career)
    if path and tier != "Not Suitable":
        exp.append(("R9", "Can progress to: " + " → ".join(L(p) for p in path[:4]) + "."))

    # R10 score
    holds_valued = any(x in profile.certifications for x in c["certs"])
    score = 100 * (0.60 * core_cov + 0.15 * opt_cov + 0.20 * interest + 0.05 * holds_valued)

    return Recommendation(
        career=career, label=c["label"], tier=tier, score=round(score, 1),
        core_coverage=core_cov, optional_coverage=opt_cov,
        qualified=qualified, interest_aligned=interest,
        matched_core=matched_core, missing_core=missing_core,
        matched_optional=matched_opt, missing_optional=missing_opt,
        suggested_certs=suggestions, pathway=path, explanation=exp,
    )


def recommend(profile: StudentProfile, engine="pellet", include_unsuitable=False):
    """Run reasoning + recommendation rules. Returns (facts, ranked recommendations)."""
    idx = get_index()
    facts = infer(profile, engine)
    recs = [evaluate_career(c, profile, facts, idx) for c in idx.careers]
    if not include_unsuitable:
        recs = [r for r in recs if r.tier != "Not Suitable"]
    # R10: careers the student is eligible for come first, then by weighted score.
    # (Design note: v1 sorted by tier first, which let careers outside the
    #  student's interests outrank interest-aligned ones — see README.)
    recs.sort(key=lambda r: (not r.qualified, -r.score, TIERS.index(r.tier), r.label))
    return facts, recs


if __name__ == "__main__":
    demo = StudentProfile(
        name="Demo",
        qualifications=["BS_ArtificialIntelligence"],
        skills=["Python", "PyTorch", "Statistics", "LinearAlgebra", "Git", "Communication"],
        certifications=[],
        interests=["DataAndAI"],
    )
    facts, recs = recommend(demo)
    print(f"Engine: {facts.engine} ({facts.seconds:.2f}s) {facts.note}")
    print("Inferred skills:", sorted(facts.skills - set(demo.skills)))
    for r in recs[:5]:
        print(f"\n{r.label:30s} {r.tier:14s} score {r.score}")
        for rule, text in r.explanation:
            print(f"   [{rule}] {text}")
