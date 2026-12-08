import json, os
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).parent
COLS = ['candidate_id', 'degree', 'experience_years', 'skills', 'projects', 'certifications']
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

def validate(source):
    df = pd.read_csv(source, dtype=str).fillna('')
    df.columns = df.columns.str.strip().str.lower()
    allowed = set(COLS) | {'candidate_type'}
    if set(df.columns)-allowed:
        raise ValueError('Unexpected columns (personal information is prohibited): '+', '.join(set(df.columns)-allowed))
    if set(COLS)-set(df.columns):
        raise ValueError('Missing columns: '+', '.join(set(COLS)-set(df.columns)))
    if df.empty: raise ValueError('CSV is empty.')
    df = df[COLS + (['candidate_type'] if 'candidate_type' in df.columns else [])].copy()
    if 'candidate_type' in df:
        df['candidate_type'] = df['candidate_type'].str.strip().str.lower().replace('', 'unknown')
        if not df['candidate_type'].isin(['student', 'fresher', 'experienced', 'unknown']).all():
            raise ValueError('candidate_type must be Student, Fresher, Experienced or Unknown.')
    df['candidate_id'] = df['candidate_id'].str.strip()
    if not df['candidate_id'].str.fullmatch(r'C-\d+').all() or df.candidate_id.duplicated().any():
        raise ValueError('Use unique anonymous IDs in C-001 format.')
    df['experience_years'] = pd.to_numeric(df.experience_years, errors='coerce')
    if df.experience_years.isna().any() or not df.experience_years.between(0,80).all():
        raise ValueError('Invalid experience values.')
    if df['degree'].str.strip().eq('').any(): raise ValueError('Missing degree.')
    return df

def ask(client, filename, payload):
    response = client.chat.completions.create(model=os.getenv("GROQ_MODEL", MODEL), temperature=0, response_format={'type':'json_object'}, messages=[{'role':'system','content':(ROOT/'prompts'/filename).read_text()},{'role':'user','content':json.dumps(payload)}])
    return json.loads(response.choices[0].message.content)

def skills_list(value):
    if not isinstance(value,list) or any(not isinstance(x,str) or not x.strip() for x in value): raise ValueError('Invalid skills list.')
    return list(dict.fromkeys(x.strip().lower() for x in value))

def evaluate(client, row, requirements):
    profile = {k:row[k] for k in ['skills','experience_years','projects','certifications']}
    out = ask(client,'candidate_scoring.txt',{'requirements':requirements,'profile':profile})
    score = out['score']
    if type(score) not in (int,float) or not 0<=score<=100: raise ValueError('Invalid score.')
    matched = skills_list(out['matched_skills'])
    required = set(requirements['must_have_skills']+requirements['nice_to_have_skills'])
    if not set(matched).issubset(required): raise ValueError('Invalid matched skills.')
    missing = sorted(required - set(matched))
    justification = out['justification']
    if not isinstance(justification,list) or len(justification)!=2 or any(not isinstance(x,str) or not x.strip() for x in justification): raise ValueError('Expected two justification lines.')
    return {'score':score,'matched_skills':', '.join(matched),'missing_skills':', '.join(missing),'justification':'\n'.join(justification)}


def filter_candidates(df, minimum=0, degree='Any', category='Any', required_skills=None, candidate_type='Any'):
    result = df[df.experience_years >= minimum]
    if degree != 'Any':
        result = result[result.degree == degree]
    if category == 'Zero experience':
        result = result[result.experience_years == 0]
    elif category == 'Experienced':
        result = result[result.experience_years > 0]
    if candidate_type != 'Any':
        if 'candidate_type' not in result:
            raise ValueError('Candidate type requires an optional candidate_type column.')
        result = result[result.candidate_type == candidate_type.lower()]
    if required_skills:
        wanted = {x.strip().casefold() for x in required_skills if x.strip()}
        result = result[result.skills.map(lambda value: wanted.issubset({x.strip().casefold() for x in value.split(';')}))]
    return result


def evaluation_error(exc):
    status = getattr(exc, 'status_code', None)
    if status == 429: return 'API rate limit reached'
    if status in (401, 403): return 'API authentication or permission error'
    if status in (400, 404): return 'Invalid API request or unavailable model'
    if status and status >= 500: return 'API server error'
    if isinstance(exc, json.JSONDecodeError): return 'Invalid JSON response'
    if isinstance(exc, KeyError): return 'Required AI response field missing'
    if isinstance(exc, ValueError): return 'AI response failed score, skill or justification validation'
    if 'timeout' in type(exc).__name__.lower(): return 'API request timed out'
    return 'Evaluation failed: ' + type(exc).__name__
