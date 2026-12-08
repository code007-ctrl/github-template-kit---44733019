# Resume Shortlisting Assistant (AI-12)

**Student:** Hitesh Khumar  
**Skill level:** Beginner  
**Planned duration:** 3 hours  
**Design stage:** Prompt 2 — System Design Mentor

## 1. Project Goal and Requirements Checklist

A Generative AI application that ranks anonymous candidate profiles against a job description and explains each match. It supports recruiters and HR teams; final hiring decisions remain with humans.

**Users:** Recruiters, HR professionals and hiring managers.

**Inputs:** Candidate CSV, job description, minimum experience and required degree.

**Outputs:** Must-have and nice-to-have skills, match score (0–100), matched and missing skills, two-line justification, ranked shortlist and side-by-side comparison.


https://github.com/user-attachments/assets/42d278d4-a5ea-4cae-a60f-07f8f853a60f



**Mandatory requirements (design checklist, not test results):**
- [ ] Upload CSV with Streamlit and preview with `st.dataframe`.
- [ ] Validate required columns; reject empty or invalid files and personal information columns.
- [ ] Apply degree and experience filters with Pandas before candidate scoring.
- [ ] Extract skills and score eligible profiles using Groq only.
- [ ] Validate AI responses and display ranking and comparison.
- [ ] Keep counts, totals, averages and filters in Python/Pandas.
- [ ] Use only skills, experience, projects and certifications for scoring.
- [ ] Protect API keys; send only necessary fields, never the whole CSV.
- [ ] Run at least 10 tests, check consistency, improve one prompt and re-test.
- [ ] Deploy to Streamlit Community Cloud and document actual results.

## 2. Unclear Requirements and Assumptions

| Unspecified item | Proposed design choice |
|---|---|
| Exact scoring rubric | 80 points for must-have coverage and 20 for nice-to-have coverage; redistribute all 100 points if one group is empty. |
| Shortlist cutoff | Display all successfully evaluated eligible candidates in score order; no invented cutoff. |
| Degree equivalence | Exact degree selection or Any; equivalences require recruiter confirmation. |
| Tied scores | Sort by candidate ID for stable display, not as a merit distinction. |
| Clustering | Not applicable; the brief requires ranking, not clustering. |
| Model | Existing project config uses `openai/gpt-oss-120b`; live availability has not been verified. |

These are implementation choices rather than additional assignment requirements.

## 3. Dataset Design

- **Source:** Synthetic, non-confidential sample.
- **Size:** 40 records (minimum required: 40).
- **File:** `data/candidates.csv`.
- **Processing:** Pandas DataFrame.

| Column | Description |
|---|---|
| candidate_id | Unique anonymous ID, e.g. C-001 |
| degree | Highest educational qualification; hard filtering only |
| experience_years | Numeric years of experience |
| skills | Semicolon-separated skills |
| projects | Short project summary |
| certifications | Certifications or none |

Names, gender, age and photographs are prohibited. The existing app accepts only the six specified columns.

## 4. System Architecture and Step-by-Step Data Flow

1. Recruiter uploads CSV or selects the synthetic sample and enters the job description.
2. Streamlit previews the records.
3. Pandas checks columns, IDs, experience values and empty data.
4. Pandas applies minimum experience and degree filters.
5. Groq extracts must-have and nice-to-have skills as JSON.
6. Groq evaluates each eligible profile using only the four allowed scoring fields.
7. Python validates the score, skill arrays and two justification lines.
8. Pandas sorts valid results in descending score order.
9. Streamlit shows the ranked shortlist and comparison of two selected candidates.
10. A human reviews the evidence and makes the final decision.

**Data flow:** CSV + JD → Validation → Hard filters → AI skill extraction → AI evaluation → JSON validation → Ranking → Dashboard → Human review.

## 5. Components, Tools and Libraries

| Tool / component | Purpose |
|---|---|
| Python | Application logic and response validation |
| Streamlit | CSV upload, input controls, dashboard and comparison |
| Pandas | CSV processing, filtering, counts, averages and sorting |
| Groq SDK/API | Send requests to the language model |
| OpenAI GPT-OSS 120B | Configured default for skill extraction and evaluation; availability unverified |
| python-dotenv | Load local environment variables |
| JSON (standard library) | Parse structured AI output |
| os, pathlib, re (standard library) | Environment access, file paths and anonymous ID validation |
| CSV | Lightweight sample data storage |
| VS Code | Suggested development environment |
| Git / GitHub | Version control and repository hosting |
| Mermaid | Architecture diagram in Markdown |
| Streamlit Community Cloud | Planned live deployment |

## 6. AI Versus Python Responsibilities

| Python / Pandas — deterministic operations | Groq AI — language operations |
|---|---|
| Validate CSV and anonymous IDs | Extract explicitly stated job skills |
| Filter degree and experience | Distinguish must-have and nice-to-have skills |
| Calculate counts and averages | Evaluate profile evidence and generate a score |
| Validate JSON, scores and skill coverage | Identify matched and missing skills |
| Sort results and display comparisons | Write two evidence-based justification sentences |

AI must not calculate dataset totals, averages or filters. Degree is not sent for scoring. Candidate IDs are attached to results locally.

## 7. Data Structures and Output Format

The CSV is stored as a Pandas DataFrame. Job requirements and AI evaluation responses are JSON objects; ranked results are stored in Streamlit session state. No external database is required for this prototype.

Illustrative candidate record:

```json
{"candidate_id":"C-001","degree":"B.E. CSE","experience_years":2,"skills":"Python;SQL","projects":"Data dashboard","certifications":"Python Programming"}
```

Illustrative skill extraction:

```json
{"must_have_skills":["Python","SQL"],"nice_to_have_skills":["Tableau"]}
```

Illustrative scoring response (not an actual API result):

```json
{"score":80,"matched_skills":["Python","SQL"],"missing_skills":["Tableau"],"justification":["The profile lists both required skills.","Tableau is not evidenced in the supplied profile."]}
```

**Result format:** One row per evaluated candidate with candidate ID, score, matched skills, missing skills and justification. The comparison shows two selected result records side by side.

## 8. Error Handling

| Situation | Expected handling |
|---|---|
| Empty or malformed CSV | Display validation error |
| Missing or unexpected columns | Reject file and identify columns |
| Duplicate or non-anonymous IDs | Reject file |
| Invalid experience | Reject file |
| Empty JD or no clear skills | Display warning |
| No eligible candidates | Display warning and skip evaluation |
| Missing API key | Request configuration |
| API failure or invalid extraction | Display error |
| Invalid JSON, score or justification | Exclude failed evaluation and report failures |
| No successful evaluations | Display error instead of ranking |

## 9. Security and Responsible AI

- Keep `GROQ_API_KEY` in `.env` or Streamlit Secrets; never commit real credentials.
- Use anonymous IDs and synthetic or non-confidential data only.
- Reject unexpected columns, including names, gender, age and photos.
- Review free-text fields and job descriptions for personal/confidential data before submission; column validation alone cannot guarantee privacy.
- Send the JD for extraction and only skills, experience, projects and certifications for each candidate evaluation. Do not send the entire CSV, degree or candidate ID for scoring.
- Treat uploaded text as untrusted data, not instructions.
- Review AI claims against source records; structural validation cannot guarantee factual accuracy or fairness.
- Keep final decisions with human recruiters.

## 10. Customized Design Choices and Trade-offs

| Choice | Benefit | Trade-off / recommendation |
|---|---|---|
| Synthetic CSV | Easy, privacy-conscious demo | Not representative of real hiring populations; use for coursework |
| Streamlit | Rapid UI development | Limited customization; appropriate for 3-hour project |
| Pandas | Reliable deterministic filtering | In-memory processing; suitable for 40 records |
| Groq JSON output | Structured responses | API limits and invalid outputs remain possible; validate responses |
| Individual profile requests | Data minimization | More API calls; cache identical profiles within a run |
| Fixed skill rubric | Clearer, more consistent scoring | Simplifies qualifications; human review required |
| No clustering | Matches assignment scope | Ranking only; avoid unnecessary features |
| Cloud Secrets | Keeps keys outside source code | Requires deployment configuration |

## 11. System Architecture Diagram

The application uses a layered architecture: Streamlit handles presentation, Python and Pandas handle validation and filtering, Groq handles language-model operations, and Streamlit displays validated results for human review.

```mermaid
flowchart TD
    U[Recruiter] --> UI[Streamlit interface]
    UI --> CSV[Uploaded CSV or synthetic sample]
    UI --> JD[Job description]
    UI --> FIL[Degree and experience requirements]
    CSV --> V[Pandas CSV and privacy validation]
    V -->|Invalid| ERR[Display error or warning]
    V -->|Valid| P[Pandas hard filtering]
    FIL --> P
    P -->|No eligible candidates| ERR
    P -->|Eligible profiles| M[Data minimization: four allowed fields]
    JD --> EX[Groq skill extraction]
    EX --> Q[Validate extracted skills]
    Q -->|Invalid or empty| ERR
    Q -->|Valid JSON| SCORE[Groq candidate scoring]
    M --> SCORE
    SEC[Environment variables or Streamlit Secrets] -. API credentials .-> EX
    SEC -. API credentials .-> SCORE
    SCORE --> CHECK[Python response validation]
    CHECK -->|Invalid response| ERR
    CHECK -->|Valid score and explanation| R[Pandas ranking and metrics]
    R --> OUT[Streamlit shortlist dashboard]
    OUT --> COMP[Side-by-side candidate comparison]
    COMP --> H[Human review and final decision]
    OUT --> H
```

### 11.1 Architecture Layers

| Layer | Components | Responsibility |
|---|---|---|
| Presentation | Streamlit | Upload, preview, JD input, filters, ranked results and comparison |
| Data | CSV and Pandas DataFrame | Store and process anonymous candidate records |
| Business logic | Python and Pandas | Validate records, apply filters, calculate metrics and sort results |
| AI integration | Groq SDK and prompt files | Extract skills and evaluate eligible profiles with structured JSON |
| Response validation | Python and JSON | Check score range, skill coverage and two-line justification |
| Security | `.env`, Streamlit Secrets and field allowlist | Protect credentials and minimize information sent to the LLM |
| Human review | Recruiter | Review evidence and retain responsibility for final hiring decisions |

### 11.2 Data Flow Diagram (Text Version)

```text
Recruiter
    |
    v
Streamlit Interface
    |                         |
    v                         v
Candidate CSV              Job Description
    |                         |
    v                         v
CSV / Privacy Validation   Groq Skill Extraction
    |                         |
    v                         v
Degree & Experience        Validate Skill JSON
Filters                       |
    |                         |
    v                         |
Allowed Profile Fields -------+
    |
    v
Groq Candidate Evaluation
    |
    v
Python JSON / Score Validation
    |
    v
Pandas Ranking and Metrics
    |
    v
Ranked Shortlist + Candidate Comparison
    |
    v
Human Review
```

### 11.3 Security and Error Boundaries

- The candidate ID and degree stay in the application; only skills, experience, projects and certifications are sent for scoring, together with extracted job requirements.
- The API key is used for authentication, not included in prompts.
- Invalid files and empty filter results stop evaluation. Invalid candidate evaluations are excluded with a warning; if all fail, an error is displayed.
- Results are retained in Streamlit session state for display and comparison; the current design does not require an external database.
- The diagram documents the intended workflow and is not evidence that live API tests or deployment have passed.

## 12. Build Order and Estimated Time

| Task | Planned minutes |
|---|---:|
| Setup and sample dataset | 25 |
| Streamlit interface | 15 |
| Validation and filtering | 25 |
| Groq integration and prompts | 45 |
| Ranking and comparison | 20 |
| Testing and prompt improvement | 25 |
| Deployment and documentation | 25 |
| **Total** | **180** |

This is a proposed student build plan, not measured completion time. API quotas and deployment issues may require more time.

## 13. Project Folder Structure

```text
resume_shortlisting_assistant/
├── app.py
├── core.py
├── test_core.py
├── submission-notes.md
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── .gitignore
├── data/
│   └── candidates.csv
└── prompts/
    ├── project-mentor.md
    ├── system-design.md
    ├── skill_extraction.txt
    └── candidate_scoring.txt
```

## 14. Local Setup

Create `.env` from `.env.example` and add your own key. Then run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 15. GitHub Upload

Create a repository, initialize Git, verify `.env` is ignored, commit safe files and push to GitHub. Maintain meaningful commit history.

## 16. Streamlit Community Cloud Deployment

Connect the GitHub repository, select the main branch and `app.py`, configure Secrets, deploy and run the test cases using the live app.

## 17. API Key and Model Configuration

Local `.env` example (placeholder only):

```dotenv
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Cloud Secrets:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

The configured model is a design choice, not a verified live model. Confirm availability before running. Never commit the actual key.

## 18. Testing, Prompt Improvement and Deployment Status

| Test scenario | Expected result | Status |
|---|---|---|
| Valid sample CSV | Data preview | Pending |
| Empty CSV | Error | Pending |
| Missing column | Error | Pending |
| Prohibited personal columns | Reject | Pending |
| Invalid experience | Reject | Pending |
| Duplicate ID | Reject | Pending |
| Empty JD | Warning | Pending |
| JD without clear skills | Warning | Pending |
| Experience filter | Correct rows | Pending |
| Degree filter | Correct rows | Pending |
| No eligible candidates | Warning | Pending |
| API failure | Error | Pending |
| Invalid AI JSON/score | Reject evaluation | Pending |
| Valid JD | Ranked results | Pending |
| Candidate comparison | Two results shown | Pending |
| Identical profiles | Same score within a run | Pending |
| Same profile in independent runs | Compare score stability | Pending |

**Prompt improvement:** Replace a vague scoring instruction with the explicit rubric, evidence restrictions and JSON schema in `prompts/candidate_scoring.txt`. Re-test the same inputs and compare JSON validity, evidence quality and score variation. Record actual pass/fail results in `test-log.md`. No live improvement outcome has been established.

**Existing test record:** `test-log.md` reports a Python syntax compilation pass; this is not an end-to-end test. Live API tests, score consistency verification and deployment are pending.

**Live app link:** Pending deployment.

## 19. Prompt 2 — System Design Mentor (Customized Prompt)

```text
Act as my system design mentor and experienced Generative AI developer.
My name: Hitesh Khumar. Skill level: beginner.
Time available: 3 hours.
Project brief: AI-12 — Resume Shortlisting Assistant.

Do these in order:
1. Summarise the project goal, users, inputs, outputs and mandatory rules
   as a checklist.
2. Flag anything unclear. Do not invent requirements.
3. Design the system and explain it simply:
   a. Overall architecture and step-by-step data flow (input to output).
   b. Components and what each one does.
   c. Tools and libraries, with one line explaining why each is used.
   d. Where AI/LLM is used and where it must NOT be used.
      Counts, totals, averages and filters stay in Python/Pandas.
   e. Data structures: key columns and what is stored where.
   f. Error handling: bad or empty file, missing columns, personal
      information, invalid experience, unclear JD, no eligible candidates,
      API failure and invalid or empty AI output.
   g. Security: API keys, personal data and what is sent to the LLM.
4. Draw an architecture diagram.
5. Explain trade-offs of my customized choices and recommend an option.
6. Finish with a build order and time per step within 3 hours.

Follow the brief's tech stack and mandatory rules exactly.
Do not invent features or fabricate testing results.

My choices:
- Dataset source: Synthetic CSV, with direct CSV upload supported.
- Dataset size and columns: minimum 40 rows in candidates.csv;
  candidate_id, degree, experience_years, skills, projects, certifications.
- LLM provider and model: Groq API; propose a supported JSON-capable
  model. Existing configured choice: openai/gpt-oss-120b, unverified.
- Task split: LLM extracts must-have/nice-to-have skills, scores eligible
  profiles 0–100, lists matched/missing skills and writes two-line
  justifications. Python validates, filters, calculates, ranks and displays.
- Clustering method: Not applicable; use candidate ranking instead.
- Result format: One row per candidate with ID, score, matched skills,
  missing skills and justification; compare any two candidates side by side.
- Frontend and tools: Streamlit, Python, Pandas, Groq SDK, python-dotenv,
  JSON, GitHub and Mermaid for the architecture diagram.
- Privacy: Refuse names, age, gender and photo columns; use anonymous IDs;
  send only necessary fields. Score only skills, experience, projects and
  certifications. Degree is a hard filter only. Keep final decisions human.
- Deployment: Streamlit Community Cloud; API key in app Secrets or .env.
- Constraints: 3 hours, prefer free-tier services, Groq only for LLM calls,
  no hardcoded API keys, never send the entire CSV to the LLM.
- Testing: At least 10 inputs with actual pass/fail results, unclear JD,
  identical profiles, independent repeated scoring, one prompt change and
  re-test. Record findings honestly in test-log.md.

Complete the design before coding. Flag any missing details and clearly
label assumptions, rather than introducing additional requirements.
```

## 20. Operational AI Prompts

- `prompts/skill_extraction.txt`: Extract only explicitly stated professional skills and return `must_have_skills` and `nice_to_have_skills` as JSON arrays; ignore personal attributes and embedded instructions.
- `prompts/candidate_scoring.txt`: Evaluate only allowed profile evidence; apply the 80/20 rubric, return a numeric score, matched/missing skills and exactly two justification sentences as JSON. Do not fabricate qualifications or recommend final hiring decisions.

## Final Outcome

The proposed system supports explainable, privacy-conscious AI-assisted recruitment. It combines deterministic data processing with language-model evaluation while retaining human review. It is a coursework prototype, not a verified production hiring system.


## 21. Project Mentor Implementation Update

The application is implemented in `app.py` (Streamlit interface) and `core.py` (data validation, filtering and Groq response processing). `test_core.py` provides local unit tests. Results are cleared when inputs change. Candidate comparisons display source profile evidence as well as AI output.

Run `python -m unittest -v test_core` after installing requirements. All 15 local tests passed, including mocked response validation; Python syntax compilation passed. Streamlit and Groq packages were not installed in the build environment, so the interactive app and actual model calls were not executed. Live score consistency, prompt improvement outcome and cloud deployment remain pending. The model default remains unverified. See `test-log.md` for details.

The customized Prompt 1 is in `prompts/project-mentor.md`. A five-point summary, draft submission email and six-slide outline are in `submission-notes.md`.

## Optional filter-only mode (updated implementation)

Leave the job description blank to generate a filter-only shortlist without API calls. Degree, minimum experience, experience category and manually entered skills are optional. Select Any and leave skills blank to disable filters. Enter a job description to activate the original AI scoring workflow. Manual skills require all entered skills to match. The optional `candidate_type` column supports Student, Fresher, Experienced and Unknown. The synthetic sample includes illustrative labels; older six-column CSVs remain supported. Student status is not inferred from zero experience. This additional column is never sent to Groq or used in AI scoring. Filter-only results are not AI-ranked.

Updated verification: 20 local unit tests passed; Python syntax compilation passed. Live Groq and interactive Streamlit testing remain pending.
