#!/bin/bash
# 每日刷题系统一键启动脚本

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "🔥 启动每日刷题系统..."

# ===== 后端 =====
echo ""
echo "📦 [1/4] 检查 Python 环境..."
cd "$SCRIPT_DIR/backend"

if [ ! -d ".venv" ]; then
  echo "  创建虚拟环境..."
  python3 -m venv .venv
fi

source .venv/bin/activate
echo "  安装后端依赖..."
pip install -q -r requirements.txt

echo "🚀 [2/4] 启动后端服务 (port 8000)..."
uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
echo "  后端 PID: $BACKEND_PID"

# ===== 前端 =====
echo ""
echo "📦 [3/4] 安装前端依赖..."
cd "$SCRIPT_DIR/frontend"

if [ ! -d "node_modules" ]; then
  npm install
fi

echo "🌐 [4/4] 启动前端服务 (port 5173)..."
npm run dev &
FRONTEND_PID=$!
echo "  前端 PID: $FRONTEND_PID"

echo ""
echo "✅ 系统已启动！"
echo ""
echo "  🌐 前端地址: http://localhost:5173"
echo "  🔌 后端API:  http://localhost:8000"
echo "  📖 API文档:  http://localhost:8000/docs"
echo ""
echo "按 Ctrl+C 停止所有服务"

cleanup() {
  echo ""
  echo "🛑 正在停止服务..."
  kill $BACKEND_PID 2>/dev/null
  kill $FRONTEND_PID 2>/dev/null
  echo "服务已停止"
  exit 0
}

trap cleanup INT TERM
wait
