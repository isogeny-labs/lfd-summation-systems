import unittest
from copy import deepcopy
from receipt_gate import *

class Controls(unittest.TestCase):
    def setUp(self):
        self.target=b'synthetic target';self.rows=b'synthetic rows'
        self.m={'n':17,'target_index':4,'expected_rows':400,'child_sha256':sha(self.target)}
        self.expected={'r':239,'cofactor':548,'tau':166,'rows':400,'fresh_rank':{'signed':{'columns':119,'rank':115},'frobenius':{'columns':7,'rank':7}}}
        def stage(name): return {'stage':name,'status':'completed','exit_code':0,'wall_seconds':0.1,'child_cpu_seconds':0.1}
        self.receipt={'n':17,'target_index':4,'pipeline_status':'completed','acceptance_status':'parity_passed_rank_receipt_review_pending','stages':[stage(s) for s in ('prepare','collect','rank')],'parity_audit':stage('parity'),'pipeline_wall_seconds':0.4,'pipeline_cpu_seconds':0.3,'authorized_wall_limit_seconds':5.0,'source_sha256':deepcopy(SOURCE_PINS)}
        self.prep=deepcopy(self.m)
        self.collect={'n':17,'base_points':783,'targets_checked':1,'rows_emitted':400,'unordered_pair_attempts':783*784//2,'target_wall':[0.1],'target_cpu':[0.1]}
        self.rank={**self.m,**deepcopy(self.expected),'rows_sha256':sha(self.rows)}
        self.parity={**self.m,'native_sha256':sha(self.rows),'archive_sha256':ROW_SHA[17],'rows':400,'exact_parity':True}
    def run_check(self): return check_metadata(self.receipt,self.prep,self.collect,self.rank,self.parity,self.m,self.expected,self.rows,self.target)
    def reject(self):
        with self.assertRaises(ValueError): self.run_check()
    def test_valid(self): self.assertEqual(self.run_check()['status'],'metadata_verified')
    def test_wrong_rank(self): self.rank['fresh_rank']['signed']['rank']=119;self.reject()
    def test_wrong_rows_digest(self): self.rank['rows_sha256']='0'*64;self.reject()
    def test_target_bytes(self): self.target=b'changed';self.reject()
    def test_wrong_original_target(self): self.rank['target_index']=0;self.reject()
    def test_censored(self): self.receipt['stages'][1]['status']='censored';self.reject()
    def test_missing_stage(self): self.receipt['stages'].pop();self.reject()
    def test_parity_failed(self): self.parity['exact_parity']=False;self.reject()
    def test_over_cap(self): self.receipt['pipeline_wall_seconds']=6.;self.reject()
    def test_source_pin(self): self.receipt['source_sha256']['results.json']='0'*64;self.reject()
    def test_audit_over_cap(self): self.receipt['parity_audit']['wall_seconds']=5.;self.reject()
    def test_wrong_pair_count(self): self.collect['unordered_pair_attempts']+=1;self.reject()
    def test_duplicate_json(self):
        with self.assertRaises(ValueError): read_json(b'{"n":17,"n":19}')
    def test_nonfinite(self):
        with self.assertRaises(ValueError): read_json(b'{"wall":NaN}')
    def test_boolean_exit(self): self.receipt['stages'][0]['exit_code']=False;self.reject()
    def test_unaccounted_stage(self): self.receipt['pipeline_wall_seconds']=0.2;self.reject()
    def test_pooled_native(self): self.collect['targets_checked']=12;self.reject()

if __name__=='__main__': unittest.main()
