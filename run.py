"""Airbus Tech-Data Impact Lab (simulated): map design changes (mods / service bulletins) to affected maintenance-manual tasks by ATA chapter and aircraft configuration."""
import numpy as np, pandas as pd, duckdb, json
rng=np.random.default_rng(5)
ATA={21:'Air Conditioning',24:'Electrical Power',27:'Flight Controls',29:'Hydraulic Power',32:'Landing Gear',36:'Pneumatic',49:'APU'}
def make():
    parts=pd.DataFrame({'pn':[f'PN{i:05d}' for i in range(3000)],'ata':rng.choice(list(ATA),3000)})
    tasks=pd.DataFrame({'task_id':[f'AMM-{i:05d}' for i in range(6000)],'ata':rng.choice(list(ATA),6000)})
    tp=tasks.sample(frac=1,random_state=1).assign(pn=rng.choice(parts.pn,6000)).merge(parts,on=['pn','ata'],how='inner')
    tp=pd.concat([tp,tasks.assign(pn=[parts[parts.ata==a].pn.sample(1,random_state=i).iat[0] for i,a in enumerate(tasks.ata)])])[['task_id','pn','ata']].drop_duplicates()
    fleet=pd.DataFrame({'msn':range(1,401),'pre_mod_A':rng.random(400)<.6})
    mods=pd.DataFrame({'mod_id':[f'MOD{i:04d}' for i in range(150)],'pn':rng.choice(parts.pn,150),'applies_pre_mod_A':rng.random(150)<.5})
    return tasks,tp,fleet,mods,parts
def impact(tp,mods,fleet):
    q="""select m.mod_id, t.task_id, t.ata from mods m join tp t using(pn)"""
    imp=duckdb.sql(q).df()
    n_pre=int(fleet.pre_mod_A.sum())
    m=mods.assign(aircraft=np.where(mods.applies_pre_mod_A,n_pre,len(fleet)))
    return imp,m
def main():
    tasks,tp,fleet,mods,parts=make(); imp,m=impact(tp,mods,fleet)
    per_mod=imp.groupby('mod_id').task_id.nunique()
    by_ata=imp.groupby('ata').task_id.nunique().rename(index=ATA).sort_values(ascending=False)
    found=len(imp.drop_duplicates(['mod_id','task_id']))
    out={'tasks':len(tasks),'parts':len(parts),'mods':len(mods),'mod_task_impacts':found,
         'median_tasks_per_mod':float(per_mod.median()),'max_tasks_per_mod':int(per_mod.max()),
         'impacted_tasks_by_ata':by_ata.to_dict(),'aircraft_affected_by_config_split':{'pre_mod_A_only':int((m.applies_pre_mod_A).sum()),'all_400':int((~m.applies_pre_mod_A).sum())}}
    print(json.dumps(out,indent=1)); return out
if __name__=='__main__': main()
