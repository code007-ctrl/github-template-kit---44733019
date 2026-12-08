import os, json, re, time
from pathlib import Path
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

ROOT = Path(__file__).parent
load_dotenv(ROOT / '.env')
COLS = ['candidate_id','degree','experience_years','skills','projects','certifications']
MODEL = os.getenv('GROQ_MODEL','openai/gpt-oss-120b')
st.set_page_config(page_title='Resume Shortlisting Assistant', layout='wide')
st.title('Resume Shortlisting Assistant')
st.caption('Decision support only. Final hiring decisions remain with humans. Use synthetic or non-confidential data only.')

from core import validate, ask, skills_list, evaluate, filter_candidates, evaluation_error

uploaded = st.file_uploader('Upload candidates.csv', type='csv')
use_sample = st.checkbox('Use synthetic sample', value=True)
try:
    df = validate(uploaded if uploaded is not None else ROOT/'data/candidates.csv') if uploaded is not None or use_sample else None
except Exception as e:
    st.error(f'CSV validation failed: {e}'); st.stop()
if df is None: st.stop()
st.dataframe(df, hide_index=True)
jd = st.text_area('Job description (optional)', help='Leave blank for filter-only results. Enter a job description for AI scoring and justifications.')
minimum = st.number_input('Minimum years of experience', min_value=0.0, value=0.0, step=0.5)
degree = st.selectbox('Required degree', ['Any']+sorted(df.degree.unique().tolist()))
category = st.selectbox('Experience category (optional)', ['Any', 'Zero experience', 'Experienced'])
manual_skills = st.text_input('Required skills (optional)', placeholder='Python, SQL', help='Comma-separated skills; all entered skills must be present.')
if 'candidate_type' in df.columns:
    candidate_type = st.selectbox('Candidate type (optional)', ['Any', 'Student', 'Fresher', 'Experienced', 'Unknown'])
else:
    candidate_type = 'Any'
    st.caption('Student-status filtering is unavailable in this CSV. Add an optional candidate_type column to enable it. Zero experience does not prove student status.')
eligible = filter_candidates(df, minimum, degree, category, re.split(r'[,;]', manual_skills), candidate_type)
st.caption('AI matching' if jd.strip() else 'Filter-only mode: no API key or job description required.')
import hashlib
signature = hashlib.sha256((df.to_csv(index=False)+jd+str(minimum)+degree+category+manual_skills+candidate_type).encode()).hexdigest()
if st.session_state.get('signature') != signature:
    st.session_state.pop('results', None)
    st.session_state.pop('manual_results', None)
st.metric('Eligible candidates',len(eligible))
if st.button('Generate shortlist'):
    st.session_state.pop('results',None)
    st.session_state.pop('manual_results', None)
    if eligible.empty: st.warning('No eligible candidates.'); st.stop()
    if not jd.strip():
        st.session_state.signature = signature
        st.session_state.manual_results = eligible.copy()
    else:
        key = os.getenv('GROQ_API_KEY')
        if not key:
            try: key=st.secrets['GROQ_API_KEY']
            except Exception: pass
        if not key: st.error('Configure GROQ_API_KEY.'); st.stop()
        client=Groq(api_key=key, timeout=30, max_retries=1)
        try:
            req=ask(client,'skill_extraction.txt',{'job_description':jd})
            req={k:skills_list(req[k]) for k in ['must_have_skills','nice_to_have_skills']}
            if not any(req.values()): st.warning('No clear skills in job description.'); st.stop()
            req['nice_to_have_skills']=[x for x in req['nice_to_have_skills'] if x not in req['must_have_skills']]
            results=[]; cache={}; failures=[]
            progress=st.progress(0)
            for i, row in enumerate(eligible.to_dict('records')):
                fingerprint=tuple(row[k] for k in ['skills','experience_years','projects','certifications'])
                for attempt in range(3):
                    try:
                        if fingerprint not in cache: cache[fingerprint]=evaluate(client,row,req)
                        results.append({'candidate_id':row['candidate_id'],**cache[fingerprint]})
                        break
                    except Exception as exc:
                        reason = evaluation_error(exc)
                        if attempt == 2 or getattr(exc, 'status_code', None) in (400, 401, 403, 404):
                            failures.append({'candidate_id':row['candidate_id'], 'reason':reason})
                            break
                        delay = 2 ** (attempt + 1)
                        headers = getattr(getattr(exc, 'response', None), 'headers', {})
                        try: delay = max(delay, float(headers.get('retry-after', 0)))
                        except (TypeError, ValueError): pass
                        time.sleep(min(delay, 60))
                progress.progress((i+1)/len(eligible))
            if not results:
                st.error('No valid AI evaluations. Check the failure reasons below.')
                st.dataframe(pd.DataFrame(failures), hide_index=True)
                st.stop()
            st.session_state.signature = signature
            st.session_state.results=(pd.DataFrame(results).sort_values(['score','candidate_id'],ascending=[False,True]),req,failures)
        except Exception: st.error('Skill extraction failed. Check API configuration, model availability and response validity.')
if 'results' in st.session_state:
    ranked,req,failures=st.session_state.results
    if failures:
        st.warning(f"{len(failures)} evaluations failed after retries. Shortlist is incomplete; do not treat missing candidates as rejected.")
        st.dataframe(pd.DataFrame(failures), hide_index=True)
    st.subheader('Results from last successful evaluation')
    st.write(req)
    st.metric('Average match score',round(ranked.score.mean(),2))
    visible = ranked.drop(columns=['missing_skills'], errors='ignore')
    st.dataframe(visible, hide_index=True)
    with st.expander('Missing skills — optional assignment audit'):
        st.caption('Calculated locally, not generated by AI.')
        st.dataframe(ranked[['candidate_id','missing_skills']], hide_index=True)
    if len(ranked)>=2:
        ids=ranked.candidate_id.tolist()
        a,b=st.columns(2)
        for col, label, index in [(a,'Candidate A',0),(b,'Candidate B',1)]:
            with col:
                selected=st.selectbox(label,ids,index=index)
                st.write(df[df.candidate_id==selected].iloc[0].to_dict())
                st.write(visible[visible.candidate_id==selected].iloc[0].to_dict())
    st.warning('Review all AI claims against the source records before making decisions.')

if 'manual_results' in st.session_state:
    matching = st.session_state.manual_results
    st.success(f'{len(matching)} matching candidates found.')
    st.subheader('Filter-only shortlist')
    st.caption('No AI scores or rankings generated. Results meet the selected filters only.')
    st.dataframe(matching, hide_index=True)
    if len(matching) >= 2:
        ids = matching.candidate_id.tolist()
        a, b = st.columns(2)
        for col, label, index in [(a, 'Compare candidate A', 0), (b, 'Compare candidate B', 1)]:
            with col:
                selected = st.selectbox(label, ids, index=index)
                st.write(matching[matching.candidate_id == selected].iloc[0].to_dict())
