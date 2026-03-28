import asyncio
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.leetcode_client import leetcode_client

router = APIRouter()


class SubmitRequest(BaseModel):
    slug: str
    code: str
    lang: str
    question_id: str


@router.post("/")
async def submit_code(req: SubmitRequest):
    """向 LeetCode 提交代码，返回 submission_id"""
    result = await leetcode_client.submit_code(
        slug=req.slug,
        code=req.code,
        lang=req.lang,
        question_id=req.question_id,
    )
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/check/{submission_id}")
async def check_result(submission_id: int):
    """查询单次提交结果"""
    return await leetcode_client.check_result(submission_id)


@router.get("/poll/{submission_id}")
async def poll_result(submission_id: int):
    """轮询直到有结果（最多等 15 秒）"""
    for _ in range(15):
        result = await leetcode_client.check_result(submission_id)
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        if result.get("state") == "SUCCESS":
            return result
        await asyncio.sleep(1)
    return {"state": "PENDING", "message": "结果尚未就绪，请稍后手动刷新"}
