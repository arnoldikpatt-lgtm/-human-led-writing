"""Summarize consented coded pilot records locally. No network calls."""
import argparse,json,statistics
from collections import Counter,defaultdict
from pathlib import Path

STATUSES={'completed','skipped_by_design','skipped_by_participant','blocked','abandoned','pending'}
def summarize(records, include_synthetic=False):
    eligible=[r for r in records if r.get('consent') is True and r.get('withdrawn') is False and (include_synthetic or r.get('synthetic') is False)]
    ids=[r['participant_id'] for r in eligible]
    if len(ids)!=len(set(ids)): raise ValueError('duplicate participant ID')
    stages=defaultdict(Counter);pairs=[]
    for r in eligible:
        seen=set()
        for s in r.get('stages',[]):
            name=s['stage'];status=s['status']
            if name in seen: raise ValueError('duplicate stage per participant')
            if status not in STATUSES: raise ValueError('invalid stage status')
            seen.add(name);stages[name][status]+=1;stages[name]['reported']+=1
            if s.get('struggled') is True: stages[name]['struggled']+=1
            if isinstance(s.get('struggled'),bool): stages[name]['struggle_answered']+=1
        for k in ('baseline_score','followup_score','feedback_usefulness','voice_preservation','control'):
            v=r.get(k)
            if v is not None and (isinstance(v,bool) or not isinstance(v,(int,float)) or not 1<=v<=5):raise ValueError('invalid rating: '+k)
        a,b=r.get('baseline_score'),r.get('followup_score')
        if a is not None and b is not None: pairs.append(b-a)
    def bool_measure(k):return {'yes':sum(r.get(k) is True for r in eligible),'answered':sum(isinstance(r.get(k),bool) for r in eligible)}
    def rating(k):
        vals=[r[k] for r in eligible if r.get(k) is not None]
        return {'n':len(vals),'median':statistics.median(vals) if vals else None}
    return {'eligible':len(eligible),'excluded':len(records)-len(eligible),'completion':bool_measure('completed'),'setup_help':bool_measure('setup_help'), 'stages':{k:dict(v) for k,v in sorted(stages.items())},'ratings':{k:rating(k) for k in ('feedback_usefulness','voice_preservation','control')},'paired_unaided_scores':{'n':len(pairs),'missing':len(eligible)-len(pairs),'median_change':statistics.median(pairs) if pairs else None,'improved':sum(x>0 for x in pairs),'unchanged':sum(x==0 for x in pairs),'declined':sum(x<0 for x in pairs)},'synthetic_included':include_synthetic,'caution':'Exploratory, no causal inference. Review disclosure risk before publication.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path);p.add_argument('--include-synthetic',action='store_true');a=p.parse_args()
    records=[json.loads(x) for x in a.file.read_text(encoding='utf-8').splitlines() if x.strip()]
    print(json.dumps(summarize(records,a.include_synthetic),indent=2))
