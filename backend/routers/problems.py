from fastapi import APIRouter, HTTPException, Query
from datetime import date
from services.daily_scheduler import (
    get_daily_problems,
    get_all_problems,
    get_problem_by_id,
    get_problem_by_slug,
)
from services.leetcode_client import leetcode_client

router = APIRouter()


@router.get("/daily")
async def get_daily(count: int = Query(default=3, ge=1, le=20)):
    """获取今日精选题目"""
    problems = get_daily_problems(count=count)
    return {"date": date.today().isoformat(), "count": len(problems), "problems": problems}


@router.get("/all")
async def get_all():
    """获取题库全部题目"""
    problems = get_all_problems()
    return {"problems": problems, "total": len(problems)}


@router.get("/id/{problem_id}")
async def get_by_id(problem_id: int):
    problem = get_problem_by_id(problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="题目不存在")
    return problem


@router.get("/slug/{slug}")
async def get_by_slug(slug: str):
    problem = get_problem_by_slug(slug)
    if not problem:
        raise HTTPException(status_code=404, detail="题目不存在")
    return problem


@router.get("/{slug}/leetcode")
async def get_from_leetcode(slug: str):
    """从 LeetCode 官网获取最新题目内容（HTML + 代码模板）"""
    result = await leetcode_client.get_problem(slug)
    if "error" in result:
        raise HTTPException(status_code=502, detail=result["error"])
    return result
