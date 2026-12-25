# Hugging Face Agents Course — Unit 3 + Unit 4 Scaffold

Learning scaffold for Thiphees. This is **not** a completed submission:
the core agent logic is marked `TODO (Thiphees)` for you to fill in with tutoring.

Status: Fundamentals of Agents certificate earned 2026-12-24.
Goal: full completion certificate. HF Gradio Spaces now require PRO,
so the plan is local/Colab + a public GitHub code link. Cost target: ₹0.

## Exact checklist

- [x] Unit 1 quiz passed (80%+) — Fundamentals certificate earned
- [ ] Unit 3 use-case assignment: Alfred gala agent (Agentic RAG)
  - [ ] Fill `unit3/retriever.py` TODO: guest-info tool
  - [ ] Fill `unit3/tools.py` TODOs: weather + Hub stats tools
  - [ ] Fill `unit3/app.py` TODO: assemble CodeAgent with all tools
  - [ ] Run it, ask the 4 example queries, screenshot/save outputs
- [ ] Unit 4 final challenge: GAIA agent
  - [ ] Fill `unit4/tools.py` TODOs: search / webpage / file tools
  - [ ] Fill `unit4/agent.py` TODO: build agent + exact-match prompt
  - [ ] Test on 1 random question (`runner.py --random`)
  - [ ] Run all 20, review answers in `answers.json` BEFORE submitting
  - [ ] Score above 30% (aim 7+/20) and submit via `runner.py --submit`
- [ ] Push this folder to a public GitHub repo you create, use that
      link as `agent_code` when submitting, then claim the certificate

## Setup (local or Colab)

```bash
cd hf-agents-course
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r unit3/requirements.txt -r unit4/requirements.txt
cp unit3/.env.example .env   # then edit .env, paste your NEW token
```

Token rules:
- Create a fresh fine-grained token with "Make calls to Inference
  Providers" permission at https://huggingface.co/settings/tokens
- If a token was ever shown in a screenshot/chat, revoke it first.
- Token lives only in `.env` (git-ignored). Never paste it in code,
  chat, or screenshots.
- Use the same HF account that earned the Fundamentals certificate.

Model: `Qwen/Qwen2.5-Coder-32B-Instruct` via `InferenceClientModel`
(free HF inference credits; watch usage, don't loop endlessly).

## Run tests (no token needed)

```bash
python -m pytest tests/ -q
```

## Run Unit 3 (after TODOs)

```bash
cd unit3 && python app.py "Tell me about Lady Ada Lovelace"
```

## Run Unit 4 (after TODOs)

```bash
cd unit4
python runner.py --random          # 1 practice question, no submission
python runner.py --all             # 20 questions -> answers.json, no submission
python runner.py --submit --username Thiphees --agent-code <your-github-url>
```

`--submit` is the only step that sends anything to the course scorer.
Review `answers.json` first. Answers are exact-match: bare answer only,
no "FINAL ANSWER:" prefix, no extra sentence.

## GitHub (you do this part)

1. Create a public repo, e.g. `hf-agents-course`, on github.com.
2. Push this folder (`.env` is git-ignored — verify before pushing).
3. Use the repo URL as `--agent-code`.
