"""
app.py — Streamlit front end for the Smart Career Guidance System.

Run:  streamlit run app.py
"""
import os
import pandas as pd
import streamlit as st

from reasoner import StudentProfile, get_index
from recommender import recommend, RULES_DOC, TIERS
from profiles import PROFILES

HERE = os.path.dirname(os.path.abspath(__file__))
st.set_page_config(page_title="Smart Career Guidance (KRR)", page_icon="🎓", layout="wide")

idx = get_index()
L = idx.label
TIER_COLOR = {"Strong Match": "#1E8E3E", "Good Match": "#1A73E8",
              "Growth Option": "#E37400", "Not Suitable": "#888888"}

# --------------------------------------------------------------------------
# Sidebar — student input
# --------------------------------------------------------------------------
def by_label(ids):
    return sorted(ids, key=lambda x: L(x).lower())

SAMPLES = {"— Custom profile —": None} | {c["profile"].name: c["profile"] for c in PROFILES}


def load_sample():
    p = SAMPLES[st.session_state.sample]
    if p is None:
        return
    st.session_state.name = p.name.split(" (")[0]
    st.session_state.quals = list(p.qualifications)
    st.session_state.skills = list(p.skills)
    st.session_state.certs = list(p.certifications)
    st.session_state.interests = list(p.interests)


for k, v in {"name": "Student", "quals": [], "skills": [], "certs": [], "interests": []}.items():
    st.session_state.setdefault(k, v)

with st.sidebar:
    st.header("🎓 Student profile")
    st.selectbox("Load a predefined profile", list(SAMPLES), key="sample", on_change=load_sample)
    st.text_input("Name", key="name")
    st.multiselect("Qualifications", by_label(idx.qualifications), format_func=L, key="quals")
    st.multiselect("Skills you have", by_label(idx.skills), format_func=L, key="skills",
                   help="Only list what you know directly. Broader skills are inferred (rule R1).")
    st.multiselect("Certifications you hold", by_label(idx.certifications), format_func=L, key="certs")
    st.multiselect("Interests (career domains)", by_label(idx.domains), format_func=L, key="interests")
    engine = st.radio("Reasoning engine", ["pellet", "python"],
                      format_func=lambda e: "Pellet (OWL + SWRL)" if e == "pellet" else "Python forward chaining",
                      help="Pellet needs Java. Both engines apply the same rules R1–R4.")
    show_all = st.checkbox("Also show careers that are not suitable", value=False)
    go = st.button("Get recommendations", type="primary", width="stretch")

profile = StudentProfile(
    name=st.session_state.name or "Student",
    qualifications=st.session_state.quals, skills=st.session_state.skills,
    certifications=st.session_state.certs, interests=st.session_state.interests,
)

st.title("Smart Career Guidance System")
st.caption("Ontology (OWL 2) + SWRL rules + closed-world recommendation rules · explainable recommendations")

if go:
    with st.spinner("Reasoning over the ontology..."):
        st.session_state.result = recommend(profile, engine=engine, include_unsuitable=True)
        st.session_state.result_profile = profile

tab_rec, tab_trace, tab_kb, tab_rules = st.tabs(
    ["📋 Recommendations", "🧠 Reasoning trace", "🗂️ Knowledge base", "📜 Rules"])

# --------------------------------------------------------------------------
# Recommendations
# --------------------------------------------------------------------------
with tab_rec:
    if "result" not in st.session_state:
        st.info("Fill in the profile on the left (or load a predefined one) and click **Get recommendations**.")
    else:
        facts, all_recs = st.session_state.result
        p = st.session_state.result_profile
        recs = [r for r in all_recs if show_all or r.tier != "Not Suitable"]
        if facts.note:
            st.warning(facts.note)
        inferred = sorted(facts.skills - set(p.skills))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Engine", "Pellet" if facts.engine == "pellet" else "Python")
        c2.metric("Inferred skills", len(inferred))
        c3.metric("Eligible careers (R4)", len(facts.qualifies_for))
        c4.metric("Recommended", len([r for r in all_recs if r.tier != "Not Suitable"]))

        if not recs:
            st.error("No career reached the recommendation thresholds yet. "
                     "Turn on 'show careers that are not suitable' to see the skill gaps for every career.")
        for i, r in enumerate(recs, 1):
            color = TIER_COLOR[r.tier]
            with st.container(border=True):
                h1, h2 = st.columns([4, 1])
                h1.markdown(f"### {i}. {r.label}  "
                            f"<span style='background:{color};color:white;padding:2px 10px;"
                            f"border-radius:12px;font-size:0.6em;vertical-align:middle'>{r.tier}</span>",
                            unsafe_allow_html=True)
                h2.metric("Score (R10)", f"{r.score:.0f}/100")
                st.progress(r.core_coverage, text=f"Core skill coverage {r.core_coverage:.0%}  ·  "
                                                  f"preferred {r.optional_coverage:.0%}")
                a, b, c = st.columns(3)
                with a:
                    st.markdown("**✅ Core skills you have**")
                    st.write(", ".join(L(s) for s in r.matched_core) or "—")
                    st.markdown(f"**Eligible (R4):** {'yes' if r.qualified else 'no'}  ·  "
                                f"**Interest match (R3):** {'yes' if r.interest_aligned else 'no'}")
                with b:
                    st.markdown("**❌ Missing core skills (R6)**")
                    st.write(", ".join(L(s) for s in r.missing_core) or "None 🎉")
                    if r.missing_optional:
                        st.caption("Nice to have: " + ", ".join(L(s) for s in r.missing_optional))
                with c:
                    st.markdown("**📜 Suggested certifications (R8)**")
                    if r.suggested_certs:
                        for cert, hit in r.suggested_certs:
                            st.write(f"• {L(cert)} — covers {', '.join(L(h) for h in hit)}")
                    else:
                        st.write("—")
                    if r.pathway:
                        st.markdown("**🛤️ Pathway (R9):** " + " → ".join(L(x) for x in r.pathway[:4]))
                with st.expander("Why this recommendation? (rules that fired)"):
                    for rule, text in r.explanation:
                        st.markdown(f"`{rule}` {text}")

# --------------------------------------------------------------------------
# Reasoning trace
# --------------------------------------------------------------------------
with tab_trace:
    if "result" not in st.session_state:
        st.info("Run a recommendation first.")
    else:
        facts, all_recs = st.session_state.result
        p = st.session_state.result_profile
        st.subheader("1 · Asserted facts (from your input)")
        st.write({
            "hasQualification": [L(x) for x in p.qualifications],
            "hasSkill": [L(x) for x in p.skills],
            "holdsCertification": [L(x) for x in p.certifications],
            "interestedIn": [L(x) for x in p.interests],
        })
        st.subheader(f"2 · Facts inferred by the reasoner ({facts.engine}, {facts.seconds:.2f}s)")
        inferred = sorted(facts.skills - set(p.skills), key=L)
        if inferred:
            st.dataframe(pd.DataFrame([{"Inferred skill": L(s),
                                        "Rule": facts.provenance.get(s, ('?', ''))[0],
                                        "Derivation": facts.provenance.get(s, ('', ''))[1]} for s in inferred]),
                         hide_index=True, width="stretch")
        else:
            st.write("No new skills inferred.")
        c1, c2 = st.columns(2)
        c1.markdown("**qualifiesFor (R4)**")
        c1.write(", ".join(sorted(L(c) for c in facts.qualifies_for)) or "—")
        c2.markdown("**interestAlignedWith (R3)**")
        c2.write(", ".join(sorted(L(c) for c in facts.interest_aligned)) or "—")

        st.subheader("3 · Closed-world evaluation of every career (R5–R10)")
        df = pd.DataFrame([{
            "Career": r.label, "Tier (R7)": r.tier, "Score (R10)": r.score,
            "Core coverage": f"{r.core_coverage:.0%}", "Eligible": r.qualified,
            "Interest": r.interest_aligned,
            "Missing core skills": ", ".join(L(s) for s in r.missing_core),
        } for r in all_recs])
        st.dataframe(df, hide_index=True, width="stretch")

# --------------------------------------------------------------------------
# Knowledge base explorer
# --------------------------------------------------------------------------
with tab_kb:
    st.subheader("Career explorer")
    career = st.selectbox("Career", by_label(idx.careers), format_func=L)
    c = idx.careers[career]
    a, b = st.columns(2)
    with a:
        st.markdown(f"**Domain:** {L(c['domain'])}  \n**Level:** {c['level']}  \n"
                    f"**Minimum degree:** {['', 'Intermediate', 'Bachelor', 'Master', 'PhD'][c['min_level']]}")
        st.markdown("**Accepted fields:** " + ", ".join(L(f) for f in c["fields"]))
        st.markdown("**Leads to:** " + (", ".join(L(n) for n in c["next"]) or "—"))
    with b:
        st.markdown("**Required (core) skills:** " + ", ".join(L(s) for s in c["core"]))
        st.markdown("**Preferred skills:** " + ", ".join(L(s) for s in c["optional"]))
        st.markdown("**Valued certifications:** " + (", ".join(L(x) for x in c["certs"]) or "—"))
    st.divider()
    st.subheader("Ontology diagrams")
    for name, cap in [("ontology_schema", "Schema (TBox)"),
                      ("inference_example", "Reasoning example"),
                      ("skill_hierarchy", "Skill hierarchy")]:
        path = os.path.join(HERE, "diagrams", name + ".png")
        if os.path.exists(path):
            with st.expander(cap, expanded=(name == "ontology_schema")):
                st.image(path, width="stretch")
    st.caption(f"Ontology: {len(idx.careers)} careers · {len(idx.skills)} skills · "
               f"{len(idx.qualifications)} qualifications · {len(idx.certifications)} certifications · "
               f"{len(idx.domains)} domains")

# --------------------------------------------------------------------------
# Rules
# --------------------------------------------------------------------------
with tab_rules:
    st.subheader("SWRL rules stored in the ontology (open world, run by Pellet)")
    for label_, text in idx.rules:
        st.markdown(f"**{label_}**")
        st.code(text, language="text")
    st.subheader("All rules")
    st.dataframe(pd.DataFrame([{"Rule": k, "Description": v} for k, v in RULES_DOC.items()]),
                 hide_index=True, width="stretch")
    st.markdown(
        "**Why two layers?** OWL uses the *Open World Assumption*: a missing `hasSkill` fact "
        "means *unknown*, not *false*, and SWRL has no negation or counting. Skill gaps and "
        "coverage need *closed-world* reasoning, so R5–R10 treat the inferred facts as complete "
        "for this student.")
