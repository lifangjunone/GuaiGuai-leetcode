"""
LeetCode API 客户端
负责与 LeetCode 官网通信：获取题目、提交代码、查询结果
"""
import httpx
from typing import Dict, Any


class LeetCodeClient:
    BASE_URL = "https://leetcode.com"
    GRAPHQL_URL = f"{BASE_URL}/graphql"

    def __init__(self):
        self.session = ""
        self.csrf_token = ""

    def set_credentials(self, session: str, csrf_token: str):
        self.session = session.strip()
        self.csrf_token = csrf_token.strip()

    def get_headers(self) -> Dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Referer": "https://leetcode.com",
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            "Origin": "https://leetcode.com",
        }
        if self.session and self.csrf_token:
            headers["Cookie"] = (
                f"LEETCODE_SESSION={self.session}; csrftoken={self.csrf_token}"
            )
            headers["X-CSRFToken"] = self.csrf_token
        return headers

    async def get_problem(self, title_slug: str) -> Dict[str, Any]:
        """从 LeetCode 获取题目详情（包含题目内容、代码模板等）"""
        query = """
        query questionData($titleSlug: String!) {
            question(titleSlug: $titleSlug) {
                questionId
                questionFrontendId
                title
                titleSlug
                content
                difficulty
                exampleTestcases
                sampleTestCase
                codeSnippets {
                    lang
                    langSlug
                    code
                }
                topicTags {
                    name
                    slug
                }
                hints
                stats
            }
        }
        """
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            try:
                response = await client.post(
                    self.GRAPHQL_URL,
                    json={"query": query, "variables": {"titleSlug": title_slug}},
                    headers=self.get_headers(),
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                return {"error": f"HTTP错误 {e.response.status_code}", "detail": e.response.text}
            except Exception as e:
                return {"error": str(e)}

    async def submit_code(
        self, slug: str, code: str, lang: str, question_id: str
    ) -> Dict[str, Any]:
        """向 LeetCode 提交代码"""
        url = f"{self.BASE_URL}/problems/{slug}/submit/"
        payload = {
            "lang": lang,
            "typed_code": code,
            "question_id": question_id,
        }
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            try:
                response = await client.post(
                    url,
                    json=payload,
                    headers=self.get_headers(),
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                return {
                    "error": f"提交失败 ({e.response.status_code})",
                    "detail": e.response.text,
                    "hint": "请检查 LeetCode Cookie 是否有效，需要先在设置页面配置",
                }
            except Exception as e:
                return {"error": str(e)}

    async def check_result(self, submission_id: int) -> Dict[str, Any]:
        """查询提交结果"""
        url = f"{self.BASE_URL}/submissions/detail/{submission_id}/check/"
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            try:
                response = await client.get(url, headers=self.get_headers())
                response.raise_for_status()
                return response.json()
            except Exception as e:
                return {"error": str(e)}

    async def verify_login(self) -> Dict[str, Any]:
        """验证 LeetCode 登录状态"""
        query = """
        query globalData {
            userStatus {
                isSignedIn
                username
                realName
            }
        }
        """
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            try:
                response = await client.post(
                    self.GRAPHQL_URL,
                    json={"query": query},
                    headers=self.get_headers(),
                )
                response.raise_for_status()
                data = response.json()
                user_status = data.get("data", {}).get("userStatus", {})
                return {
                    "isLoggedIn": user_status.get("isSignedIn", False),
                    "username": user_status.get("username", ""),
                    "realName": user_status.get("realName", ""),
                }
            except Exception as e:
                return {"isLoggedIn": False, "error": str(e)}


# 全局单例
leetcode_client = LeetCodeClient()
