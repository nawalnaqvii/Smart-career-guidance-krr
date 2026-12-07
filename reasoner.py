"""
reasoner.py
-----------
Open-world reasoning over the ontology (rules R1-R4).

Two interchangeable engines produce the same inferred facts:

  * "pellet": loads career.owl into a fresh owlready2 World, adds the student
    as an OWL individual, and runs the Pellet DL reasoner, which executes the
    SWRL rules stored in the ontology. Needs Java.
  * "python": a forward-chaining engine that applies the same four rules
    to the ontology's facts until nothing new can be derived (fixpoint).
    Used automatically if Java/Pellet is unavailable, and in evaluation to
    cross-check Pellet.

Both return an InferenceResult, which also records provenance (why each
inferred skill was derived) so the system can explain itself.
"""
import os
import time
from dataclasses import dataclass, field
from functools import lru_cache

from owlready2 import World, sync_reasoner_pellet

HERE = os.path.dirname(os.path.abspath(__file__))
OWL_PATH = os.path.join(HERE, "career.owl")


# --------------------------------------------------------------------------
# Data structures
# --------------------------------------------------------------------------
@dataclass
class StudentProfile:
    name: str
    qualifications: list = field(default_factory=list)   # e.g. ["BS_ArtificialIntelligence"]
    skills: list = field(default_factory=list)           # e.g. ["Python", "PyTorch"]
    certifications: list = field(default_factory=list)   # e.g. ["CompTIA_SecurityPlus"]
    interests: list = field(default_factory=list)        # domain ids, e.g. ["DataAndAI"]


@dataclass
class InferenceResult:
    engine: str
    skills: set                  # asserted + inferred skills
    qualifies_for: set           # careers (R4)
    interest_aligned: set        # careers (R3)
    provenance: dict             # skill -> explanation string (for inferred skills)
    seconds: float = 0.0
    note: str = ""


# --------------------------------------------------------------------------
# Read-only index over the ontology (loaded once)
# --------------------------------------------------------------------------
class OntologyIndex:
    """Reads career.owl once and exposes its facts as Python dicts."""

    def __init__(self, path=OWL_PATH):
        if not os.path.exists(path):
            raise FileNotFoundError(f"{path} not found - run `python build_ontology.py` first.")
        self.world = World()
        self.onto = self.world.get_ontology("file://" + os.path.abspath(path)).load()
        o = self.onto

        def lab(x):
            return x.label[0] if x.label else x.name

        self.labels = {i.name: lab(i) for i in o.individuals()}
        self.skills = sorted(i.name for i in o.Skill.instances())
        self.soft_skills = {i.name for i in o.SoftSkill.instances()}
        self.qualifications = sorted(i.name for i in o.Qualification.instances())
        self.certifications = sorted(i.name for i in o.Certification.instances())
        self.domains = sorted(i.name for i in o.CareerDomain.instances())
        self.fields = sorted(i.name for i in o.FieldOfStudy.instances())

        # skill -> direct parent(s)  (asserted specializationOf, not the closure)
        self.skill_parent = {}
        for s in o.Skill.instances():
            self.skill_parent[s.name] = [p.name for p in s.specializationOf]
        self.cert_skills = {c.name: [s.name for s in c.certifiesSkill] for c in o.Certification.instances()}
        self.qual_info = {q.name: {"field": q.inField.name, "level": q.degreeLevel}
                          for q in o.Qualification.instances()}

        self.careers = {}
        for c in o.Career.instances():
            self.careers[c.name] = {
                "label": lab(c),
                "domain": c.belongsToDomain.name,
                "level": c.careerLevel,
                "min_level": c.minDegreeLevel,
                "core": sorted(s.name for s in c.requiresSkill),
                "optional": sorted(s.name for s in c.prefersSkill),
                "fields": sorted(f.name for f in c.acceptsField),
                "certs": [x.name for x in c.valuesCertification],
                "next": [n.name for n in c.leadsTo],
            }

        # SWRL rule texts as stored in the ontology
        self.rules = [(r.label[0] if r.label else "rule", str(r)) for r in o.rules()]

    def label(self, name):
        return self.labels.get(name, name)

    def pathway(self, career):
        """Transitive closure of leadsTo (canProgressTo), breadth-first order."""
        seen, order, frontier = set(), [], list(self.careers[career]["next"])
        while frontier:
            nxt = frontier.pop(0)
            if nxt in seen:
                continue
            seen.add(nxt)
            order.append(nxt)
            frontier.extend(self.careers[nxt]["next"])
        return order


@lru_cache(maxsize=1)
def get_index():
    return OntologyIndex()


# --------------------------------------------------------------------------
# Provenance: explain how each inferred skill was derived (R1 / R2)
# --------------------------------------------------------------------------
def skill_provenance(profile: StudentProfile, idx: OntologyIndex):
    """Return {skill: (rule_id, explanation)} for every skill derivable from the
    profile. Asserted skills get rule_id 'asserted'."""
    L = idx.label
    prov, chain, queue = {}, {}, []
    for s in profile.skills:
        prov[s] = ("asserted", "you listed this skill")
        chain[s] = [L(s)]
        queue.append(s)
    for c in profile.certifications:
        for s in idx.cert_skills.get(c, []):
            if s not in prov:
                prov[s] = ("R2", f"certified by {L(c)}")
                chain[s] = [f"{L(c)} (certification)", L(s)]
                queue.append(s)
    # R1: walk up the specialization hierarchy, remembering the chain
    while queue:
        s = queue.pop(0)
        for parent in idx.skill_parent.get(s, []):
            if parent not in prov:
                chain[parent] = chain[s] + [L(parent)]
                prov[parent] = ("R1", "specializationOf chain " + " → ".join(chain[parent]))
                queue.append(parent)
    return prov


# --------------------------------------------------------------------------
# Engine 1: Python forward chaining (same rules R1-R4)
# --------------------------------------------------------------------------
def infer_python(profile: StudentProfile, idx: OntologyIndex = None) -> InferenceResult:
    idx = idx or get_index()
    t = time.time()

    facts_skills = set(profile.skills)
    changed = True
    while changed:                      # iterate to a fixpoint
        changed = False
        # R2: certification evidence
        for c in profile.certifications:
            for s in idx.cert_skills.get(c, []):
                if s not in facts_skills:
                    facts_skills.add(s); changed = True
        # R1: skill generalization (one step per pass; loop gives transitivity)
        for s in list(facts_skills):
            for p in idx.skill_parent.get(s, []):
                if p not in facts_skills:
                    facts_skills.add(p); changed = True

    # R3: interest alignment
    aligned = {c for c, d in idx.careers.items() if d["domain"] in set(profile.interests)}

    # R4: qualification eligibility
    qualifies = set()
    for q in profile.qualifications:
        info = idx.qual_info.get(q)
        if not info:
            continue
        for c, d in idx.careers.items():
            if info["field"] in d["fields"] and info["level"] >= d["min_level"]:
                qualifies.add(c)

    prov = {k: v for k, v in skill_provenance(profile, idx).items() if v[0] != "asserted"}
    return InferenceResult("python", facts_skills, qualifies, aligned, prov, time.time() - t)


# --------------------------------------------------------------------------
# Engine 2: Pellet (OWL DL + SWRL)
# --------------------------------------------------------------------------
def infer_pellet(profile: StudentProfile, idx: OntologyIndex = None) -> InferenceResult:
    idx = idx or get_index()
    t = time.time()
    world = World()                                   # fresh world per query
    onto = world.get_ontology("file://" + OWL_PATH).load()
    with onto:
        s = onto.Student("student_" + "".join(ch for ch in profile.name if ch.isalnum()) or "student")
        s.hasSkill = [onto[x] for x in profile.skills if onto[x] is not None]
        s.hasQualification = [onto[x] for x in profile.qualifications if onto[x] is not None]
        s.holdsCertification = [onto[x] for x in profile.certifications if onto[x] is not None]
        s.interestedIn = [onto[x] for x in profile.interests if onto[x] is not None]
    sync_reasoner_pellet(world, infer_property_values=True,
                         infer_data_property_values=True, debug=0)
    result = InferenceResult(
        engine="pellet",
        skills={x.name for x in s.hasSkill},
        qualifies_for={x.name for x in s.qualifiesFor},
        interest_aligned={x.name for x in s.interestAlignedWith},
        provenance={k: v for k, v in skill_provenance(profile, idx).items() if v[0] != "asserted"},
        seconds=time.time() - t,
    )
    world.close()
    return result


def infer(profile: StudentProfile, engine: str = "pellet") -> InferenceResult:
    """Run the chosen engine; fall back to Python if Pellet/Java fails."""
    if engine == "pellet":
        try:
            return infer_pellet(profile)
        except Exception as e:                        # Java missing, etc.
            r = infer_python(profile)
            r.note = f"Pellet unavailable ({type(e).__name__}); used the Python rule engine instead."
            return r
    return infer_python(profile)
