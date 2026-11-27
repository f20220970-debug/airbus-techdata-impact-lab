import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(__file__))); import run
def test_every_task_linked():
    o=run.main(); assert o['mod_task_impacts']>0 and o['tasks']==6000
