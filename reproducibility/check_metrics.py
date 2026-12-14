"""Recalculate selected report metrics from distributed CSVs, no private data needed."""
import csv, statistics, sqlite3
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'data'
def read(n):
    with (D/(n+'.csv')).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
a=read('observations'); assert len(a)==1746
assert len({(x['member_sha256'],x['row_no']) for x in a})==1746
assert len({x['payload_sha256'] for x in a})==1669
print('Observations:',len(a))
r=read('r14_matched_requests'); assert len(r)==10
means={p:statistics.mean(float(x['engine_predicted_tps']) for x in r if x['profile']==p) for p in {x['profile'] for x in r}}
print('R14 means:',means)
print('9B cap association (%):',(means['r14-qwen35-fast-p140']/means['r14-qwen35-fast-p120']-1)*100)
k={x['profile']:x for x in read('r21_experimental_kt')}
print('Experimental KT speedup:',float(k['control']['warm_median_seconds'])/float(k['wrap48']['warm_median_seconds']))
for x in read('r10_placement_retrieval_requests'):
    if x['test'].startswith('retrieval'): print(x['context'], 'prompt tokens', x['prompt_tokens'], 'occupancy (%)',100*int(x['prompt_tokens'])/int(x['context']))
q=read('historical_reasoning_requests')
for p in sorted({x['model'] for x in q}):
    rows=[x for x in q if x['model']==p]; print(p, {g:sum(x['original_grade']==g for x in rows) for g in ['PASS','FAIL','REVIEW']},'median seconds',statistics.median(float(x['recorded_elapsed_s']) for x in rows))
with sqlite3.connect(f'file:{D / "NightLab-Public.sqlite"}?mode=ro', uri=True) as db:
    assert db.execute('pragma integrity_check').fetchone()[0]=='ok'
    assert db.execute('select count(*) from observations').fetchone()[0]==1746
print('PASS: selected arithmetic and integrity checks')
