#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hashtagforge - Title + hashtag sets matched to platform, not keyword stuffing.
Zero dependencies (Python 3.9+ stdlib). Offline demo needs no key.
LLM mode uses YOUR key from HASHTAGFORGE_API_KEY (env only, never printed).
"""

import argparse, json, os, sys, urllib.error, urllib.request
def llm(prompt, env):
    key=os.environ.get(env+"_API_KEY","")
    if not key: raise SystemExit(f"error: {env}_API_KEY is not set. Set your own key, or run with --offline.")
    base=os.environ.get(env+"_BASE_URL","https://api.openai.com/v1").rstrip("/")
    model=os.environ.get(env+"_MODEL","gpt-4o-mini")
    payload=json.dumps({"model":model,"messages":[{"role":"system","content":"Follow the method exactly. No invented facts."},{"role":"user","content":prompt}],"temperature":0.7}).encode("utf-8")
    req=urllib.request.Request(base+"/chat/completions",data=payload,headers={"Content-Type":"application/json","Authorization":"Bearer "+key},method="POST")
    try:
        with urllib.request.urlopen(req,timeout=60) as r: body=json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e: raise SystemExit(f"error: API HTTP {e.code}: {e.read().decode('utf-8',errors='replace')[:300]}")
    except urllib.error.URLError as e: raise SystemExit(f"error: cannot reach {base}: {e.reason}")
    try: return body["choices"][0]["message"]["content"].strip()
    except Exception: raise SystemExit("error: unexpected API response shape")
def read_input(args):
    if getattr(args,"input",None):
        with open(args.input,encoding="utf-8",errors="replace") as f: return f.read().strip()
    return (getattr(args,"text","") or "").strip()

import re,collections
STOP=set("the a an and or of to in for on with my i you how why what is are this that was were been has have had will would can could should into from over under more most other some such only also just".split())
def offline(text,a):
    words=[w.lower() for w in re.findall(r"[A-Za-z][a-z]{2,}",text) if w.lower() not in STOP]
    top=[w for w,_ in collections.Counter(words).most_common(9)]
    tags=["#"+w for w in top]
    return {"title":text[:80],"platform":a.platform,"broad":tags[:2],"niche":tags[2:5],"intent":tags[5:8]}
def prompt(text,a): return f"Pair one honest title with layered hashtags (broad/niche/intent) sized for {a.platform}. No tag the content cannot cash, no keyword stuffing. Content: {text[:4000]}"

def main():
    p=argparse.ArgumentParser(description="hashtagforge")
    p.add_argument("text",nargs="?",default="")
    p.add_argument("--input"); p.add_argument("--offline",action="store_true")
    p.add_argument("--dry-run",action="store_true"); p.add_argument("--format",choices=["text","json"],default="text")
    p.add_argument("--output")
    p.add_argument("--platform",default="general")
    a=p.parse_args(); text=read_input(a)
    if not text: raise SystemExit("error: give text or --input FILE")
    if a.dry_run: print(prompt(text,a)); return
    result=offline(text,a) if a.offline else {"result":llm(prompt(text,a),"HASHTAGFORGE")}
    out=json.dumps(result,ensure_ascii=False,indent=2) if a.format=="json" or a.offline else result["result"]
    if a.output:
        with open(a.output,"w",encoding="utf-8") as f: f.write(out+"\n")
    else: print(out)
if __name__=="__main__": main()
