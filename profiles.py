"""
profiles.py
-----------
Predefined student profiles used to evaluate the system.

For each profile a human "expert" (the project group, acting as career
counsellors) wrote down, independently of the system's output:

  relevant        careers an expert would consider suitable for this student
  must_not_match  careers that must NOT be shown as Strong/Good Match
                  (e.g. a PhD-track role for a Bachelor's student)
  gap_target      one career to test gap analysis on...
  expected_gaps   ...and the core skills the expert says are missing for it

These expert-defined judgements are the ground truth in evaluate.py.
"""
from reasoner import StudentProfile

PROFILES = [
    {
        "profile": StudentProfile(
            name="Ayesha (BS AI, deep learning)",
            qualifications=["BS_ArtificialIntelligence"],
            skills=["Python", "PyTorch", "Statistics", "LinearAlgebra", "Git", "Communication"],
            interests=["DataAndAI", "Research"],
        ),
        "relevant": ["MLEngineer", "DataScientist", "NLPEngineer", "ComputerVisionEngineer"],
        "must_not_match": ["AIResearchScientist"],          # needs a Master's degree
        "gap_target": "DataScientist",
        "expected_gaps": ["SQL", "DataAnalysis"],
    },
    {
        "profile": StudentProfile(
            name="Bilal (BS CS, web developer)",
            qualifications=["BS_ComputerScience"],
            skills=["JavaScript", "React", "HTMLCSS", "NodeJS", "SQL", "Git", "DataStructuresAlgorithms"],
            interests=["SoftwareDevelopment"],
        ),
        "relevant": ["FullStackDeveloper", "FrontendDeveloper", "BackendDeveloper"],
        "must_not_match": ["AIResearchScientist", "PenetrationTester"],
        "gap_target": "DevOpsEngineer",
        "expected_gaps": ["Linux", "Docker", "CICD", "CloudComputing"],
    },
    {
        "profile": StudentProfile(
            name="Sana (BS Cybersecurity)",
            qualifications=["BS_Cybersecurity"],
            skills=["Linux", "Networking", "Python", "Communication"],
            certifications=["CompTIA_SecurityPlus"],
            interests=["Cybersecurity"],
        ),
        "relevant": ["CybersecurityAnalyst", "PenetrationTester"],
        "must_not_match": ["DataScientist", "UIUXDesigner"],
        "gap_target": "PenetrationTester",
        "expected_gaps": ["PenetrationTesting"],
    },
    {
        "profile": StudentProfile(
            name="Hamza (BBA, analytics)",
            qualifications=["BBA"],
            skills=["Excel", "PowerBI", "SQL", "Communication", "Leadership", "ProjectManagement"],
            interests=["BusinessAndManagement"],
        ),
        "relevant": ["BIAnalyst", "DataAnalyst", "ITProjectManager"],
        "must_not_match": ["MLEngineer", "BackendDeveloper", "DevOpsEngineer"],
        "gap_target": "ITProjectManager",
        "expected_gaps": ["Agile"],
    },
    {
        "profile": StudentProfile(
            name="Zara (Intermediate, design)",
            qualifications=["ICS_Intermediate"],
            skills=["Figma", "HTMLCSS", "UserResearch", "Communication"],
            interests=["DesignAndUX"],
        ),
        "relevant": ["UIUXDesigner"],
        "must_not_match": ["FullStackDeveloper", "DataScientist", "ITProjectManager"],
        "gap_target": "FrontendDeveloper",
        "expected_gaps": ["JavaScript", "React", "Git"],
    },
    {
        "profile": StudentProfile(
            name="Usman (BE Electrical, computer vision)",
            qualifications=["BE_ElectricalEngineering"],
            skills=["Python", "CPlusPlus", "TensorFlow", "ComputerVision", "LinearAlgebra", "Git"],
            interests=["DataAndAI"],
        ),
        "relevant": ["ComputerVisionEngineer", "MLEngineer"],
        "must_not_match": ["AIResearchScientist", "NLPEngineer"],   # NLP role does not accept EE
        "gap_target": "DataScientist",
        "expected_gaps": ["Statistics", "SQL", "DataAnalysis"],
    },
    {
        "profile": StudentProfile(
            name="Maryam (MS AI, NLP research)",
            qualifications=["MS_ArtificialIntelligence"],
            skills=["Python", "PyTorch", "LLMEngineering", "Statistics", "ResearchWriting", "CriticalThinking"],
            interests=["Research", "DataAndAI"],
        ),
        "relevant": ["AIResearchScientist", "NLPEngineer", "MLEngineer"],
        "must_not_match": ["UIUXDesigner", "CybersecurityAnalyst"],
        "gap_target": "MLEngineer",
        "expected_gaps": ["LinearAlgebra", "Git"],
    },
    {
        "profile": StudentProfile(
            name="Ali (BS IT, cloud)",
            qualifications=["BS_InformationTechnology"],
            skills=["Linux", "Docker", "Git", "Python", "Networking"],
            certifications=["AWS_CloudPractitioner"],
            interests=["CloudAndInfrastructure"],
        ),
        "relevant": ["DevOpsEngineer", "CloudArchitect", "MLOpsEngineer"],
        "must_not_match": ["UIUXDesigner", "AIResearchScientist"],
        "gap_target": "DevOpsEngineer",
        "expected_gaps": ["CICD"],
    },
    {
        "profile": StudentProfile(
            name="Fatima (BS Mathematics, data)",
            qualifications=["BS_Mathematics"],
            skills=["Statistics", "Python", "Pandas", "Excel", "SQL"],
            interests=["DataAndAI"],
        ),
        "relevant": ["DataScientist", "DataAnalyst"],
        "must_not_match": ["DataEngineer", "NLPEngineer"],   # neither accepts a Maths degree
        "gap_target": "DataAnalyst",
        "expected_gaps": ["DataVisualization", "Communication"],
    },
    {
        "profile": StudentProfile(
            name="Kamran (Intermediate, beginner)",
            qualifications=["ICS_Intermediate"],
            skills=["Python", "Excel"],
            interests=["SoftwareDevelopment"],
        ),
        "relevant": [],                         # expert: not ready for any role yet
        "must_not_match": ["FrontendDeveloper", "BackendDeveloper", "FullStackDeveloper", "DataAnalyst"],
        "gap_target": "FrontendDeveloper",
        "expected_gaps": ["JavaScript", "HTMLCSS", "React", "Git"],
    },
]
