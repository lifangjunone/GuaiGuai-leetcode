from fastapi import APIRouter
from pydantic import BaseModel
from services.leetcode_client import leetcode_client

router = APIRouter()


class LoginRequest(BaseModel):
    session: str
    csrf_token: str


@router.post("/login")
async def login(req: LoginRequest):
    """配置 LeetCode Cookie，并验证是否有效"""
    leetcode_client.set_credentials(req.session, req.csrf_token)
    return await leetcode_client.verify_login()


@router.get("/verify")
async def verify():
    """检测当前 Cookie 是否有效"""
    return await leetcode_client.verify_login()


@router.post("/logout")
async def logout():
    """清除 LeetCode Cookie"""
    leetcode_client.set_credentials("", "")
    return {"message": "已退出，Cookie 已清除"}
