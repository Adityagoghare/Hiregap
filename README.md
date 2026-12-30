# HireGap

Upload a resume, paste a job description, see the skill gap, a match score, grounded fixes, a roadmap, interview practice and an application tracker.

## Run (Windows, Mac, Linux). Needs Python 3.10+
```
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000

## Optional: Claude-powered interview questions and feedback
Copy `.env.example` to `.env`, add `ANTHROPIC_API_KEY`, then `pip install python-dotenv`. Without a key everything still works with built-in rules.

## Evaluation
`python -m eval.run_eval` measures skill-extraction precision/recall/F1 and agreement with labeled cases in `data/eval.json`. These 3 cases are SYNTHETIC: replace them with 50+ real, consented pairs labeled by a mentor before quoting any number on your resume.

## How scoring works
Required skills weigh 3, nice-to-have 1. Matched = 1, partial (vague wording like "cloud" instead of AWS) = 0.5, missing = 0. Suggestions are only created for skills the resume already hints at, and each one quotes the resume line it comes from, so the tool never invents experience.

## Structure
`app/skills.py` taxonomy + analysis, `app/parser.py` PDF/DOCX/TXT, `app/llm.py` optional Claude, `app/main.py` API, `static/index.html` UI, `eval/` evaluation.
