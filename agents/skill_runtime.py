import json,pathlib,sys,datetime
IDX=pathlib.Path.home()/'phoenix-core/runtime/SKILL_INDEX.json'
LOG=pathlib.Path.home()/'phoenix-core/runtime/skill_activations.log'
def load(): return json.loads(IDX.read_text())
def activate(query,top=3):
    q=[w.lower() for w in query.split() if len(w)>2]; scored=[]
    for s in load():
        score=sum(5 if w in s['name'].lower() else 2 if w in s['description'].lower() else 0 for w in q)
        if score: scored.append((score,s))
    scored.sort(key=lambda x:-x[0]); hits=scored[:top]
    with LOG.open('a') as f: f.write(f"{datetime.datetime.now().isoformat()} {query} -> {[(s['name'],sc) for sc,s in hits]}\n")
    return hits
def context(query,top=3):
    out=[]
    for score,s in activate(query,top):
        body=pathlib.Path(s['path']).read_text(errors='ignore')[:2000]
        out.append(f"## SKILL {s['name']} score={score}\n{body}")
    return "\n\n".join(out)
if __name__=='__main__':
    q=' '.join(sys.argv[1:]) or 'x402 payment'
    for score,s in activate(q): print(f"ACTIVATE {s['name']} score={score}")
    print('---CONTEXT BYTES',len(context(q)))
