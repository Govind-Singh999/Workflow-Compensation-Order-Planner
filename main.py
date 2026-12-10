'Plan deterministic reverse dependency compensation for completed workflow tasks and identify blocked rollback paths.'
import argparse
import json
import math
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit


def schema(v, keys):
    if not isinstance(v, dict) or set(v) != set(keys):
        raise ValueError('unexpected fields')


def integer(v, low=0, high=10**9):
    if type(v) is not int or not low <= v <= high:
        raise ValueError('integer outside bounds')
    return v


def items(v, limit=10000):
    if not isinstance(v, list) or len(v)>limit:
        raise ValueError('invalid bounded list')
    return v


def label(v):
    if not isinstance(v,str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}',v):
        raise ValueError('invalid identifier')
    return v


def day(v):
    if not isinstance(v,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',v):
        raise ValueError('invalid date')
    return date.fromisoformat(v)


def run(p):
    schema(p,['tasks','completed']); graph={}; undo={}
    for row in items(p['tasks'],1000):
        schema(row,['id','depends_on','compensatable']); k=label(row['id']); ds=[label(v) for v in items(row['depends_on'],1000)]
        if k in graph or len(ds)!=len(set(ds)) or type(row['compensatable']) is not bool: raise ValueError('invalid task')
        graph[k]=set(ds); undo[k]=row['compensatable']
    if any(not deps<=graph.keys() for deps in graph.values()): raise ValueError('unknown dependency')
    remaining=set(graph); order=[]
    while remaining:
        ready=sorted(k for k in remaining if not graph[k]&remaining)
        if not ready: raise ValueError('cycle')
        order.extend(ready); remaining.difference_update(ready)
    done=[label(v) for v in items(p['completed'],1000)]; finished=set(done)
    if len(done)!=len(finished) or not finished<=graph.keys() or any(not graph[k]<=finished for k in finished): raise ValueError('invalid completed tasks')
    blocked=set(); plan=[]
    for k in reversed(order):
        if k not in finished: continue
        if not undo[k] or k in blocked:
            blocked.add(k); blocked.update(graph[k])
        else: plan.append(k)
    return {'compensation_order':plan,'blocked':sorted(blocked),'complete_plan':not blocked}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as f:
            data=f.read(2_000_001)
        if len(data)>2_000_000:
            raise ValueError('file too large')
        print(json.dumps(run(json.loads(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')

if __name__=='__main__':
    main()
