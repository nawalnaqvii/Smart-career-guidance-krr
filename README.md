# Smart Career Guidance System using Ontologies and Rule-Based Reasoning

KRR semester project — Group 4 (Hamdan Tariq, Nawal Fatima, Toaseen Arif)

A career guidance system that stores careers, skills, qualifications,
certifications and career pathways in an **OWL 2 ontology**, matches a student
to careers with **SWRL rules** (run by the Pellet reasoner) plus
**closed-world recommendation rules**, finds **missing skills**, and explains
every recommendation by listing the rules that fired.

---

## 1. Quick start

```bash
pip install -r requirements.txt
python build_ontology.py      # creates career.owl (already included)
streamlit run app.py          # opens the web app in your browser
python evaluate.py            # evaluation on predefined profiles -> results/
python make_diagrams.py       # regenerates diagrams/ (needs the Graphviz program)
```

**Java:** the Pellet reasoner needs Java (11 or newer). If Java is missing,
the app falls back to the Python rule engine, which applies the same rules
and gives identical results (this is tested in `evaluate.py`). In the app you
can switch engines in the sidebar. `python evaluate.py --python` runs without Java.

**Keep owlready2 at 0.47.** Newer versions ship Pellet jars that only run on
very recent Java versions.

---

## 2. Files

| File | Purpose |
|---|---|
| `knowledge_base.py` | Domain knowledge as Python dicts: 18 careers, 62 skills, 16 qualifications, 18 certifications, 7 domains |
| `build_ontology.py` | Builds `career.owl`: classes, properties, individuals, SWRL rules R1–R4 |
| `career.owl` | The ontology (RDF/XML). Opens in **Protégé** |
| `reasoner.py` | Open-world reasoning: Pellet engine + equivalent Python forward-chaining engine, plus provenance tracking |
| `recommender.py` | Closed-world rules R5–R10: coverage, gaps, classification, certification suggestions, pathways, ranking, explanations |
| `profiles.py` | 10 predefined student profiles with expert-defined expectations |
| `evaluate.py` | Evaluation metrics → `results/evaluation_report.md`, `results/results.csv` |
| `app.py` | Streamlit user interface |
| `make_diagrams.py` | Draws the ontology diagrams → `diagrams/` |

---

## 3. Ontology design

**Classes:** `Person ⊐ Student`, `Career`, `Skill ⊐ {TechnicalSkill, SoftSkill}`,
`Qualification`, `FieldOfStudy`, `Certification`, `CareerDomain` (all
pairwise disjoint; TechnicalSkill and SoftSkill are disjoint too).

**Defined classes**, classified automatically by the reasoner:
- `EntryLevelCareer ≡ Career ⊓ ∃careerLevel.{"Entry"}`
- `SeniorLevelCareer ≡ Career ⊓ ∃careerLevel.{"Senior"}`
- `GraduateDegreeCareer ≡ Career ⊓ ∃minDegreeLevel.{3}`

**Object properties**

| Property | Domain → Range | Characteristics |
|---|---|---|
| requiresSkill / prefersSkill | Career → Skill | `isRequiredBy` is the inverse of requiresSkill |
| acceptsField | Career → FieldOfStudy | |
| valuesCertification | Career → Certification | |
| belongsToDomain | Career → CareerDomain | functional |
| leadsTo ⊑ canProgressTo | Career → Career | canProgressTo is **transitive** (career pathway) |
| specializationOf | Skill → Skill | **transitive** (PyTorch → Deep Learning → Machine Learning) |
| certifiesSkill | Certification → Skill | |
| inField | Qualification → FieldOfStudy | functional |
| hasSkill, hasQualification, holdsCertification, interestedIn | Student → … | asserted from user input |
| qualifiesFor, interestAlignedWith | Student → Career | **inferred** by SWRL |

**Data properties:** `degreeLevel` (1 Intermediate, 2 Bachelor, 3 Master, 4 PhD),
`minDegreeLevel`, `careerLevel`.

See `diagrams/ontology_schema.png`, `diagrams/inference_example.png` and
`diagrams/skill_hierarchy.png`.

---

## 4. Rules

### Open-world rules (SWRL, stored in the ontology, executed by Pellet)

| ID | Rule |
|---|---|
| R1 Skill Generalization | `Student(?s) ∧ hasSkill(?s,?x) ∧ specializationOf(?x,?y) → hasSkill(?s,?y)` |
| R2 Certification Evidence | `Student(?s) ∧ holdsCertification(?s,?c) ∧ certifiesSkill(?c,?k) → hasSkill(?s,?k)` |
| R3 Interest Alignment | `Student(?s) ∧ interestedIn(?s,?d) ∧ Career(?c) ∧ belongsToDomain(?c,?d) → interestAlignedWith(?s,?c)` |
| R4 Qualification Eligibility | `Student(?s) ∧ hasQualification(?s,?q) ∧ inField(?q,?f) ∧ Career(?c) ∧ acceptsField(?c,?f) ∧ degreeLevel(?q,?l) ∧ minDegreeLevel(?c,?m) ∧ swrlb:greaterThanOrEqual(?l,?m) → qualifiesFor(?s,?c)` |

### Closed-world rules (recommender.py)

OWL uses the **Open World Assumption**: if the ontology does not say a
student knows SQL, the reasoner treats it as *unknown*, not *false*. SWRL
also has no negation-as-failure or counting. "Identify missing skills" and
"what percentage of the required skills do you have" need closed-world
reasoning, so the second layer treats the inferred facts as complete for the
student:

| ID | Rule |
|---|---|
| R5 Skill Coverage | core coverage = matched core skills / required core skills (same for preferred skills) |
| R6 Skill Gap | missing = requiresSkill(career) − hasSkill(student) |
| R7 Match Classification | **Strong**: eligible ∧ core ≥ 75% · **Good**: eligible ∧ core ≥ 50% · **Growth Option**: (eligible ∧ interest ∧ core ≥ 25%) ∨ (¬eligible ∧ core ≥ 75%) · otherwise **Not Suitable** |
| R8 Certification Suggestion | suggest certifications not yet held that certify a missing skill (or a specialization of it) |
| R9 Career Pathway | follow `leadsTo` transitively (`canProgressTo`) |
| R10 Ranking | eligible careers first, then score = 100 × (0.60·core + 0.15·preferred + 0.20·interest + 0.05·holds a valued certification) |

Every recommendation lists the rules that fired, e.g.

```
[R4] Eligible: BS Artificial Intelligence is in an accepted field (...).
[R3] Matches your interest in Data & Artificial Intelligence.
[R5] You have 3/5 core skills (60%) and 2/4 preferred skills.
[R1] Machine Learning was inferred: specializationOf chain PyTorch → Deep Learning → Machine Learning.
[R6] Missing core skills: Data Analysis, SQL.
[R8] IBM Data Science Professional Certificate would cover: Data Analysis, SQL.
[R7] Classified as Good Match: eligible and core coverage >= 50%.
[R9] Can progress to: Machine Learning Engineer → AI Research Scientist → ...
```

---

## 5. Evaluation

`evaluate.py` runs 10 predefined student profiles (`profiles.py`). For each one,
the expected outcomes were written by the group acting as career experts:
relevant careers, careers that must **not** be shown as Strong or Good Match
(e.g. a Master's-level research role for a Bachelor's student), and the expected skill gaps for one
target career.

| Metric | Result |
|---|---|
| Hit@1 (top recommendation is relevant) | 100% |
| Precision@3 | 86.7% |
| Recall@3 | 96.7% |
| Expert constraint satisfaction | 100% |
| Skill-gap detection (mean Jaccard) | 100% |
| Pellet vs Python engine agreement | 100% |

The full table, with explanations for each profile's top recommendation, is in
`results/evaluation_report.md`.

**Where it falls short.** Precision@3 is below 100% because the third slot
sometimes holds a reasonable but unrequested option (e.g. Cloud Solutions
Architect for a cybersecurity student, or BI Analyst for a maths graduate).
Gap detection is perfect partly because the expert gaps and the ontology were
written by the same group. A real evaluation would use profiles and judgements
from independent career counsellors.

**Design iteration.** The first version ranked by tier first (Strong before
Good). Evaluation showed this let careers outside a student's interests
outrank interest-aligned ones (Penetration Tester ranked #2 for a cloud student).
Ranking purely by score then pushed a Master's-only role above eligible ones.
The final R10 ranks eligible careers first, then by score.

---

## 6. Extending the knowledge base

Add a career, skill or certification in `knowledge_base.py`, then run
`python build_ontology.py` again. `python knowledge_base.py` checks that every
reference is valid.

## 7. Limitations / future work

- Skill levels (beginner/advanced) are not modelled; a skill is known or not.
- Weights and thresholds in R7/R10 were set by hand.
- The knowledge base is hand-curated (18 careers); it could be linked to ESCO or O*NET.
- SPARQL queries could be added for ad-hoc questions over the knowledge graph.
