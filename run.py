"""Filter evidence-backed edges and return the induced endpoint records."""
import json, sys
from pathlib import Path

def query(g):
    nodes, seen, result = {}, set(), []
    for kind in ('nodes','edges'):
        for r in g[kind]:
            k = r['id']
            if not k or k in seen or not r['evidence']:
                raise ValueError(f'{k}: duplicate id or no evidence')
            seen.add(k)
            for e in r['evidence']:
                s,p,q = e['source_id'],e['paragraph_id'],e['quote']
                if not q.strip() or q not in g['sources'][s][p] or not e['strength']:
                    raise ValueError(f'{k}: check {s}/{p}')
            if kind == 'nodes':
                nodes[k] = r
            else:
                a,b = nodes[r['from']], nodes[r['to']]
                if not r.get('relation') or not r.get('conditions'):
                    raise ValueError(k+': missing relation or scope')
                schema=g.get('schema',{})
                if schema and [a['type'],b['type']] not in schema.get(r['relation'],[]):
                    raise ValueError(k+': direction or type violates schema')
                for e in r['evidence']:
                    for n in (a,b):
                        if not any(m['source_id']==e['source_id'] for m in n['evidence']):
                            raise ValueError(k+': endpoint absent from source')
    covered={e['source_id'] for edge in g['edges'] for e in edge['evidence']}
    missing=set(g.get('required_sources',[]))-covered
    if missing:
        raise ValueError('no supported edges in '+str(sorted(missing)))
    if len({json.dumps(q['where'],sort_keys=True) for q in g['queries']})<g.get('min_queries',1):
        raise ValueError('insufficient distinct queries')
    for q in g['queries']:
        where = q['where']
        if not where or set(where)-{'from','to','relation','source_id','conditions','node'}:
            raise ValueError('use a nonempty supported filter')
        def match(r, key, v):
            if key=='node':
                return v in (r['from'],r['to'])
            if key=='source_id':
                return any(e['source_id']==v for e in r['evidence'])
            return r[key]==v
        edges = [r for r in g['edges'] if all(match(r,k,v) for k,v in where.items())]
        ids = sorted({r[f] for r in edges for f in ('from','to')})
        result.append(dict(**q, edges=edges, nodes=[nodes[i] for i in ids],
                           status='matched' if edges else 'no supported match'))
    return result

if __name__ == '__main__':
    print(json.dumps(query(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))), ensure_ascii=False, indent=2))
