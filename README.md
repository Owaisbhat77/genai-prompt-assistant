# GenAI Prompt Assistant - Study Notes Toolkit

A small Generative AI / prompt engineering project I made for my own studies.
It does two useful things, and it works completely without any paid API key:

1. **Local summarizer** - paste your notes, get back the most important sentences and key terms.
   It uses a simple extractive method (word-frequency scoring), written by me in plain Python.
2. **Prompt builder** - it takes your notes and builds a properly structured prompt you can paste
   into any free chatbot, in 4 styles: exam notes, simple explanation, mindmap outline, interview prep.

I kept the local mode honest: it is not an LLM and I am not pretending it is one. The prompt templates
are where the actual prompt-engineering learning is - small changes in instruction wording changed the
output quality a lot when I tested them.

## Tech used
Python (standard library only), Prompt Engineering, basic NLP ideas (token frequency, stopwords, sentence scoring)

## How to run
```bash
# Summarize the sample notes
python summarizer.py --file examples/sample_notes.txt --sentences 3

# Build a ready-to-paste prompt instead
python summarizer.py --file examples/sample_notes.txt --make-prompt --style "mindmap outline"
```
No `pip install` needed. Templates live in `prompts/prompt_templates.json` - add your own style there.

## What I learned
- A good prompt is mostly structure: role, task, format, and length limit. Leaving out the format is the biggest mistake beginners make.
- Extractive summarization is limited (it can only pick existing sentences) but it is fast, free and never makes things up.

## Next step
Add an optional mode that calls a free/open model API when a key is provided, keeping the local mode as the default.

---
Owais Rashid Bhat - BCA (AI & ML), Lovely Professional University
