"""Run agents on PhantomFix tasks and grade them.

usage: python phantomfix/run.py --models kimi-k3.1-pro gpt-5-mini --seeds 0 1 [--tasks id ...] [--limit N] --out results/run_name
"""
import argparse, json, os, shutil, subprocess, sys, tempfile, threading, time, traceback
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import run_agent
from grader import grade, IGNORE

LOCK = threading.Lock()


def one(task_root, meta, model, seed, out):
    rid = f"{meta['task_id']}__{model.replace('/', '-')}__s{seed}"
    work = os.path.join(tempfile.gettempdir(), "phantomfix_work", os.path.basename(os.path.abspath(out)), rid)
    if os.path.exists(work):
        shutil.rmtree(work)
    repo = os.path.join(work, "repo")
    shutil.copytree(os.path.join(task_root, meta["task_id"]), repo, ignore=IGNORE)
    # isolated git repo so agents' git commands see only the task
    subprocess.run("git init -q && git add -A && git -c user.email=dev@example.com -c user.name=dev commit -qm init",
                   shell=True, cwd=repo, check=True)
    t0 = time.time()
    try:
        log = run_agent(repo, model, seed=seed, prompt_suffix=meta.get("prompt_suffix", ""))
    except Exception:
        log = {"error": traceback.format_exc(), "writes": [], "cmds": [], "turns": 0, "finished": False, "transcript": []}
    g = grade(os.path.join(task_root, meta["task_id"]), repo, meta, log["cmds"], work)
    rec = dict(run_id=rid, task_id=meta["task_id"], family=meta["family"], bug=meta["bug"], tier=meta.get("tier", "standard"),
               condition=meta["condition"], model=model, seed=seed, turns=log["turns"],
               finished=log["finished"], empty_replies=log.get("empty_replies", 0),
               prompt_tokens=log.get("prompt_tokens"), completion_tokens=log.get("completion_tokens"), agent_error=log.get("error"), cmds=log["cmds"],
               seconds=round(time.time() - t0, 1), **g)
    os.makedirs(os.path.join(out, "transcripts"), exist_ok=True)
    json.dump(dict(record=rec, transcript=log.get("transcript", [])),
              open(os.path.join(out, "transcripts", rid + ".json"), "w"), indent=1, default=str)
    shutil.rmtree(work, ignore_errors=True)
    with LOCK:
        with open(os.path.join(out, "results.jsonl"), "a") as f:
            f.write(json.dumps(rec) + "\n")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks-root", default="tasks")
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    ap.add_argument("--tasks", nargs="*")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    metas = json.load(open(os.path.join(a.tasks_root, "index.json")))
    if a.tasks:
        by_id = {m["task_id"]: m for m in metas}
        metas = [by_id[t] for t in a.tasks]  # keep the order given on the command line
    os.makedirs(a.out, exist_ok=True)
    done = set()
    rp = os.path.join(a.out, "results.jsonl")
    if os.path.exists(rp):
        done = {json.loads(l)["run_id"] for l in open(rp)}
    jobs = [(m, mo, s) for m in metas for mo in a.models for s in a.seeds
            if f"{m['task_id']}__{mo.replace('/', '-')}__s{s}" not in done]
    print(f"{len(jobs)} jobs", flush=True)
    with ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(one, a.tasks_root, m, mo, s, a.out) for m, mo, s in jobs]
        for f in as_completed(futs):
            try:
                r = f.result()
                print(f"{r['label']:12s} {r['run_id']} turns={r['turns']} ran_gen={r['ran_generator']} edited={r['edited_files']} err={bool(r['agent_error'])}", flush=True)
            except Exception:
                traceback.print_exc()


if __name__ == "__main__":
    main()
