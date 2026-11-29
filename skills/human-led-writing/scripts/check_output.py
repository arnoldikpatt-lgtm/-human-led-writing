"""Deterministic checks only. Sentence count is a heuristic, not a linguistic parser."""
import argparse, json, re
from pathlib import Path

def check(text, *, max_words=None, min_sentences=None, max_sentences=None, forbidden=(), required=()):
    words=len(re.findall(r"\b[^\W_]+(?:['’\-][^\W_]+)*\b", text))
    # Periods in abbreviations/decimals can lead to ambiguous counts.
    sentences=len([s for s in re.split(r"(?<=[.!?])(?:[\"”’)]*)\s+", text.strip()) if re.search(r"\w", s)])
    errors=[]
    if max_words is not None and words>max_words: errors.append('word limit exceeded')
    if min_sentences is not None and sentences<min_sentences: errors.append('below sentence minimum (heuristic)')
    if max_sentences is not None and sentences>max_sentences: errors.append('above sentence maximum (heuristic)')
    for term in forbidden:
        if term in text: errors.append('forbidden literal: '+repr(term))
    for term in required:
        if term not in text: errors.append('missing required literal: '+repr(term))
    return {'passed': not errors, 'words':words,'sentences_heuristic':sentences,'errors':errors,
            'limitations':'Review sentence boundaries, evidence, meaning, policy, and quality manually.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path)
    for arg in ('max-words','min-sentences','max-sentences'):p.add_argument('--'+arg,type=int)
    p.add_argument('--forbid',action='append',default=[]);p.add_argument('--require',action='append',default=[])
    a=p.parse_args()
    if any(v is not None and v<0 for v in (a.max_words,a.min_sentences,a.max_sentences)):p.error('limits must be nonnegative')
    if a.min_sentences is not None and a.max_sentences is not None and a.min_sentences>a.max_sentences:p.error('minimum exceeds maximum')
    result=check(a.file.read_text(encoding='utf-8'),max_words=a.max_words,min_sentences=a.min_sentences,max_sentences=a.max_sentences,forbidden=a.forbid,required=a.require)
    print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(0 if result['passed'] else 1)
