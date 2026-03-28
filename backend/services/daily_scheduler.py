"""
每日题目调度器
根据日期确定性地选出题目，默认 3 道：1 Easy + 2 Medium
"""
from datetime import date
from typing import List, Dict, Any, Optional
import json
import os
import hashlib


def load_problems() -> List[Dict[str, Any]]:
    data_path = os.path.join(os.path.dirname(__file__), "../data/problems.json")
    with open(data_path, "r", encoding="utf-8") as f:
        return json.load(f)


def _pick_unique_problems(
    problems: List[Dict[str, Any]],
    count: int,
    seed: int,
    selected_ids: set[int],
) -> List[Dict[str, Any]]:
    if count <= 0 or not problems:
        return []

    available = [problem for problem in problems if problem["id"] not in selected_ids]
    if not available:
        return []

    ranked = sorted(
        available,
        key=lambda problem: hashlib.md5(f"{seed}:{problem['id']}".encode()).hexdigest(),
    )
    return ranked[:count]


def get_daily_problems(target_date: Optional[date] = None, count: int = 3) -> List[Dict[str, Any]]:
    """根据日期确定性地返回当天题目，默认3道（1 Easy + 2 Medium）"""
    if target_date is None:
        target_date = date.today()

    problems = load_problems()
    if not problems:
        return []

    count = max(1, min(count, len(problems)))
    date_str = target_date.strftime("%Y%m%d")
    seed = int(hashlib.md5(date_str.encode()).hexdigest(), 16)

    easy = [p for p in problems if p["difficulty"] == "Easy"]
    medium = [p for p in problems if p["difficulty"] == "Medium"]
    hard = [p for p in problems if p["difficulty"] == "Hard"]

    selected: List[Dict[str, Any]] = []
    selected_ids: set[int] = set()

    easy_target = 1 if easy and count > 0 else 0
    medium_target = min(max(count - easy_target, 0), len(medium))

    for problem in _pick_unique_problems(easy, easy_target, seed, selected_ids):
        selected.append(problem)
        selected_ids.add(problem["id"])

    for problem in _pick_unique_problems(medium, medium_target, seed >> 8, selected_ids):
        selected.append(problem)
        selected_ids.add(problem["id"])

    remaining = count - len(selected)
    if remaining > 0:
        for problem in _pick_unique_problems(easy, remaining, seed >> 12, selected_ids):
            selected.append(problem)
            selected_ids.add(problem["id"])

    remaining = count - len(selected)
    if remaining > 0:
        for problem in _pick_unique_problems(hard, remaining, seed >> 16, selected_ids):
            selected.append(problem)
            selected_ids.add(problem["id"])

    remaining = count - len(selected)
    if remaining > 0:
        for problem in _pick_unique_problems(problems, remaining, seed >> 20, selected_ids):
            selected.append(problem)
            selected_ids.add(problem["id"])

    return selected[:count]


def get_all_problems() -> List[Dict[str, Any]]:
    return load_problems()


def get_problem_by_id(problem_id: int) -> Optional[Dict[str, Any]]:
    for p in load_problems():
        if p["id"] == problem_id:
            return p
    return None


def get_problem_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    for p in load_problems():
        if p["slug"] == slug:
            return p
    return None
