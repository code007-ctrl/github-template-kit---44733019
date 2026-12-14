# Test log
All tests below are pending unless explicitly recorded otherwise. Run with a configured Groq key.

| Test | Expected | Actual |
|---|---|---|
| Valid CSV | 40 rows displayed | Pending |
| Empty CSV | Error | Pending |
| Missing column | Error | Pending |
| Name/age/gender/photo column | Rejected | Pending |
| Invalid experience | Rejected | Pending |
| Duplicate ID | Rejected | Pending |
| Empty JD | Warning | Pending |
| JD without skills | Warning | Pending |
| Experience filter | Correct rows | Pending |
| Degree filter | Correct rows | Pending |
| No eligible rows | Warning | Pending |
| API failure | Error | Pending |
| Invalid JSON/score | Evaluation rejected | Pending |
| Valid JD | Ranked scores and explanations | Pending |
| Compare candidates | Two profiles displayed | Pending |
| Identical profiles | Same score | Pending |
| Same profile in separate runs | Compare score stability | Pending |

## Prompt improvement
Baseline: Evaluate the candidate against the job description and return a score.
Improved: See prompts/candidate_scoring.txt (explicit rubric, evidence and JSON schema).
Re-run identical inputs with both prompts; record actual score stability and JSON validity here. No live results yet.
Python syntax compilation: PASS (not an end-to-end test).

## Actual local test run

Command: `python -m unittest -v test_core`

```text
test_bad_skills (test_core.Tests.test_bad_skills) ... ok
test_degree (test_core.Tests.test_degree) ... ok
test_duplicate (test_core.Tests.test_duplicate) ... ok
test_empty (test_core.Tests.test_empty) ... ok
test_experience (test_core.Tests.test_experience) ... ok
test_filter (test_core.Tests.test_filter) ... ok
test_missing (test_core.Tests.test_missing) ... ok
test_mock_coverage (test_core.Tests.test_mock_coverage) ... ok
test_mock_justification (test_core.Tests.test_mock_justification) ... ok
test_mock_score (test_core.Tests.test_mock_score) ... ok
test_mock_valid (test_core.Tests.test_mock_valid) ... ok
test_no_eligible (test_core.Tests.test_no_eligible) ... ok
test_private (test_core.Tests.test_private) ... ok
test_sample (test_core.Tests.test_sample) ... ok
test_skills (test_core.Tests.test_skills) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.093s

OK
```

All 15 local unit tests passed. The mock tests do not call Groq. Streamlit UI, live API failure handling, independent score stability, baseline-versus-improved prompt comparison and deployment remain pending. Python syntax compilation of app.py, core.py and test_core.py passed.
