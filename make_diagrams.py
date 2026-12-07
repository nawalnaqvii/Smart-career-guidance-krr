"""
make_diagrams.py
----------------
Draws the ontology diagrams into diagrams/ (PNG + SVG):

  1. ontology_schema    - TBox: classes, subclass links, object & data properties
  2. inference_example  - ABox for one student: asserted facts (solid) vs facts
                          inferred by the SWRL rules (dashed, labelled with rule)
  3. skill_hierarchy    - the specializationOf hierarchy used by rule R1

Needs Graphviz:  pip install graphviz  +  the Graphviz program
(Windows: winget install graphviz, macOS: brew install graphviz,
 Ubuntu: sudo apt install graphviz)
"""
import os
import graphviz

from reasoner import get_index, StudentProfile, infer
from recommender import recommend

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagrams")

C_CLASS = "#E8F0FE"; C_STUDENT = "#FDE7D9"; C_CAREER = "#DFF3E4"
C_SKILL = "#FFF4CC"; C_QUAL = "#EDE3F7"; C_CERT = "#FCE4EC"; C_DOMAIN = "#E0F2F1"
FONT = "Helvetica"


def save(g, name):
    os.makedirs(OUT, exist_ok=True)
    for fmt in ("png", "svg"):
        g.render(os.path.join(OUT, name), format=fmt, cleanup=True)
    print("wrote", os.path.join(OUT, name + ".png/.svg"))


def schema():
    g = graphviz.Digraph("schema", graph_attr={
        "rankdir": "LR", "fontname": FONT, "fontsize": "20", "labelloc": "t", "pad": "0.4",
        "nodesep": "0.5", "ranksep": "1.1", "dpi": "160",
        "label": "Career Guidance Ontology — schema (TBox)"})
    g.attr("node", shape="box", style="rounded,filled", fontname=FONT, fontsize="12", color="#555555")
    g.attr("edge", fontname=FONT, fontsize="10", color="#444444")

    def cls(n, fill, attrs=""):
        lab = f"<<b>{n}</b>{'<br/><font point-size=\"9\">' + attrs + '</font>' if attrs else ''}>"
        g.node(n, lab, fillcolor=fill)

    cls("Person", C_CLASS); cls("Student", C_STUDENT)
    cls("Career", C_CAREER, "careerLevel : string<br/>minDegreeLevel : int")
    cls("EntryLevelCareer", C_CAREER, "≡ Career ⊓ careerLevel = 'Entry'")
    cls("SeniorLevelCareer", C_CAREER, "≡ Career ⊓ careerLevel = 'Senior'")
    cls("GraduateDegreeCareer", C_CAREER, "≡ Career ⊓ minDegreeLevel = 3")
    cls("Skill", C_SKILL); cls("TechnicalSkill", C_SKILL); cls("SoftSkill", C_SKILL)
    cls("Qualification", C_QUAL, "degreeLevel : int")
    cls("FieldOfStudy", C_QUAL); cls("Certification", C_CERT); cls("CareerDomain", C_DOMAIN)

    sub = dict(arrowhead="empty", style="dashed", color="#888888", label="subClassOf", fontcolor="#888888")
    for a, b in [("Student", "Person"), ("TechnicalSkill", "Skill"), ("SoftSkill", "Skill"),
                 ("EntryLevelCareer", "Career"), ("SeniorLevelCareer", "Career"),
                 ("GraduateDegreeCareer", "Career")]:
        g.edge(a, b, **sub)

    rel = [
        ("Career", "Skill", "requiresSkill / prefersSkill"),
        ("Career", "FieldOfStudy", "acceptsField"),
        ("Career", "Certification", "valuesCertification"),
        ("Career", "CareerDomain", "belongsToDomain (functional)"),
        ("Career", "Career", "leadsTo ⊑ canProgressTo (transitive)"),
        ("Skill", "Skill", "specializationOf (transitive)"),
        ("Certification", "Skill", "certifiesSkill"),
        ("Qualification", "FieldOfStudy", "inField (functional)"),
        ("Student", "Skill", "hasSkill"),
        ("Student", "Qualification", "hasQualification"),
        ("Student", "Certification", "holdsCertification"),
        ("Student", "CareerDomain", "interestedIn"),
    ]
    for a, b, l in rel:
        g.edge(a, b, label=l)
    inf = dict(style="bold", color="#C0392B", fontcolor="#C0392B")
    g.edge("Student", "Career", label="qualifiesFor  [R4]", **inf)
    g.edge("Student", "Career", label="interestAlignedWith  [R3]", **inf)
    g.edge("Skill", "Career", label="isRequiredBy (inverse)", style="dotted")

    with g.subgraph(name="cluster_legend") as lg:
        lg.attr(label="Legend", fontsize="11", style="rounded", color="#bbbbbb")
        lg.node("l1", "black arrow = asserted property", shape="plaintext", style="solid")
        lg.node("l2", "red bold arrow = inferred by SWRL rule", shape="plaintext", style="solid", fontcolor="#C0392B")
    save(g, "ontology_schema")


def inference_example():
    idx = get_index()
    L = idx.label
    p = StudentProfile(
        name="Ayesha", qualifications=["BS_ArtificialIntelligence"],
        skills=["Python", "PyTorch", "Statistics"], interests=["DataAndAI"],
        certifications=["Microsoft_PL300"])
    facts = infer(p, "pellet")
    _, recs = recommend(p, engine="python")
    target = "DataScientist"

    g = graphviz.Digraph("inference", graph_attr={
        "rankdir": "LR", "fontname": FONT, "fontsize": "18", "labelloc": "t", "pad": "0.4",
        "dpi": "160", "nodesep": "0.35", "ranksep": "1.0",
        "label": f"Reasoning example — student '{p.name}'\n"
                 f"solid = asserted fact, red dashed = inferred by reasoner ({facts.engine})"})
    g.attr("node", shape="box", style="rounded,filled", fontname=FONT, fontsize="11", color="#555555")
    g.attr("edge", fontname=FONT, fontsize="9")
    inf = dict(style="dashed", color="#C0392B", fontcolor="#C0392B")

    g.node("S", f"Student\n{p.name}", fillcolor=C_STUDENT, shape="ellipse")
    for q in p.qualifications:
        g.node(q, L(q), fillcolor=C_QUAL); g.edge("S", q, label="hasQualification")
        f = idx.qual_info[q]["field"]
        g.node(f, L(f), fillcolor=C_QUAL); g.edge(q, f, label="inField")
    for d in p.interests:
        g.node(d, L(d), fillcolor=C_DOMAIN); g.edge("S", d, label="interestedIn")
    for c in p.certifications:
        g.node(c, L(c), fillcolor=C_CERT); g.edge("S", c, label="holdsCertification")
    for s in sorted(facts.skills):
        g.node(s, L(s), fillcolor=C_SKILL)
        if s in p.skills:
            g.edge("S", s, label="hasSkill")
        else:
            rule = facts.provenance.get(s, ("?", ""))[0]
            g.edge("S", s, label=f"hasSkill [{rule}]", **inf)
    for s in sorted(facts.skills):
        for par in idx.skill_parent.get(s, []):
            if par in facts.skills:
                g.edge(s, par, label="specializationOf", color="#999999", fontcolor="#777777")
    for c in p.certifications:
        for s in idx.cert_skills[c]:
            g.edge(c, s, label="certifiesSkill", color="#999999", fontcolor="#777777")

    car = idx.careers[target]
    g.node(target, f"Career\n{car['label']}", fillcolor=C_CAREER, shape="ellipse")
    g.edge(target, car["domain"], label="belongsToDomain", color="#999999")
    g.edge(target, idx.qual_info[p.qualifications[0]]["field"], label="acceptsField", color="#999999")
    for s in car["core"]:
        if s not in facts.skills:
            g.node(s, L(s) + "\n(missing — R6)", fillcolor="#FFFFFF", color="#C0392B", style="rounded,dashed")
        g.edge(target, s, label="requiresSkill", color="#2E7D32", fontcolor="#2E7D32")
    if target in facts.qualifies_for:
        g.edge("S", target, label="qualifiesFor [R4]", penwidth="2", **inf)
    if target in facts.interest_aligned:
        g.edge("S", target, label="interestAlignedWith [R3]", penwidth="2", **inf)
    r = next(x for x in recs if x.career == target)
    g.node("verdict", f"R7: {r.tier}\ncore coverage {r.core_coverage:.0%}, score {r.score}",
           shape="note", fillcolor="#FFFFFF")
    g.edge(target, "verdict", style="dotted", arrowhead="none")
    save(g, "inference_example")


def skill_hierarchy():
    idx = get_index()
    g = graphviz.Digraph("skills", graph_attr={
        "rankdir": "BT", "fontname": FONT, "fontsize": "18", "labelloc": "t", "dpi": "140",
        "label": "Skill hierarchy (specializationOf, transitive) — used by rule R1", "ranksep": "0.6"})
    g.attr("node", shape="box", style="rounded,filled", fontname=FONT, fontsize="10",
           fillcolor=C_SKILL, color="#888888")
    g.attr("edge", arrowhead="empty", color="#777777")
    has_link = {s for s, ps in idx.skill_parent.items() if ps} | {p for ps in idx.skill_parent.values() for p in ps}
    for s in sorted(has_link):
        fill = "#F3E5F5" if s in idx.soft_skills else C_SKILL
        g.node(s, idx.label(s), fillcolor=fill)
    for s, ps in idx.skill_parent.items():
        for p in ps:
            g.edge(s, p)
    save(g, "skill_hierarchy")


if __name__ == "__main__":
    schema()
    inference_example()
    skill_hierarchy()
