import argparse, json, os, sys, time
import requests
from dotenv import load_dotenv

load_dotenv("../.env")
API = "https://agents-course-unit4-scoring.hf.space"

def fetch_questions():
    return requests.get(f"{API}/questions", timeout=30).json()

def fetch_random_question():
    return requests.get(f"{API}/random-question", timeout=30).json()

def run_all():
    from agent import answer
    questions = fetch_questions()
    done = {}
    if os.path.exists("answers.json"):
        try:
            done = {a["task_id"]: a["submitted_answer"]
                    for a in json.load(open("answers.json"))
                    if a.get("submitted_answer")}
        except Exception:
            done = {}
    answers = []
    for i, q in enumerate(questions, 1):
        if q["task_id"] in done:
            print(f"[{i}/{len(questions)}] skip (done)")
            answers.append({"task_id": q["task_id"],
                            "submitted_answer": done[q["task_id"]]})
            continue
        print(f"[{i}/{len(questions)}] {q['question'][:80]}...")
        prompt = q["question"] + f"\n[task_id={q['task_id']} file={q.get('file_name','')}]"
        ans = answer(prompt)
        answers.append({"task_id": q["task_id"], "submitted_answer": ans})
        json.dump(answers, open("answers.json", "w"), indent=2)
        print(f"[{i}/{len(questions)}] saved: {ans}")
        time.sleep(5)
    print("Saved 20 answers — REVIEW before submitting.")

def submit(username, agent_code):
    answers = json.load(open("answers.json"))
    r = requests.post(f"{API}/submit", timeout=60, json={
        "username": username, "agent_code": agent_code, "answers": answers})
    print(json.dumps(r.json(), indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--random", action="store_true")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--submit", action="store_true")
    parser.add_argument("--username", default="Thiphees")
    parser.add_argument("--agent-code")
    args = parser.parse_args()
    if args.random:
        from agent import answer
        q = fetch_random_question()
        print(q["question"])
        print("Agent answer:", answer(q["question"] + f"\n[task_id={q['task_id']} file={q.get('file_name','')}]"))
    elif args.all:
        run_all()
    elif args.submit:
        if not args.agent_code:
            sys.exit("Pass --agent-code <public GitHub repo URL>")
        submit(args.username, args.agent_code)
    else:
        parser.print_help()
