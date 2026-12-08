# Resume Shortlisting Assistant (AI-12)

## 1. Project Goal
AI-assisted recruiter dashboard for ranking anonymous candidate profiles against a job description. Inputs: CSV, job description, degree and minimum experience. Outputs: required/optional skills, scores, matched/missing skills, two-line justification, comparison of two candidates. Final decisions remain human.

## 2. Dataset Design
Synthetic `data/candidates.csv`, 40 rows. Columns: candidate_id, degree, experience_years, skills (semicolon-separated), projects, certifications. No names, ages, gender or photos.

## 3. System Architecture
Streamlit accepts inputs; Pandas validates and filters; Groq extracts skills and evaluates eligible profiles individually; Python validates outputs and ranks; Streamlit displays results.

## 4. Data Flow
CSV + JD → validation → hard filters → AI skill extraction → candidate evaluation → JSON validation → ranking → comparison.

## 5. Components and Tools
Python, Streamlit, Pandas, Groq SDK, python-dotenv, JSON, GitHub and Streamlit Community Cloud. Configured default model: `llama-3.3-70b-versatile` (availability not verified; override with GROQ_MODEL).

## 6. AI Versus Python
Python performs filters, counts, averages, sorting and validation. AI extracts skills and returns evidence-based scores and explanations. Degree is used only in hard filtering. No personal attributes are used for scoring.

## 7. Data Structures
Pandas DataFrame for CSV and ranked results; JSON objects for AI skill extraction and scoring. Candidate IDs remain local.

## 8. Error Handling
Reject empty files, unexpected/missing columns, invalid experience and duplicate/non-anonymous IDs. Handle missing JD, no eligible candidates, API failures and malformed responses. Failed evaluations are excluded and reported.

## 9. Security and Privacy
Keep keys in `.env` or Streamlit Secrets. Never commit credentials. Use synthetic data, no confidential information in free-text fields. Send only required profile fields, one profile at a time. Human review is mandatory. Column validation does not guarantee that free text contains no personal data or that AI claims are accurate.

## 10. Design Choices and Trade-offs
Streamlit and CSV simplify development but are not a production hiring system. Per-profile requests minimize data exposure but increase API calls. A fixed rubric and identical-profile caching aid consistency; scores can still vary across independent runs. Strict schema rejects unexpected columns.

## 11. Architecture Diagram
```mermaid
flowchart TD
 A[CSV upload] --> B[Pandas validation and filters]
 C[Job description] --> D[Groq skill extraction]
 B --> E[Groq candidate evaluation]
 D --> E
 E --> F[Python JSON validation]
 F --> G[Pandas ranking]
 G --> H[Streamlit shortlist and comparison]
 H --> I[Human review]
```

## 12. Build Order
Suggested 180-minute plan: setup and CSV 25 min; UI 15; validation/filtering 25; API integration and prompts 45; ranking/comparison 20; testing 25; deployment/documentation 25.

## 13. Folder Structure
```
app.py
requirements.txt
README.md
test-log.md
.env.example
.gitignore
data/candidates.csv
prompts/system-design.md
prompts/skill_extraction.txt
prompts/candidate_scoring.txt
```

## 14. Local Setup and Deployment
```bash
pip install -r requirements.txt
streamlit run app.py
```
Copy `.env.example` to `.env` and configure the key before running AI evaluation.

## 15. GitHub Upload
Create a repository, initialize Git, add safe files, commit and push. Verify `.env` is excluded before pushing.

## 16. Streamlit Cloud
Connect the repository in Streamlit Community Cloud, choose the main branch and `app.py`, configure secrets and deploy.

## 17. API Key
Local `.env`: `GROQ_API_KEY=your_key`. Cloud Secrets: `GROQ_API_KEY = "your_key"`. Do not publish actual keys.

## 18. Testing and Responsible AI
See `test-log.md` for test cases and prompt improvement plan. Live API tests, independent score stability tests and deployment are pending. Identical profiles are cached within a run. Review evidence, check bias and retain human decision authority.

**Live application link:** Pending deployment.
