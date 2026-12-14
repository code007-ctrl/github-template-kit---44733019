import unittest
from io import StringIO
from unittest.mock import patch
from core import validate, filter_candidates, skills_list, evaluate, ROOT

class Tests(unittest.TestCase):
    def setUp(self):
        self.df = validate(ROOT / 'data/candidates.csv')
        self.row = self.df.iloc[0].to_dict()
        self.req = {'must_have_skills':['python'], 'nice_to_have_skills':['sql']}
        self.good = {'score':80,'matched_skills':['python'],'justification':['Python evidence.','Relevant skill evidence.']}
    def csv(self, df): return StringIO(df.to_csv(index=False))
    def test_sample(self): self.assertEqual(len(self.df),40)
    def test_empty(self):
        with self.assertRaises(ValueError): validate(self.csv(self.df.iloc[:0]))
    def test_missing(self):
        with self.assertRaises(ValueError): validate(self.csv(self.df.drop(columns='skills')))
    def test_private(self):
        for col in ['name','age','gender','photo']:
            with self.assertRaises(ValueError): validate(self.csv(self.df.assign(**{col:'x'})))
    def test_duplicate(self):
        df=self.df.copy(); df.loc[1,'candidate_id']=df.loc[0,'candidate_id']
        with self.assertRaises(ValueError): validate(self.csv(df))
    def test_experience(self):
        df=self.df.copy(); df.loc[0,'experience_years']=-1
        with self.assertRaises(ValueError): validate(self.csv(df))
    def test_filter(self): self.assertTrue((filter_candidates(self.df,2,'Any').experience_years>=2).all())
    def test_degree(self): self.assertTrue((filter_candidates(self.df,0,self.row['degree']).degree==self.row['degree']).all())
    def test_no_eligible(self): self.assertTrue(filter_candidates(self.df,99,'Any').empty)
    def test_skills(self): self.assertEqual(skills_list([' Python ','python']),['python'])
    def test_bad_skills(self):
        with self.assertRaises(ValueError): skills_list('python')
    def test_mock_valid(self):
        with patch('core.ask',return_value=self.good) as call:
            self.assertEqual(evaluate(None,self.row,self.req)['score'],80)
            self.assertEqual(set(call.call_args.args[2]['profile']),{'skills','experience_years','projects','certifications'})
    def test_missing_computed_locally(self):
        with patch('core.ask', return_value=self.good):
            result = evaluate(None,self.row,self.req)
            self.assertEqual(result['missing_skills'],'sql')
            self.assertEqual(result['matched_skills'],'python')
    def test_mock_score(self):
        with patch('core.ask',return_value={**self.good,'score':101}):
            with self.assertRaises(ValueError): evaluate(None,self.row,self.req)
    def test_mock_coverage(self):
        with patch('core.ask',return_value={**self.good,'matched_skills':['unrequested']}):
            with self.assertRaises(ValueError): evaluate(None,self.row,self.req)
    def test_mock_justification(self):
        with patch('core.ask',return_value={**self.good,'justification':['only one']}):
            with self.assertRaises(ValueError): evaluate(None,self.row,self.req)
    def test_optional_type_absent(self):
        self.assertEqual(len(validate(self.csv(self.df.drop(columns='candidate_type')))),40)
    def test_optional_type(self):
        result=filter_candidates(self.df,candidate_type='Student')
        self.assertTrue((result.candidate_type=='student').all())
    def test_zero_experience(self):
        self.assertTrue((filter_candidates(self.df,category='Zero experience').experience_years==0).all())
    def test_manual_skills(self):
        result=filter_candidates(self.df,required_skills=['Python'])
        self.assertGreater(len(result),0)
        self.assertTrue(result.skills.map(lambda x:'python' in x.lower().split(';')).all())
    def test_no_filters(self):
        self.assertEqual(len(filter_candidates(self.df)),40)
if __name__=='__main__': unittest.main()
