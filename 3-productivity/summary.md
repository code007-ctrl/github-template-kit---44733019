# AI-12 – Resume Shortlisting Assistant

## Project Summary

The **Resume Shortlisting Assistant** is a Generative AI mini-project developed to help recruiters compare and shortlist candidate profiles based on a given job description.

The application uses Python, Streamlit, Pandas and the Groq API to filter candidate profiles, evaluate skill matches and generate short explanations for candidate scores.

## Objectives

- Rank anonymous candidate profiles against a job description.
- Identify matched and missing skills.
- Generate short explanations for candidate scores.
- Compare two candidates side by side.
- Support recruiters while keeping final hiring decisions under human control.

## Technologies Used

- **Python:** Application logic and data processing.
- **Streamlit:** User interface.
- **Pandas:** CSV validation, filtering, sorting and ranking.
- **Groq API:** AI-based skill extraction, candidate scoring and explanations.

## Dataset

The project uses a synthetic dataset containing:

- 40 candidate profiles.
- 6 columns: candidate ID, degree, experience years, skills, projects and certifications.
- Anonymous candidate IDs.
- No dedicated personal-information columns such as names, age, gender or photos.

## Main Features

1. CSV upload and validation.
2. Candidate filtering based on experience, degree and skills.
3. AI-based job-description skill extraction.
4. Candidate scoring using a fixed rubric.
5. Matched and missing skill identification.
6. Candidate ranking.
7. Side-by-side candidate comparison.
8. Human review of AI-generated results.

## AI and Python Workflow

Python and Pandas handle data validation, filtering, score checking, missing-skill calculations and ranking.

The Groq language model extracts job requirements, scores candidate profiles and generates evidence-based explanations.

The application sends only selected candidate fields to the AI rather than sending the entire CSV.

## Testing

The presentation reports 20 successful local unit tests using mocked AI responses.

The following activities are still pending:
- Live Groq API testing.
- Score stability testing across multiple runs.
- Prompt improvement comparison.
- Cloud deployment verification.

## Limitations

- The current dataset contains synthetic candidate information.
- AI-generated scores may vary between independent runs.
- Column validation cannot detect all personal information inside free-text fields.
- AI-generated results require human verification.
- The application is a coursework prototype, not a production hiring system.

## Future Improvements

- Perform live API testing.
- Improve score consistency.
- Strengthen personal-data detection.
- Add more realistic and diverse test datasets.
- Improve the user interface and reporting.
- Complete deployment and document the live application.

## Conclusion

The Resume Shortlisting Assistant demonstrates how Generative AI can support recruitment workflows through candidate filtering, skill matching and profile comparison. It combines Python-based validation with AI-generated explanations while keeping final hiring decisions with humans.