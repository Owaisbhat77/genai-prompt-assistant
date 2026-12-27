"""Study Notes Summarizer - a small GenAI/prompt-engineering toolkit that works WITHOUT any API key.
Instead of calling an LLM, the default mode uses a simple extractive method locally:
score sentences by how often their important words appear, pick the top ones, keep the order.
There is also a prompt builder: give it your notes and it returns a ready-to-paste prompt you can
use with any free chatbot. That was my actual use case - I wanted good prompts, not another API bill.

Usage:
  python summarizer.py --file examples/sample_notes.txt --sentences 3
  python summarizer.py --file examples/sample_notes.txt --make-prompt
"""
import re, argparse, collections, json
STOP=set("the a an and or of to in is are was were for on with as by at from this that it its be been being have has had will would can could should may might do does did not no yes if then else when while".split())
def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.replace("\n"," ")) if len(s.strip())>20]
def summarize(text, k=3):
    sents=split_sentences(text)
    words=[w.lower() for w in re.findall(r"[a-zA-Z]{3,}", text) if w.lower() not in STOP]
    freq=collections.Counter(words)
    scored=[]
    for i,s in enumerate(sents):
        sw=[w.lower() for w in re.findall(r"[a-zA-Z]{3,}", s) if w.lower() not in STOP]
        scored.append((i, sum(freq[w] for w in sw)/max(len(sw),1)))
    top=sorted(sorted(scored, key=lambda x:-x[1])[:k])
    return [sents[i] for i,_ in top]
def key_terms(text, k=8):
    words=[w.lower() for w in re.findall(r"[a-zA-Z]{3,}", text) if w.lower() not in STOP]
    return [w for w,_ in collections.Counter(words).most_common(k)]
def build_prompt(text, style="exam notes"):
    tpl=json.load(open("prompts/prompt_templates.json"))[style]
    return tpl.replace("{{NOTES}}", text.strip())
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--file",required=True); ap.add_argument("--sentences",type=int,default=3)
    ap.add_argument("--make-prompt",action="store_true"); ap.add_argument("--style",default="exam notes")
    a=ap.parse_args(); text=open(a.file).read()
    if a.make_prompt:
        print(build_prompt(text,a.style))
    else:
        print("KEY TERMS:", ", ".join(key_terms(text)))
        print("\nSUMMARY:")
        for s in summarize(text,a.sentences): print("-", s)
