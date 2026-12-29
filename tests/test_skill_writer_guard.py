"""Pure control boundary tests, no third-party action, provider or ref access.

This is a non-operational model, not an enabled writer or an approval.
"""
from pathlib import Path
import unittest
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Request:
    owner:int; actor:int; association:str; edited:bool; pr:int; head:str; base:str; digest:str; exact_command:bool
@dataclass(frozen=True)
class Approval:
    pr:int; head:str; base:str; digest:str; reviewer:str; author:str; expires:int; native_verified:bool
def decide(r,a,actual,receipt_state,now):
    if (r.actor!=r.owner or r.association!='OWNER' or r.edited or not r.exact_command
        or (r.pr,r.head,r.base,r.digest)!=(a.pr,a.head,a.base,a.digest)
        or actual!=(r.pr,r.head,r.base,r.digest) or a.reviewer==a.author
        or not a.native_verified or now>=a.expires):return 'hold'
    if receipt_state=='complete':return 'verified-noop'
    if receipt_state!='none':return 'hold'
    return 'reserve-before-cas'
class Test(unittest.TestCase):
 def setUp(self):
  self.r=Request(7858578,7858578,'OWNER',False,1,'h','b','d',True);self.a=Approval(1,'h','b','d','independent','author',100,True);self.actual=(1,'h','b','d')
 def check(self,r=None,a=None,actual=None,state='none',now=99):
  return decide(r or self.r,a or self.a,self.actual if actual is None else actual,state,now)
 def test_positive(self):self.assertEqual(self.check(),'reserve-before-cas')
 def test_foreign_actor(self):self.assertEqual(self.check(r=replace(self.r,actor=2)),'hold')
 def test_foreign_association(self):self.assertEqual(self.check(r=replace(self.r,association='CONTRIBUTOR')),'hold')
 def test_edited_or_ambiguous_request(self):
  for r in (replace(self.r,edited=True),replace(self.r,exact_command=False)):self.assertEqual(self.check(r=r),'hold')
 def test_stale_ref(self):self.assertEqual(self.check(actual=(1,'new','b','d')),'hold')
 def test_wrong_digest(self):self.assertEqual(self.check(a=replace(self.a,digest='other')),'hold')
 def test_missing_native(self):self.assertEqual(self.check(a=replace(self.a,native_verified=False)),'hold')
 def test_self_review(self):self.assertEqual(self.check(a=replace(self.a,reviewer='author')),'hold')
 def test_expired(self):self.assertEqual(self.check(now=100),'hold')
 def test_uncertain(self):
  for s in ('reserved','partial','uncertain'):self.assertEqual(self.check(state=s),'hold')
 def test_complete(self):self.assertEqual(self.check(state='complete'),'verified-noop')
class WorkflowHold(unittest.TestCase):
 def test_no_automatic_external_optimizer_workflows(self):
  root=Path(__file__).resolve().parents[1]
  for name in ('skill-optimize-apply.yml','skill-preview.yml'):
   path=root/'.github'/'workflows'/name
   self.assertFalse(path.exists() or path.is_symlink(),name+' must remain held')
if __name__=='__main__':unittest.main()
