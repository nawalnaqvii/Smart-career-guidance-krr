# Evaluation report — Smart Career Guidance System

Reasoning engine: **pellet**  ·  Profiles: **10**

## Summary

| Metric | Value |
|---|---|
| Hit@1 | 100.0% |
| Precision@3 | 86.7% |
| Recall@3 | 96.7% |
| Constraint satisfaction | 100.0% |
| Gap detection (mean Jaccard) | 100.0% |
| Pellet vs Python agreement | 100.0% |

## Per-profile results

| Profile | Top 3 recommendations | Hit@1 | P@3 | R@3 | Constraints | Gap target | System gaps | Expert gaps | Gap Jaccard |
|---|---|---|---|---|---|---|---|---|---|
| Ayesha (BS AI, deep learning) | Machine Learning Engineer (Strong Match, 83.0); Computer Vision Engineer (Strong Match, 70.0); NLP / LLM Engineer (Strong Match, 68.8) | 1 | 1.00 | 1.00 | OK | Data Scientist | Data Analysis; SQL | SQL; Data Analysis | 1.00 |
| Bilal (BS CS, web developer) | Full Stack Developer (Strong Match, 87.5); Backend Developer (Strong Match, 80.0); Frontend Developer (Strong Match, 80.0) | 1 | 1.00 | 1.00 | OK | DevOps Engineer | CI/CD; Cloud Computing; Docker; Linux | Linux; Docker; CI/CD; Cloud Computing | 1.00 |
| Sana (BS Cybersecurity) | Cybersecurity Analyst (Strong Match, 100.0); Penetration Tester (Strong Match, 85.0); Cloud Solutions Architect (Good Match, 36.0) | 1 | 0.67 | 1.00 | OK | Penetration Tester | Penetration Testing | Penetration Testing | 1.00 |
| Hamza (BBA, analytics) | Business Intelligence Analyst (Strong Match, 90.0); IT Project Manager (Strong Match, 70.0); Data Analyst (Strong Match, 53.0) | 1 | 1.00 | 1.00 | OK | IT Project Manager | Agile / Scrum | Agile / Scrum | 1.00 |
| Zara (Intermediate, design) | UI/UX Designer (Strong Match, 90.0) | 1 | 1.00 | 1.00 | OK | Frontend Developer | Git / Version Control; JavaScript; React | JavaScript; React; Git / Version Control | 1.00 |
| Usman (BE Electrical, computer vision) | Computer Vision Engineer (Strong Match, 90.0); Machine Learning Engineer (Strong Match, 80.0); Data Scientist (Growth Option, 47.8) | 1 | 0.67 | 1.00 | OK | Data Scientist | Data Analysis; SQL; Statistics | Statistics; SQL; Data Analysis | 1.00 |
| Maryam (MS AI, NLP research) | AI Research Scientist (Strong Match, 91.2); NLP / LLM Engineer (Strong Match, 87.5); Data Scientist (Good Match, 59.7) | 1 | 0.67 | 0.67 | OK | Machine Learning Engineer | Git / Version Control; Linear Algebra | Linear Algebra; Git / Version Control | 1.00 |
| Ali (BS IT, cloud) | DevOps Engineer (Strong Match, 78.0); MLOps Engineer (Good Match, 61.0); Cloud Solutions Architect (Good Match, 59.7) | 1 | 1.00 | 1.00 | OK | DevOps Engineer | CI/CD | CI/CD | 1.00 |
| Fatima (BS Mathematics, data) | Data Scientist (Strong Match, 68.0); Data Analyst (Good Match, 66.0); Business Intelligence Analyst (Good Match, 35.0) | 1 | 0.67 | 1.00 | OK | Data Analyst | Communication; Data Visualization | Data Visualization; Communication | 1.00 |
| Kamran (Intermediate, beginner) | (none) | 1 | 1.00 | 1.00 | OK | Frontend Developer | Git / Version Control; HTML & CSS; JavaScript; React | JavaScript; HTML & CSS; React; Git / Version Control | 1.00 |

## Explanations for each profile's top recommendation

### Ayesha (BS AI, deep learning)

- Inferred skills: Deep Learning, Machine Learning, Mathematics, Programming
- **Machine Learning Engineer** — Strong Match, score 83.0
  - `R4` Eligible: BS Artificial Intelligence is in an accepted field (AI & Data Science, Computing (CS / SE / IT), Engineering (EE / CE), Mathematics & Statistics).
  - `R3` Matches your interest in Data & Artificial Intelligence.
  - `R5` You have 5/5 core skills (100%) and 1/5 preferred skills.
  - `R1` Deep Learning was inferred: specializationOf chain PyTorch → Deep Learning.
  - `R1` Machine Learning was inferred: specializationOf chain PyTorch → Deep Learning → Machine Learning.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: AI Research Scientist → MLOps Engineer → Cloud Solutions Architect.

### Bilal (BS CS, web developer)

- Inferred skills: Backend Development, Databases, Frontend Development, Programming, Web Development
- **Full Stack Developer** — Strong Match, score 87.5
  - `R4` Eligible: BS Computer Science is in an accepted field (AI & Data Science, Computing (CS / SE / IT), Engineering (EE / CE)).
  - `R3` Matches your interest in Software Development.
  - `R5` You have 5/5 core skills (100%) and 2/4 preferred skills.
  - `R1` Backend Development was inferred: specializationOf chain Node.js → Backend Development.
  - `R1` Databases was inferred: specializationOf chain SQL → Databases.
  - `R1` Frontend Development was inferred: specializationOf chain React → Frontend Development.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: Cloud Solutions Architect → IT Project Manager.

### Sana (BS Cybersecurity)

- Inferred skills: Cryptography, Network Security, Programming, Security Fundamentals
- **Cybersecurity Analyst** — Strong Match, score 100.0
  - `R4` Eligible: BS Cybersecurity is in an accepted field (Computing (CS / SE / IT), Cybersecurity, Engineering (EE / CE)).
  - `R3` Matches your interest in Cybersecurity.
  - `R5` You have 4/4 core skills (100%) and 3/3 preferred skills.
  - `R2` Network Security was inferred: certified by CompTIA Security+.
  - `R1` Security Fundamentals was inferred: specializationOf chain CompTIA Security+ (certification) → Cryptography → Security Fundamentals.
  - `R2` Cryptography was inferred: certified by CompTIA Security+.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: Cloud Solutions Architect → Penetration Tester.

### Hamza (BBA, analytics)

- Inferred skills: Data Analysis, Data Visualization, Databases
- **Business Intelligence Analyst** — Strong Match, score 90.0
  - `R4` Eligible: BBA (Business Administration) is in an accepted field (AI & Data Science, Business & Management, Computing (CS / SE / IT), Mathematics & Statistics).
  - `R3` Matches your interest in Business & Management.
  - `R5` You have 4/4 core skills (100%) and 2/3 preferred skills.
  - `R1` Data Analysis was inferred: specializationOf chain Excel → Data Analysis.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: IT Project Manager.

### Zara (Intermediate, design)

- Inferred skills: Frontend Development, UI Design, Web Development
- **UI/UX Designer** — Strong Match, score 90.0
  - `R4` Eligible: ICS / FSc Pre-Engineering (Intermediate) is in an accepted field (Business & Management, Computing (CS / SE / IT), Design & Media, Pre-Engineering / ICS).
  - `R3` Matches your interest in Design & User Experience.
  - `R5` You have 3/3 core skills (100%) and 2/3 preferred skills.
  - `R1` UI Design was inferred: specializationOf chain Figma → UI Design.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: IT Project Manager.

### Usman (BE Electrical, computer vision)

- Inferred skills: Deep Learning, Machine Learning, Mathematics, Programming
- **Computer Vision Engineer** — Strong Match, score 90.0
  - `R4` Eligible: BE Electrical Engineering is in an accepted field (AI & Data Science, Computing (CS / SE / IT), Engineering (EE / CE)).
  - `R3` Matches your interest in Data & Artificial Intelligence.
  - `R5` You have 4/4 core skills (100%) and 2/3 preferred skills.
  - `R1` Deep Learning was inferred: specializationOf chain TensorFlow → Deep Learning.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: AI Research Scientist.

### Maryam (MS AI, NLP research)

- Inferred skills: Deep Learning, Machine Learning, Mathematics, Natural Language Processing, Programming
- **AI Research Scientist** — Strong Match, score 91.2
  - `R4` Eligible: MS Artificial Intelligence is in an accepted field (AI & Data Science, Computing (CS / SE / IT), Mathematics & Statistics).
  - `R3` Matches your interest in Research & Academia.
  - `R5` You have 5/5 core skills (100%) and 3/4 preferred skills.
  - `R1` Deep Learning was inferred: specializationOf chain PyTorch → Deep Learning.
  - `R1` Machine Learning was inferred: specializationOf chain PyTorch → Deep Learning → Machine Learning.
  - `R1` Mathematics was inferred: specializationOf chain Statistics → Mathematics.
  - `R1` Natural Language Processing was inferred: specializationOf chain LLMs & Prompt Engineering → Natural Language Processing.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.

### Ali (BS IT, cloud)

- Inferred skills: AWS, Cloud Computing, Containerization, Programming
- **DevOps Engineer** — Strong Match, score 78.0
  - `R4` Eligible: BS Information Technology is in an accepted field (Computing (CS / SE / IT), Cybersecurity, Engineering (EE / CE)).
  - `R3` Matches your interest in Cloud & Infrastructure.
  - `R5` You have 4/5 core skills (80%) and 2/3 preferred skills.
  - `R1` Cloud Computing was inferred: specializationOf chain AWS Certified Cloud Practitioner (certification) → AWS → Cloud Computing.
  - `R6` Missing core skills: CI/CD.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: Cloud Solutions Architect → MLOps Engineer.

### Fatima (BS Mathematics, data)

- Inferred skills: Data Analysis, Databases, Mathematics, Programming
- **Data Scientist** — Strong Match, score 68.0
  - `R4` Eligible: BS Mathematics is in an accepted field (AI & Data Science, Computing (CS / SE / IT), Engineering (EE / CE), Mathematics & Statistics).
  - `R3` Matches your interest in Data & Artificial Intelligence.
  - `R5` You have 4/5 core skills (80%) and 0/4 preferred skills.
  - `R1` Data Analysis was inferred: specializationOf chain Pandas → Data Analysis.
  - `R6` Missing core skills: Machine Learning.
  - `R8` DeepLearning.AI Deep Learning Specialization would cover: Machine Learning.
  - `R8` IBM Data Science Professional Certificate would cover: Machine Learning.
  - `R8` Google Cloud Professional ML Engineer would cover: Machine Learning.
  - `R7` Classified as Strong Match: eligible and core coverage >= 75%.
  - `R9` Can progress to: AI Research Scientist → Machine Learning Engineer → MLOps Engineer → Cloud Solutions Architect.

### Kamran (Intermediate, beginner)

- Inferred skills: Data Analysis, Programming
- No career reached the recommendation thresholds.
