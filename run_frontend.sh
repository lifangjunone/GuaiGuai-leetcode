#!/bin/bash
# Kill any existing process on port 5173
lsof -ti:5173 | xargs kill -9 2>/dev/null || true
sleep 1
# Start frontend
cd /Users/lifangjun/Desktop/leetcode/frontend
npm install --registry https://registry.npmmirror.com && npm run dev
