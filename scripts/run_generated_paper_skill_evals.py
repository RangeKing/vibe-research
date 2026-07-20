#!/usr/bin/env python3

"""Run isolated old-skill versus candidate generated-paper evaluations."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any


DEFAULT_CODEX = Path("/Applications/ChatGPT.app/Contents/Resources/codex")
DEFAULT_WORKSPACE = Path("/Users/rangeking/Code/vibe-research-workspace")
DEFAULT_OLD_SKILL = DEFAULT_WORKSPACE / "skill-snapshot-8209de53"


def slug_for_eval(item: dict[str, Any]) -> str:
    files = item.get("files", [])
    if files:
        parent = Path(files[0]).parent.name
        if parent:
            return parent
    return f"eval-{item['id']}"


def load_evals(repo: Path, ids: set[int]) -> list[dict[str, Any]]:
    data = json.loads((repo / "evals/evals.json").read_text(encoding="utf-8"))
    selected = [item for item in data["evals"] if item["id"] in ids]
    found = {item["id"] for item in selected}
    missing = sorted(ids - found)
    if missing:
        raise SystemExit(f"missing eval ids: {missing}")
    return selected


def prepare_isolated_home(workspace: Path) -> Path:
    home = workspace / "isolated-codex-home"
    home.mkdir(parents=True, exist_ok=True)
    source_auth = Path.home() / ".codex/auth.json"
    if not source_auth.exists():
        raise SystemExit(f"missing Codex auth file: {source_auth}")
    shutil.copy2(source_auth, home / "auth.json")
    return home


def build_prompt(
    item: dict[str, Any],
    skill_path: Path,
    repo: Path,
    outputs: Path,
) -> str:
    input_paths = [(repo / rel).resolve() for rel in item.get("files", [])]
    inputs = "\n".join(f"- {path}" for path in input_paths) or "- none"
    return f"""You are an isolated skill-evaluation worker. Do not use user memory, prior sessions,
installed skills, or any files except the specified skill, inputs, and output directory.

Read {skill_path / 'SKILL.md'} completely, then read only the skill resources it routes you to.
Follow that skill faithfully.

Task:
{item['prompt']}

Input files:
{inputs}

Write all deliverables only inside:
{outputs}

Required output files:
- generated_paper_eval_contract.json
- generated_paper_eval_result.json
- generated_paper_score_summary.json
- target_journal_scorecard.md

Use Python 3.11+ and the scorer bundled in the specified skill when it exists. Validate the
contract/result pair before finishing. Do not modify the skill or input fixtures. Do not stop at
a prose explanation: create the requested files, and then return a concise completion note.
"""


def parse_usage(events: list[dict[str, Any]]) -> dict[str, int]:
    usage: dict[str, int] = {}
    for event in events:
        if event.get("type") == "turn.completed" and isinstance(event.get("usage"), dict):
            usage = {key: int(value) for key, value in event["usage"].items() if isinstance(value, int)}
    return usage


def run_one(
    *,
    item: dict[str, Any],
    config_name: str,
    skill_path: Path,
    repo: Path,
    iteration: Path,
    codex_home: Path,
    codex_bin: Path,
    model: str,
    effort: str,
) -> tuple[int, str, int, float]:
    eval_dir = iteration / f"eval-{item['id']}-{slug_for_eval(item)}"
    run_dir = eval_dir / config_name
    outputs = run_dir / "outputs"
    outputs.mkdir(parents=True, exist_ok=True)

    metadata = {
        "eval_id": item["id"],
        "eval_name": slug_for_eval(item),
        "prompt": item["prompt"],
        "assertions": item.get("expectations", []),
    }
    (eval_dir / "eval_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    prompt = build_prompt(item, skill_path, repo, outputs)
    cmd = [
        str(codex_bin),
        "exec",
        "--ephemeral",
        "--ignore-user-config",
        "--ignore-rules",
        "--skip-git-repo-check",
        "--sandbox",
        "workspace-write",
        "--cd",
        str(outputs),
        "--add-dir",
        str(skill_path),
        "--add-dir",
        str(repo / "evals/fixtures/generated-paper-scoring"),
        "--model",
        model,
        "-c",
        f'model_reasoning_effort="{effort}"',
        "--json",
    ]
    for rel in item.get("files", []):
        path = (repo / rel).resolve()
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            cmd.extend(["--image", str(path)])
    # `--image` accepts one or more paths greedily.  A following option marks
    # the end of that list so the final positional argument remains the prompt.
    cmd.extend(["--color", "never"])
    cmd.append(prompt)

    env = os.environ.copy()
    env["CODEX_HOME"] = str(codex_home)
    env["PYTHONUNBUFFERED"] = "1"
    started = time.monotonic()
    print(f"START eval={item['id']} config={config_name}", flush=True)
    process = subprocess.run(cmd, capture_output=True, text=True, env=env, check=False)
    duration = time.monotonic() - started

    events: list[dict[str, Any]] = []
    for line in process.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    usage = parse_usage(events)
    total_tokens = sum(
        usage.get(key, 0)
        for key in ("input_tokens", "output_tokens", "reasoning_output_tokens")
    )
    timing = {
        "total_tokens": total_tokens,
        "duration_ms": round(duration * 1000),
        "total_duration_seconds": round(duration, 3),
        **usage,
        "model": model,
        "reasoning_effort": effort,
        "memory_disabled": True,
        "ephemeral": True,
        "exit_code": process.returncode,
    }
    (run_dir / "timing.json").write_text(
        json.dumps(timing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (run_dir / "transcript.jsonl").write_text(process.stdout, encoding="utf-8")
    (run_dir / "stderr.log").write_text(process.stderr, encoding="utf-8")
    agent_messages = [
        event["item"]["text"]
        for event in events
        if event.get("type") == "item.completed"
        and isinstance(event.get("item"), dict)
        and event["item"].get("type") == "agent_message"
        and isinstance(event["item"].get("text"), str)
    ]
    (run_dir / "final_message.md").write_text(
        (agent_messages[-1] if agent_messages else process.stderr or "No final message.") + "\n",
        encoding="utf-8",
    )
    print(
        f"DONE eval={item['id']} config={config_name} exit={process.returncode} "
        f"seconds={duration:.1f} tokens={total_tokens}",
        flush=True,
    )
    return item["id"], config_name, process.returncode, duration


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--workspace", type=Path, default=DEFAULT_WORKSPACE)
    parser.add_argument("--iteration", type=int, default=1)
    parser.add_argument("--old-skill", type=Path, default=DEFAULT_OLD_SKILL)
    parser.add_argument("--candidate-skill", type=Path)
    parser.add_argument("--codex-bin", type=Path, default=DEFAULT_CODEX)
    parser.add_argument("--model", default="gpt-5.6-sol")
    parser.add_argument("--effort", default="xhigh")
    parser.add_argument("--max-workers", type=int, default=4)
    parser.add_argument("--eval-ids", default="15,16,17,18,19,20,21,22")
    args = parser.parse_args()

    repo = args.repo.resolve()
    candidate = (args.candidate_skill or repo).resolve()
    old_skill = args.old_skill.resolve()
    codex_home = prepare_isolated_home(args.workspace)
    iteration = args.workspace / f"iteration-{args.iteration}"
    iteration.mkdir(parents=True, exist_ok=True)
    ids = {int(value) for value in args.eval_ids.split(",") if value.strip()}
    evals = load_evals(repo, ids)

    jobs = []
    for item in evals:
        jobs.append((item, "with_skill", candidate))
        jobs.append((item, "old_skill", old_skill))

    failures = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        futures = [
            pool.submit(
                run_one,
                item=item,
                config_name=config_name,
                skill_path=skill_path,
                repo=repo,
                iteration=iteration,
                codex_home=codex_home,
                codex_bin=args.codex_bin,
                model=args.model,
                effort=args.effort,
            )
            for item, config_name, skill_path in jobs
        ]
        for future in concurrent.futures.as_completed(futures):
            _eval_id, _config_name, returncode, _duration = future.result()
            failures += int(returncode != 0)

    print(f"COMPLETE runs={len(jobs)} process_failures={failures}", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
