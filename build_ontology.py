"""
build_ontology.py
-----------------
Builds the career guidance ontology (OWL 2) from knowledge_base.py and saves
it as career.owl. The file opens in Protégé.

What it contains
  TBox  - classes, object/data properties, property characteristics
          (transitive, functional, inverse), disjointness, defined classes
  ABox  - individuals: careers, skills, qualifications, certifications,
          fields of study, domains
  Rules - SWRL rules R1-R4, run by the Pellet reasoner

Run:  python build_ontology.py
"""
import os
from owlready2 import (
    get_ontology, Thing, ObjectProperty, DataProperty, FunctionalProperty,
    TransitiveProperty, AllDisjoint, Imp, default_world,
)
import knowledge_base as kb

IRI = "http://www.semanticweb.org/krr/career-guidance.owl#"
HERE = os.path.dirname(os.path.abspath(__file__))
OWL_PATH = os.path.join(HERE, "career.owl")

# The SWRL rules, kept here so the app and report can display them.
SWRL_RULES = {
    "R1": ("Skill Generalization",
           "Student(?s), hasSkill(?s, ?x), specializationOf(?x, ?y) -> hasSkill(?s, ?y)",
           "If a student knows a specialised skill, they also know the broader skill "
           "(e.g. PyTorch -> Deep Learning -> Machine Learning)."),
    "R2": ("Certification Evidence",
           "Student(?s), holdsCertification(?s, ?c), certifiesSkill(?c, ?k) -> hasSkill(?s, ?k)",
           "A certification the student holds counts as evidence of the skills it certifies."),
    "R3": ("Interest Alignment",
           "Student(?s), interestedIn(?s, ?d), Career(?c), belongsToDomain(?c, ?d) -> interestAlignedWith(?s, ?c)",
           "A career is interest-aligned if it belongs to a domain the student is interested in."),
    "R4": ("Qualification Eligibility",
           "Student(?s), hasQualification(?s, ?q), inField(?q, ?f), Career(?c), acceptsField(?c, ?f), "
           "degreeLevel(?q, ?l), minDegreeLevel(?c, ?m), greaterThanOrEqual(?l, ?m) -> qualifiesFor(?s, ?c)",
           "A student qualifies for a career if they hold a qualification in an accepted field "
           "at or above the minimum degree level."),
}


def build():
    onto = get_ontology(IRI)

    with onto:
        # ------------------------------------------------------------------
        # Classes
        # ------------------------------------------------------------------
        class Person(Thing): pass
        class Student(Person): pass
        class Career(Thing): pass
        class Skill(Thing): pass
        class TechnicalSkill(Skill): pass
        class SoftSkill(Skill): pass
        class Qualification(Thing): pass
        class FieldOfStudy(Thing): pass
        class Certification(Thing): pass
        class CareerDomain(Thing): pass

        AllDisjoint([Person, Career, Skill, Qualification, FieldOfStudy, Certification, CareerDomain])
        AllDisjoint([TechnicalSkill, SoftSkill])

        # ------------------------------------------------------------------
        # Object properties
        # ------------------------------------------------------------------
        class requiresSkill(ObjectProperty):            # core / mandatory skills
            domain = [Career]; range = [Skill]
        class prefersSkill(ObjectProperty):             # nice-to-have skills
            domain = [Career]; range = [Skill]
        class isRequiredBy(ObjectProperty):
            domain = [Skill]; range = [Career]
            inverse_property = requiresSkill
        class acceptsField(ObjectProperty):
            domain = [Career]; range = [FieldOfStudy]
        class valuesCertification(ObjectProperty):
            domain = [Career]; range = [Certification]
        class belongsToDomain(ObjectProperty, FunctionalProperty):
            domain = [Career]; range = [CareerDomain]
        class canProgressTo(ObjectProperty, TransitiveProperty):   # whole pathway
            domain = [Career]; range = [Career]
        class leadsTo(canProgressTo):                               # direct next step
            domain = [Career]; range = [Career]

        class specializationOf(ObjectProperty, TransitiveProperty):
            domain = [Skill]; range = [Skill]
        class certifiesSkill(ObjectProperty):
            domain = [Certification]; range = [Skill]
        class inField(ObjectProperty, FunctionalProperty):
            domain = [Qualification]; range = [FieldOfStudy]

        # student-side properties (asserted from user input)
        class hasSkill(ObjectProperty):
            domain = [Student]; range = [Skill]
        class hasQualification(ObjectProperty):
            domain = [Student]; range = [Qualification]
        class holdsCertification(ObjectProperty):
            domain = [Student]; range = [Certification]
        class interestedIn(ObjectProperty):
            domain = [Student]; range = [CareerDomain]

        # properties filled in by the reasoner (SWRL heads)
        class interestAlignedWith(ObjectProperty):
            domain = [Student]; range = [Career]
        class qualifiesFor(ObjectProperty):
            domain = [Student]; range = [Career]

        # ------------------------------------------------------------------
        # Data properties
        # ------------------------------------------------------------------
        class degreeLevel(DataProperty, FunctionalProperty):
            domain = [Qualification]; range = [int]
        class minDegreeLevel(DataProperty, FunctionalProperty):
            domain = [Career]; range = [int]
        class careerLevel(DataProperty, FunctionalProperty):
            domain = [Career]; range = [str]

        # ------------------------------------------------------------------
        # Defined classes (the DL reasoner classifies careers into these)
        # ------------------------------------------------------------------
        class EntryLevelCareer(Career):
            equivalent_to = [Career & careerLevel.value("Entry")]
        class SeniorLevelCareer(Career):
            equivalent_to = [Career & careerLevel.value("Senior")]
        class GraduateDegreeCareer(Career):
            equivalent_to = [Career & minDegreeLevel.value(3)]

    # ----------------------------------------------------------------------
    # Individuals (ABox)
    # ----------------------------------------------------------------------
    with onto:
        domains = {k: CareerDomain(k, label=[v]) for k, v in kb.DOMAINS.items()}
        fields = {k: FieldOfStudy(k, label=[v]) for k, v in kb.FIELDS.items()}

        skills = {}
        for k, d in kb.SKILLS.items():
            cls = TechnicalSkill if d["type"] == "TechnicalSkill" else SoftSkill
            skills[k] = cls(k, label=[d["label"]])
        for k, d in kb.SKILLS.items():
            if d["parent"]:
                skills[k].specializationOf = [skills[d["parent"]]]

        quals = {}
        for k, d in kb.QUALIFICATIONS.items():
            q = Qualification(k, label=[d["label"]])
            q.inField = fields[d["field"]]
            q.degreeLevel = d["level"]
            quals[k] = q

        certs = {}
        for k, d in kb.CERTIFICATIONS.items():
            c = Certification(k, label=[d["label"]])
            c.certifiesSkill = [skills[s] for s in d["skills"]]
            certs[k] = c

        careers = {k: Career(k, label=[d["label"]]) for k, d in kb.CAREERS.items()}
        for k, d in kb.CAREERS.items():
            c = careers[k]
            c.belongsToDomain = domains[d["domain"]]
            c.careerLevel = d["level"]
            c.minDegreeLevel = d["min_level"]
            c.requiresSkill = [skills[s] for s in d["core"]]
            c.prefersSkill = [skills[s] for s in d["optional"]]
            c.acceptsField = [fields[f] for f in d["fields"]]
            c.valuesCertification = [certs[x] for x in d["certs"]]
            c.leadsTo = [careers[n] for n in d["next"]]

        # ------------------------------------------------------------------
        # SWRL rules
        # ------------------------------------------------------------------
        for rid, (name, text, _) in SWRL_RULES.items():
            rule = Imp(label=[f"{rid}: {name}"])
            rule.set_as_rule(text)

    onto.save(file=OWL_PATH, format="rdfxml")
    return onto


if __name__ == "__main__":
    errs = kb.validate()
    if errs:
        raise SystemExit("Knowledge base errors:\n" + "\n".join(errs))
    onto = build()
    print(f"Saved {OWL_PATH}")
    print(f"  classes:     {len(list(onto.classes()))}")
    print(f"  obj props:   {len(list(onto.object_properties()))}")
    print(f"  data props:  {len(list(onto.data_properties()))}")
    print(f"  individuals: {len(list(onto.individuals()))}")
    print(f"  SWRL rules:  {len(list(onto.rules()))}")
