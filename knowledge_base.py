"""
knowledge_base.py
-----------------
Domain knowledge for the Smart Career Guidance System, written as plain Python
data. build_ontology.py turns this into an OWL ontology (career.owl).

Keeping the knowledge here (and not inside the code) means you can add a new
career, skill or certification by editing one dictionary.

Naming: every key is a valid OWL individual name (no spaces). Labels are
what the user sees.
"""

# --------------------------------------------------------------------------
# 1. Career domains (also used as the student's "interests")
# --------------------------------------------------------------------------
DOMAINS = {
    "SoftwareDevelopment": "Software Development",
    "DataAndAI": "Data & Artificial Intelligence",
    "Cybersecurity": "Cybersecurity",
    "CloudAndInfrastructure": "Cloud & Infrastructure",
    "DesignAndUX": "Design & User Experience",
    "BusinessAndManagement": "Business & Management",
    "Research": "Research & Academia",
}

# --------------------------------------------------------------------------
# 2. Skills
#    type:   TechnicalSkill or SoftSkill   (OWL subclasses of Skill)
#    parent: the broader skill this one is a specialization of.
#            "PyTorch specializationOf DeepLearning" lets the reasoner infer
#            that anyone who knows PyTorch also knows Deep Learning (rule R1).
# --------------------------------------------------------------------------
SKILLS = {
    # --- programming & CS foundations
    "Python":               {"label": "Python", "type": "TechnicalSkill", "parent": "Programming"},
    "Java":                 {"label": "Java", "type": "TechnicalSkill", "parent": "Programming"},
    "JavaScript":           {"label": "JavaScript", "type": "TechnicalSkill", "parent": "Programming"},
    "CPlusPlus":            {"label": "C++", "type": "TechnicalSkill", "parent": "Programming"},
    "Programming":          {"label": "Programming", "type": "TechnicalSkill", "parent": None},
    "DataStructuresAlgorithms": {"label": "Data Structures & Algorithms", "type": "TechnicalSkill", "parent": None},
    "SQL":                  {"label": "SQL", "type": "TechnicalSkill", "parent": "Databases"},
    "Databases":            {"label": "Databases", "type": "TechnicalSkill", "parent": None},
    "Git":                  {"label": "Git / Version Control", "type": "TechnicalSkill", "parent": None},
    "SoftwareTesting":      {"label": "Software Testing", "type": "TechnicalSkill", "parent": None},

    # --- web
    "HTMLCSS":              {"label": "HTML & CSS", "type": "TechnicalSkill", "parent": "FrontendDevelopment"},
    "React":                {"label": "React", "type": "TechnicalSkill", "parent": "FrontendDevelopment"},
    "FrontendDevelopment":  {"label": "Frontend Development", "type": "TechnicalSkill", "parent": "WebDevelopment"},
    "NodeJS":               {"label": "Node.js", "type": "TechnicalSkill", "parent": "BackendDevelopment"},
    "Django":               {"label": "Django", "type": "TechnicalSkill", "parent": "BackendDevelopment"},
    "RESTAPIs":             {"label": "REST APIs", "type": "TechnicalSkill", "parent": "BackendDevelopment"},
    "BackendDevelopment":   {"label": "Backend Development", "type": "TechnicalSkill", "parent": "WebDevelopment"},
    "WebDevelopment":       {"label": "Web Development", "type": "TechnicalSkill", "parent": None},

    # --- data & AI
    "Statistics":           {"label": "Statistics", "type": "TechnicalSkill", "parent": "Mathematics"},
    "LinearAlgebra":        {"label": "Linear Algebra", "type": "TechnicalSkill", "parent": "Mathematics"},
    "Mathematics":          {"label": "Mathematics", "type": "TechnicalSkill", "parent": None},
    "Pandas":               {"label": "Pandas", "type": "TechnicalSkill", "parent": "DataAnalysis"},
    "Excel":                {"label": "Excel", "type": "TechnicalSkill", "parent": "DataAnalysis"},
    "DataAnalysis":         {"label": "Data Analysis", "type": "TechnicalSkill", "parent": None},
    "PowerBI":              {"label": "Power BI", "type": "TechnicalSkill", "parent": "DataVisualization"},
    "Tableau":              {"label": "Tableau", "type": "TechnicalSkill", "parent": "DataVisualization"},
    "DataVisualization":    {"label": "Data Visualization", "type": "TechnicalSkill", "parent": None},
    "ScikitLearn":          {"label": "scikit-learn", "type": "TechnicalSkill", "parent": "MachineLearning"},
    "MachineLearning":      {"label": "Machine Learning", "type": "TechnicalSkill", "parent": None},
    "PyTorch":              {"label": "PyTorch", "type": "TechnicalSkill", "parent": "DeepLearning"},
    "TensorFlow":           {"label": "TensorFlow", "type": "TechnicalSkill", "parent": "DeepLearning"},
    "DeepLearning":         {"label": "Deep Learning", "type": "TechnicalSkill", "parent": "MachineLearning"},
    "NLP":                  {"label": "Natural Language Processing", "type": "TechnicalSkill", "parent": "DeepLearning"},
    "LLMEngineering":       {"label": "LLMs & Prompt Engineering", "type": "TechnicalSkill", "parent": "NLP"},
    "ComputerVision":       {"label": "Computer Vision", "type": "TechnicalSkill", "parent": "DeepLearning"},
    "Spark":                {"label": "Apache Spark", "type": "TechnicalSkill", "parent": "DataPipelines"},
    "DataPipelines":        {"label": "Data Pipelines / ETL", "type": "TechnicalSkill", "parent": None},
    "MLOps":                {"label": "MLOps", "type": "TechnicalSkill", "parent": None},

    # --- cloud & infrastructure
    "Linux":                {"label": "Linux", "type": "TechnicalSkill", "parent": None},
    "Docker":               {"label": "Docker", "type": "TechnicalSkill", "parent": "Containerization"},
    "Kubernetes":           {"label": "Kubernetes", "type": "TechnicalSkill", "parent": "Containerization"},
    "Containerization":     {"label": "Containerization", "type": "TechnicalSkill", "parent": None},
    "AWS":                  {"label": "AWS", "type": "TechnicalSkill", "parent": "CloudComputing"},
    "Azure":                {"label": "Microsoft Azure", "type": "TechnicalSkill", "parent": "CloudComputing"},
    "CloudComputing":       {"label": "Cloud Computing", "type": "TechnicalSkill", "parent": None},
    "CICD":                 {"label": "CI/CD", "type": "TechnicalSkill", "parent": None},
    "Networking":           {"label": "Computer Networking", "type": "TechnicalSkill", "parent": None},

    # --- security
    "NetworkSecurity":      {"label": "Network Security", "type": "TechnicalSkill", "parent": "SecurityFundamentals"},
    "PenetrationTesting":   {"label": "Penetration Testing", "type": "TechnicalSkill", "parent": "SecurityFundamentals"},
    "SecurityFundamentals": {"label": "Security Fundamentals", "type": "TechnicalSkill", "parent": None},
    "Cryptography":         {"label": "Cryptography", "type": "TechnicalSkill", "parent": "SecurityFundamentals"},

    # --- design
    "Figma":                {"label": "Figma", "type": "TechnicalSkill", "parent": "UIDesign"},
    "UIDesign":             {"label": "UI Design", "type": "TechnicalSkill", "parent": None},
    "UserResearch":         {"label": "User Research", "type": "TechnicalSkill", "parent": None},

    # --- soft skills
    "Communication":        {"label": "Communication", "type": "SoftSkill", "parent": None},
    "ProblemSolving":       {"label": "Problem Solving", "type": "SoftSkill", "parent": None},
    "Teamwork":             {"label": "Teamwork", "type": "SoftSkill", "parent": None},
    "Leadership":           {"label": "Leadership", "type": "SoftSkill", "parent": None},
    "ProjectManagement":    {"label": "Project Management", "type": "SoftSkill", "parent": None},
    "Agile":                {"label": "Agile / Scrum", "type": "SoftSkill", "parent": "ProjectManagement"},
    "ResearchWriting":      {"label": "Research & Academic Writing", "type": "SoftSkill", "parent": None},
    "CriticalThinking":     {"label": "Critical Thinking", "type": "SoftSkill", "parent": None},
}

# --------------------------------------------------------------------------
# 3. Fields of study and qualifications
#    degreeLevel: 1 = Intermediate (FSc/ICS/A-levels), 2 = Bachelor,
#                 3 = Master, 4 = PhD
# --------------------------------------------------------------------------
FIELDS = {
    "ComputingField": "Computing (CS / SE / IT)",
    "AIDataField": "AI & Data Science",
    "MathStatsField": "Mathematics & Statistics",
    "EngineeringField": "Engineering (EE / CE)",
    "CyberField": "Cybersecurity",
    "BusinessField": "Business & Management",
    "DesignField": "Design & Media",
    "PreEngineeringField": "Pre-Engineering / ICS",
}

QUALIFICATIONS = {
    "ICS_Intermediate":     {"label": "ICS / FSc Pre-Engineering (Intermediate)", "field": "PreEngineeringField", "level": 1},
    "BS_ComputerScience":   {"label": "BS Computer Science", "field": "ComputingField", "level": 2},
    "BS_SoftwareEngineering": {"label": "BS Software Engineering", "field": "ComputingField", "level": 2},
    "BS_InformationTechnology": {"label": "BS Information Technology", "field": "ComputingField", "level": 2},
    "BS_ArtificialIntelligence": {"label": "BS Artificial Intelligence", "field": "AIDataField", "level": 2},
    "BS_DataScience":       {"label": "BS Data Science", "field": "AIDataField", "level": 2},
    "BS_Cybersecurity":     {"label": "BS Cybersecurity", "field": "CyberField", "level": 2},
    "BS_Mathematics":       {"label": "BS Mathematics", "field": "MathStatsField", "level": 2},
    "BS_Statistics":        {"label": "BS Statistics", "field": "MathStatsField", "level": 2},
    "BE_ElectricalEngineering": {"label": "BE Electrical Engineering", "field": "EngineeringField", "level": 2},
    "BBA":                  {"label": "BBA (Business Administration)", "field": "BusinessField", "level": 2},
    "BDes_Design":          {"label": "Bachelor of Design", "field": "DesignField", "level": 2},
    "MS_ComputerScience":   {"label": "MS Computer Science", "field": "ComputingField", "level": 3},
    "MS_ArtificialIntelligence": {"label": "MS Artificial Intelligence", "field": "AIDataField", "level": 3},
    "MBA":                  {"label": "MBA", "field": "BusinessField", "level": 3},
    "PhD_ComputerScience":  {"label": "PhD Computer Science / AI", "field": "ComputingField", "level": 4},
}

# --------------------------------------------------------------------------
# 4. Certifications — certifiesSkill lets a certificate count as evidence of
#    a skill (rule R2), and lets the system suggest certificates that close
#    a skill gap (rule R9).
# --------------------------------------------------------------------------
CERTIFICATIONS = {
    "AWS_CloudPractitioner": {"label": "AWS Certified Cloud Practitioner", "skills": ["AWS"]},
    "AWS_SolutionsArchitect": {"label": "AWS Certified Solutions Architect – Associate", "skills": ["AWS", "Networking"]},
    "Azure_AZ900":           {"label": "Microsoft Azure Fundamentals (AZ-900)", "skills": ["Azure"]},
    "Azure_AI102":           {"label": "Microsoft Azure AI Engineer (AI-102)", "skills": ["Azure", "NLP", "ComputerVision"]},
    "Google_DataAnalytics":  {"label": "Google Data Analytics Certificate", "skills": ["SQL", "DataVisualization", "Excel"]},
    "IBM_DataScience":       {"label": "IBM Data Science Professional Certificate", "skills": ["Python", "Pandas", "SQL", "ScikitLearn"]},
    "Microsoft_PL300":       {"label": "Microsoft Power BI Data Analyst (PL-300)", "skills": ["PowerBI"]},
    "DLAI_DeepLearning":     {"label": "DeepLearning.AI Deep Learning Specialization", "skills": ["DeepLearning", "TensorFlow"]},
    "Google_MLEngineer":     {"label": "Google Cloud Professional ML Engineer", "skills": ["MLOps", "MachineLearning", "CloudComputing"]},
    "Databricks_DataEngineer": {"label": "Databricks Data Engineer Associate", "skills": ["Spark", "DataPipelines"]},
    "CKA_Kubernetes":        {"label": "Certified Kubernetes Administrator (CKA)", "skills": ["Kubernetes"]},
    "CompTIA_SecurityPlus":  {"label": "CompTIA Security+", "skills": ["NetworkSecurity", "Cryptography"]},
    "CompTIA_NetworkPlus":   {"label": "CompTIA Network+", "skills": ["Networking"]},
    "CEH":                   {"label": "Certified Ethical Hacker (CEH)", "skills": ["PenetrationTesting"]},
    "Meta_FrontEnd":         {"label": "Meta Front-End Developer Certificate", "skills": ["React", "JavaScript", "HTMLCSS"]},
    "Google_UXDesign":       {"label": "Google UX Design Certificate", "skills": ["Figma", "UserResearch"]},
    "PSM_I":                 {"label": "Professional Scrum Master I (PSM I)", "skills": ["Agile"]},
    "PMP":                   {"label": "Project Management Professional (PMP)", "skills": ["ProjectManagement", "Leadership"]},
}

# --------------------------------------------------------------------------
# 5. Careers
#    core:      required skills (used for the coverage score and gap analysis)
#    optional:  preferred / nice-to-have skills
#    fields:    fields of study accepted for this role
#    min_level: minimum degree level
#    certs:     certifications that are valued for this role
#    next:      leadsTo — the career pathway (next role(s) after this one)
#    level:     Entry / Mid / Senior
# --------------------------------------------------------------------------
CAREERS = {
    "DataAnalyst": {
        "label": "Data Analyst", "domain": "DataAndAI", "level": "Entry",
        "core": ["SQL", "Excel", "DataVisualization", "Statistics", "Communication"],
        "optional": ["Python", "Pandas", "PowerBI"],
        "fields": ["ComputingField", "AIDataField", "MathStatsField", "BusinessField", "EngineeringField"],
        "min_level": 2,
        "certs": ["Google_DataAnalytics", "Microsoft_PL300"],
        "next": ["DataScientist", "BIAnalyst"],
    },
    "BIAnalyst": {
        "label": "Business Intelligence Analyst", "domain": "BusinessAndManagement", "level": "Mid",
        "core": ["SQL", "PowerBI", "DataAnalysis", "Communication"],
        "optional": ["Tableau", "Excel", "ProjectManagement"],
        "fields": ["ComputingField", "AIDataField", "MathStatsField", "BusinessField"],
        "min_level": 2,
        "certs": ["Microsoft_PL300", "Google_DataAnalytics"],
        "next": ["ITProjectManager"],
    },
    "DataScientist": {
        "label": "Data Scientist", "domain": "DataAndAI", "level": "Mid",
        "core": ["Python", "Statistics", "MachineLearning", "SQL", "DataAnalysis"],
        "optional": ["ScikitLearn", "DataVisualization", "DeepLearning", "Communication"],
        "fields": ["ComputingField", "AIDataField", "MathStatsField", "EngineeringField"],
        "min_level": 2,
        "certs": ["IBM_DataScience", "DLAI_DeepLearning"],
        "next": ["MLEngineer", "AIResearchScientist"],
    },
    "MLEngineer": {
        "label": "Machine Learning Engineer", "domain": "DataAndAI", "level": "Mid",
        "core": ["Python", "MachineLearning", "DeepLearning", "LinearAlgebra", "Git"],
        "optional": ["PyTorch", "Docker", "MLOps", "CloudComputing", "DataStructuresAlgorithms"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField", "MathStatsField"],
        "min_level": 2,
        "certs": ["DLAI_DeepLearning", "Google_MLEngineer"],
        "next": ["MLOpsEngineer", "AIResearchScientist"],
    },
    "NLPEngineer": {
        "label": "NLP / LLM Engineer", "domain": "DataAndAI", "level": "Mid",
        "core": ["Python", "NLP", "DeepLearning", "MachineLearning"],
        "optional": ["LLMEngineering", "PyTorch", "RESTAPIs", "CloudComputing"],
        "fields": ["ComputingField", "AIDataField"],
        "min_level": 2,
        "certs": ["Azure_AI102", "DLAI_DeepLearning"],
        "next": ["AIResearchScientist", "MLOpsEngineer"],
    },
    "ComputerVisionEngineer": {
        "label": "Computer Vision Engineer", "domain": "DataAndAI", "level": "Mid",
        "core": ["Python", "ComputerVision", "DeepLearning", "LinearAlgebra"],
        "optional": ["PyTorch", "CPlusPlus", "TensorFlow"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField"],
        "min_level": 2,
        "certs": ["DLAI_DeepLearning", "Azure_AI102"],
        "next": ["AIResearchScientist"],
    },
    "AIResearchScientist": {
        "label": "AI Research Scientist", "domain": "Research", "level": "Senior",
        "core": ["MachineLearning", "DeepLearning", "Mathematics", "ResearchWriting", "Python"],
        "optional": ["PyTorch", "NLP", "ComputerVision", "CriticalThinking"],
        "fields": ["ComputingField", "AIDataField", "MathStatsField"],
        "min_level": 3,
        "certs": [],
        "next": [],
    },
    "DataEngineer": {
        "label": "Data Engineer", "domain": "DataAndAI", "level": "Mid",
        "core": ["Python", "SQL", "DataPipelines", "CloudComputing"],
        "optional": ["Spark", "Docker", "Linux", "Databases"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField"],
        "min_level": 2,
        "certs": ["Databricks_DataEngineer", "AWS_CloudPractitioner"],
        "next": ["MLOpsEngineer", "CloudArchitect"],
    },
    "MLOpsEngineer": {
        "label": "MLOps Engineer", "domain": "CloudAndInfrastructure", "level": "Senior",
        "core": ["MachineLearning", "Docker", "CICD", "CloudComputing", "Python"],
        "optional": ["Kubernetes", "MLOps", "Linux"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField"],
        "min_level": 2,
        "certs": ["Google_MLEngineer", "CKA_Kubernetes"],
        "next": ["CloudArchitect"],
    },
    "BackendDeveloper": {
        "label": "Backend Developer", "domain": "SoftwareDevelopment", "level": "Entry",
        "core": ["Programming", "BackendDevelopment", "Databases", "Git", "DataStructuresAlgorithms"],
        "optional": ["RESTAPIs", "Docker", "Linux", "SoftwareTesting"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField"],
        "min_level": 2,
        "certs": ["AWS_CloudPractitioner"],
        "next": ["FullStackDeveloper", "DevOpsEngineer"],
    },
    "FrontendDeveloper": {
        "label": "Frontend Developer", "domain": "SoftwareDevelopment", "level": "Entry",
        "core": ["JavaScript", "HTMLCSS", "React", "Git"],
        "optional": ["UIDesign", "SoftwareTesting", "Communication"],
        "fields": ["ComputingField", "DesignField", "EngineeringField", "PreEngineeringField"],
        "min_level": 1,
        "certs": ["Meta_FrontEnd"],
        "next": ["FullStackDeveloper", "UIUXDesigner"],
    },
    "FullStackDeveloper": {
        "label": "Full Stack Developer", "domain": "SoftwareDevelopment", "level": "Mid",
        "core": ["FrontendDevelopment", "BackendDevelopment", "JavaScript", "Databases", "Git"],
        "optional": ["React", "NodeJS", "Docker", "CloudComputing"],
        "fields": ["ComputingField", "AIDataField", "EngineeringField"],
        "min_level": 2,
        "certs": ["Meta_FrontEnd", "AWS_CloudPractitioner"],
        "next": ["ITProjectManager", "CloudArchitect"],
    },
    "DevOpsEngineer": {
        "label": "DevOps Engineer", "domain": "CloudAndInfrastructure", "level": "Mid",
        "core": ["Linux", "Docker", "CICD", "CloudComputing", "Git"],
        "optional": ["Kubernetes", "Python", "Networking"],
        "fields": ["ComputingField", "EngineeringField", "CyberField"],
        "min_level": 2,
        "certs": ["CKA_Kubernetes", "AWS_SolutionsArchitect"],
        "next": ["CloudArchitect", "MLOpsEngineer"],
    },
    "CloudArchitect": {
        "label": "Cloud Solutions Architect", "domain": "CloudAndInfrastructure", "level": "Senior",
        "core": ["CloudComputing", "Networking", "Containerization", "SecurityFundamentals", "Communication"],
        "optional": ["Kubernetes", "AWS", "Azure", "Leadership"],
        "fields": ["ComputingField", "EngineeringField", "CyberField"],
        "min_level": 2,
        "certs": ["AWS_SolutionsArchitect", "Azure_AZ900"],
        "next": [],
    },
    "CybersecurityAnalyst": {
        "label": "Cybersecurity Analyst", "domain": "Cybersecurity", "level": "Entry",
        "core": ["NetworkSecurity", "Networking", "Linux", "SecurityFundamentals"],
        "optional": ["Python", "Cryptography", "Communication"],
        "fields": ["CyberField", "ComputingField", "EngineeringField"],
        "min_level": 2,
        "certs": ["CompTIA_SecurityPlus", "CompTIA_NetworkPlus"],
        "next": ["PenetrationTester", "CloudArchitect"],
    },
    "PenetrationTester": {
        "label": "Penetration Tester", "domain": "Cybersecurity", "level": "Mid",
        "core": ["PenetrationTesting", "Networking", "Linux", "Programming"],
        "optional": ["Python", "Cryptography", "NetworkSecurity"],
        "fields": ["CyberField", "ComputingField"],
        "min_level": 2,
        "certs": ["CEH", "CompTIA_SecurityPlus"],
        "next": [],
    },
    "UIUXDesigner": {
        "label": "UI/UX Designer", "domain": "DesignAndUX", "level": "Entry",
        "core": ["UIDesign", "UserResearch", "Communication"],
        "optional": ["Figma", "HTMLCSS", "CriticalThinking"],
        "fields": ["DesignField", "ComputingField", "BusinessField", "PreEngineeringField"],
        "min_level": 1,
        "certs": ["Google_UXDesign"],
        "next": ["ITProjectManager"],
    },
    "ITProjectManager": {
        "label": "IT Project Manager", "domain": "BusinessAndManagement", "level": "Senior",
        "core": ["ProjectManagement", "Leadership", "Communication", "Agile"],
        "optional": ["Teamwork", "ProblemSolving", "DataAnalysis"],
        "fields": ["BusinessField", "ComputingField", "EngineeringField", "AIDataField"],
        "min_level": 2,
        "certs": ["PMP", "PSM_I"],
        "next": [],
    },
}

LEVEL_NAMES = {1: "Intermediate", 2: "Bachelor", 3: "Master", 4: "PhD"}


def label(kind_dict, key):
    """Return the human label for a key in one of the dictionaries above."""
    v = kind_dict[key]
    return v["label"] if isinstance(v, dict) else v


def validate():
    """Sanity-check that every reference points to something that exists."""
    errors = []
    for s, d in SKILLS.items():
        if d["parent"] and d["parent"] not in SKILLS:
            errors.append(f"skill {s}: unknown parent {d['parent']}")
    for q, d in QUALIFICATIONS.items():
        if d["field"] not in FIELDS:
            errors.append(f"qualification {q}: unknown field {d['field']}")
    for c, d in CERTIFICATIONS.items():
        for s in d["skills"]:
            if s not in SKILLS:
                errors.append(f"cert {c}: unknown skill {s}")
    for c, d in CAREERS.items():
        if d["domain"] not in DOMAINS:
            errors.append(f"career {c}: unknown domain {d['domain']}")
        for s in d["core"] + d["optional"]:
            if s not in SKILLS:
                errors.append(f"career {c}: unknown skill {s}")
        for f in d["fields"]:
            if f not in FIELDS:
                errors.append(f"career {c}: unknown field {f}")
        for x in d["certs"]:
            if x not in CERTIFICATIONS:
                errors.append(f"career {c}: unknown cert {x}")
        for n in d["next"]:
            if n not in CAREERS:
                errors.append(f"career {c}: unknown next career {n}")
    return errors


if __name__ == "__main__":
    errs = validate()
    print("Knowledge base OK" if not errs else "\n".join(errs))
    print(f"{len(CAREERS)} careers, {len(SKILLS)} skills, {len(QUALIFICATIONS)} qualifications, "
          f"{len(CERTIFICATIONS)} certifications, {len(DOMAINS)} domains")
