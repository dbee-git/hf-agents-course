"""Fetch GAIA questions and (only when YOU pass --submit) submit.

Nothing is sent to the scorer unless you run with --submit yourself.
"""
import argparse
import json
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

API_URL = "https://agents-course-unit4-scoring.hf.space"
ANSWERS_FILE = os.path.join(os.path.dirname(__file__), "answers.json")


def fetch_questions() -> list[dict]:
    resp = requests.get(f"{API_URL}/questions", timeout=60)
    resp.raise_for_status()
    return resp.json()


def fetch_random_question() -> dict:
    resp = requests.get(f"{API_URL}/random-question", timeout=60)
    resp.raise_for_status()
    return resp.json()


def run_all() -> list[dict]:
    import time
    from agent import answer
    done = {}
    if os.path.exists(ANSWERS_FILE):
        try:
            with open(ANSWERS_FILE) as f:
                done = {a["task_id"]: a["submitted_answer"]
                        for a in json.load(f) if a.get("submitted_answer")}
        except (json.JSONDecodeError, KeyError, TypeError):
            done = {}
    answers = []
    for i, q in enumerate(fetch_questions(), 1):
        if q["task_id"] in done:
            print(f"[{i}/20] skip (already answered)")
            answers.append({"task_id": q["task_id"],
                            "submitted_answer": done[q["task_id"]]})
            continue
        print(f"[{i}/20] Q {q['task_id']}: {q['question'][:80]}...")
        answers.append({"task_id": q["task_id"],
                        "submitted_answer": answer(q["question"])})
        with open(ANSWERS_FILE, "w") as f:
            json.dump(answers, f, indent=2)
        print(f"[{i}/20] saved. Sleeping 15s (rate limit)...")
        time.sleep(15)
    with open(ANSWERS_FILE, "w") as f:
        json.dump(answers, f, indent=2)
    print(f"Saved {len(answers)} answers — REVIEW before submitting.")
    return answers


def submit(username: str, agent_code: str) -> dict:
    with open(ANSWERS_FILE) as f:
        answers = json.load(f)
    payload = {"username": username, "agent_code": agent_code, "answers": answers}
    resp = requests.post(f"{API_URL}/submit", json=payload, timeout=120)
    resp.raise_for_status()
    result = resp.json()
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--random", action="store_true", help="1 practice question")
    parser.add_argument("--all", action="store_true", help="run 20, save answers.json")
    parser.add_argument("--submit", action="store_true", help="submit saved answers")
    parser.add_argument("--username", default="Thiphees")
    parser.add_argument("--agent-code", help="public GitHub repo URL")
    args = parser.parse_args()

    if args.random:
        from agent import answer
        q = fetch_random_question()
        print(q["question"])
        print("Agent answer:", answer(q["question"]))
    elif args.all:
        if not os.getenv("HF_TOKEN"):
            sys.exit("Set HF_TOKEN in ../.env first (see README).")
        run_all()
    elif args.submit:
        if not args.agent_code:
            sys.exit("Pass --agent-code <your public GitHub repo URL>")
        submit(args.username, args.agent_code)
    else:
        parser.print_help()
