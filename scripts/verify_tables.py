"""Run from any directory using Python 3.9+ and the standard library."""
import csv,math,sys
from collections import defaultdict
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data'/name).open(encoding='utf-8',newline='') as stream:
        yield from csv.DictReader(stream)
def check(condition,detail):
    if not condition: raise ValueError(detail)
def write(name,rows):
    (root/'results').mkdir(exist_ok=True)
    with (root/'results'/name).open('w',encoding='utf-8',newline='') as stream:
        csv.writer(stream,lineterminator='\n').writerows(rows)
def byid(name):
    rows=list(read(name))
    data={row['FIPS']:row for row in rows}
    check(len(data)==len(rows)==3106,name)
    return data
data=byid('counties.csv')
folds=byid('folds.csv')
designs=('County','State','Block')
outcomes=('case_rate','death_rate')
check(set(data)==set(folds),'FIPS mismatch')
states=defaultdict(set)
for f,row in data.items():
    check(len(f)==5 and f.isdigit(),'Invalid FIPS')
    states[row['state_name']].add(folds[f]['State'])
    pop=int(row['total_population'])
    for k,field in zip(outcomes,('covid_19_confirmed_cases','covid_19_deaths')):
        check(math.isclose(100000*int(row[field])/pop,float(row[k])),(f,k))
check(len(states)==48 and all(len(s)==1 for s in states.values()),'Invalid state split')
for d in designs:
    check({r[d] for r in folds.values()}==set('12345'),d)
models=['Boosted_SAR','Boosted_SEM','Random_Forest','XGBoost','GB','SAR','SEM','OLS']
seen=set()
errors=defaultdict(list)
bias=defaultdict(list)
gain=defaultdict(list)
for r in read('predictions.csv'):
    f,d,k=r['FIPS'],r['design'],r['outcome']
    key=(f,d,k)
    check(key not in seen and k in outcomes and d in designs,key)
    seen.add(key)
    y=float(r['observed'])
    check(math.isclose(y,float(data[f][k]),abs_tol=1e-8),key)
    for m in models:
        err=float(r[m])-y
        errors[m,k,d].append(abs(err))
        bias[m,k,d].append(err)
    for m in ['SAR','SEM']:
        delta=abs(float(r['Ref_'+m])-y)-abs(float(r['Boosted_'+m])-y)
        gain[m,k,d].append((delta,int(data[f]['total_population'])))
check(len(seen)==18636,'Unexpected number of predictions')
def mean(values):
    return math.fsum(values)/len(values)
t2=[['model']+[k+'_'+d for k in outcomes for d in designs]]
s3=[['outcome','design','model','mean_signed_error']]
for m in models:
    t2.append([m]+[format(mean(errors[m,k,d]),'.1f' if k=='case_rate' else '.2f') for k in outcomes for d in designs])
    for k in outcomes:
        for d in designs:
            s3.append([k,d,m,format(mean(bias[m,k,d]),'.1f' if k=='case_rate' else '.2f')])
t3=[['outcome','model','equal_county','population_weighted']]
for k in outcomes:
    for m in ('SAR','SEM'):
        rows=gain[m,k,'Block']
        equal=mean([v for v,w in rows])
        weighted=math.fsum(v*w for v,w in rows)/sum(w for v,w in rows)
        t3.append([k,'Boosted_'+m,format(equal,'.2f'),format(weighted,'.2f')])
write('table2.csv',t2)
write('table3.csv',t3)
write('signed_errors.csv',s3)
print('Checked 3,106 counties and 18,636 predictions. Wrote three summaries in results/.')
