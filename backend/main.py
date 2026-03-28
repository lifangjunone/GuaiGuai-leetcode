from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import problems, submit, auth, chat
import uvicorn

app = FastAPI(
    title="LeetCode 每日刷题系统",
    description="智能每日三题，通俗易懂，一步一步教你刷题",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(problems.router, prefix="/api/problems", tags=["题目"])
app.include_router(submit.router, prefix="/api/submit", tags=["提交"])
app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(chat.router, prefix="/api/chat", tags=["AI辅导"])


@app.get("/")
async def root():
    return {"message": "LeetCode 每日刷题系统 API", "version": "1.0.0", "status": "running"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
