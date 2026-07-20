#!/usr/bin/env python3

"""Normalize generated-paper eval artifacts for the skill-creator viewer."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any


def load_eval_map(repo: Path) -> dict[int, dict[str, Any]]:
    data = json.loads((repo / "evals/evals.json").read_text(encoding="utf-8"))
    return {int(item["id"]): item for item in data["evals"]}


def source_eval_dir(iteration: Path, eval_id: int) -> Path:
    matches = sorted(iteration.glob(f"eval-{eval_id}-*"))
    if len(matches) != 1:
        raise SystemExit(f"expected one source directory for eval {eval_id} in {iteration}, found {len(matches)}")
    return matches[0]


def refresh_grading(path: Path, assertions: list[str]) -> None:
    grading = json.loads(path.read_text(encoding="utf-8"))
    expectations = grading.get("expectations", [])
    if len(expectations) != len(assertions):
        raise SystemExit(f"{path} has {len(expectations)} grades for {len(assertions)} assertions")
    for item, text in zip(expectations, assertions):
        item["text"] = text
    passed = sum(bool(item.get("passed")) for item in expectations)
    grading["summary"] = {
        "passed": passed,
        "failed": len(expectations) - passed,
        "total": len(expectations),
        "pass_rate": passed / len(expectations) if expectations else 0,
    }
    path.write_text(json.dumps(grading, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--iteration-one", type=Path, required=True)
    parser.add_argument("--iteration-two", type=Path)
    parser.add_argument("--iteration-two-evals", default="")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    if args.out.exists():
        raise SystemExit(f"refusing to overwrite existing review workspace: {args.out}")
    args.out.mkdir(parents=True)
    second_ids = {int(value) for value in args.iteration_two_evals.split(",") if value.strip()}
    if second_ids and args.iteration_two is None:
        raise SystemExit("--iteration-two is required when --iteration-two-evals is non-empty")

    eval_map = load_eval_map(args.repo)
    for eval_id in range(15, 23):
        source_iteration = args.iteration_two if eval_id in second_ids else args.iteration_one
        assert source_iteration is not None
        source = source_eval_dir(source_iteration, eval_id)
        item = eval_map[eval_id]
        destination = args.out / source.name
        destination.mkdir()

        metadata = {
            "eval_id": eval_id,
            "eval_name": source.name.split("-", 2)[2],
            "prompt": item["prompt"],
            "assertions": item["expectations"],
        }
        (destination / "eval_metadata.json").write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        for source_config, target_config in (("with_skill", "with_skill"), ("old_skill", "without_skill")):
            source_run = source / source_config
            target_run = destination / target_config / "run-1"
            if not source_run.exists():
                raise SystemExit(f"missing source run: {source_run}")
            shutil.copytree(source_run, target_run)
            grading = target_run / "grading.json"
            if not grading.exists():
                raise SystemExit(f"missing grading file: {grading}")
            refresh_grading(grading, item["expectations"])

    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

