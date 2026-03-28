"""
AI 辅导聊天接口
支持所有 OpenAI 兼容格式：DeepSeek、Qwen、ChatGLM、Ollama、OpenAI 等
"""
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List
import httpx
import json

router = APIRouter()


class ChatMessage(BaseModel):
    role: str   # "user" | "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    problem: Optional[dict] = None    # 当前题目上下文
    user_code: Optional[str] = None   # 用户当前代码
    api_key: str
    api_base: str = "https://api.openai.com/v1"
    model: str = "gpt-3.5-turbo"


SYSTEM_PROMPT = """你是一个专门辅导 LeetCode 算法题的 AI 老师，名叫「小码」。

你的教学风格：
- 用初中生能理解的语言解释，完全避免复杂术语（如果非用不可，必须用大白话解释）
- 大量使用生活中的比喻（比如把哈希表比作字典，把栈比作叠盘子，把队列比作排队买票，把递归比作照镜子里有镜子）
- 把大问题拆成一步一步的小问题，耐心引导，不要一下子说太多
- 遇到代码就逐行解释每一行在做什么，不要跳过任何一行
- 多鼓励学生，让他们感受到算法没那么难
- 每次回答不要太长，控制在能让学生消化的长度

如果提供了题目信息，围绕该题目回答。用中文回答，代码用代码块格式包裹。不要重复已经讲过的内容。"""


@router.post("/message")
async def chat_message(request: ChatRequest):
    """发送消息给 AI，流式返回回复（SSE 格式）"""

    # 构建带题目上下文的系统提示
    system_content = SYSTEM_PROMPT
    if request.problem:
        p = request.problem
        system_content += f"\n\n【当前题目】{p.get('titleCn', '')}（{p.get('title', '')}）"
        system_content += f"\n难度：{p.get('difficulty', '')}"
        explain = p.get("simpleExplanation", "")
        if explain:
            system_content += f"\n题目白话解释：{explain[:400]}"
        insight = p.get("keyInsight", "")
        if insight:
            system_content += f"\n核心思路：{insight}"
        steps = p.get("steps", [])
        if steps:
            steps_text = " → ".join(s.get("title", "") for s in steps[:4])
            system_content += f"\n解题步骤：{steps_text}"

    if request.user_code and request.user_code.strip():
        system_content += (
            f"\n\n【学生当前代码】\n```\n{request.user_code[:2000]}\n```\n"
            "如果学生的问题和代码有关，请针对这段代码解释。"
        )

    messages = [{"role": "system", "content": system_content}]
    messages += [{"role": m.role, "content": m.content} for m in request.messages]

    payload = {
        "model": request.model,
        "messages": messages,
        "stream": True,
        "temperature": 0.7,
        "max_tokens": 1500,
    }

    headers = {
        "Authorization": f"Bearer {request.api_key}",
        "Content-Type": "application/json",
    }

    url = f"{request.api_base.rstrip('/')}/chat/completions"

    async def stream_response():
        try:
            async with httpx.AsyncClient(timeout=60.0, trust_env=False) as client:
                async with client.stream(
                    "POST", url, json=payload, headers=headers
                ) as response:
                    if response.status_code != 200:
                        error_bytes = await response.aread()
                        error_text = error_bytes.decode("utf-8", errors="replace")[:300]
                        yield f"data: {json.dumps({'error': f'API 错误 {response.status_code}: {error_text}'})}\n\n"
                        return

                    async for line in response.aiter_lines():
                        if not line.startswith("data: "):
                            continue
                        data = line[6:].strip()
                        if data == "[DONE]":
                            yield "data: [DONE]\n\n"
                            return
                        try:
                            chunk = json.loads(data)
                            delta = chunk["choices"][0]["delta"].get("content", "")
                            if delta:
                                yield f"data: {json.dumps({'content': delta})}\n\n"
                        except Exception:
                            pass
        except httpx.TimeoutException:
            yield f"data: {json.dumps({'error': 'AI 响应超时，请重试'})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        stream_response(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )
