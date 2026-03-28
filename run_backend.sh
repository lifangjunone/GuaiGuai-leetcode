#!/bin/bash
set -e
BACKEND_DIR="/Users/lifangjun/Desktop/leetcode/backend"

echo "=== 用 uv 同步后端依赖 ==="
cd "$BACKEND_DIR"
uv sync
echo "=== 依赖同步完成 ==="

echo "=== 停止旧的后端进程 ==="
lsof -ti:8000 | xargs kill -9 2>/dev/null || true
sleep 1

echo "=== 启动后端服务 ==="
exec uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload
