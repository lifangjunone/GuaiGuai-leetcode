# 🔥 每日刷题系统

> 大厂高频考题 · 通俗易懂 · 图解 + 一步一步讲解 · 直接提交到 LeetCode

## 功能特点

- **每日 3 道精选题** — 根据日期自动选出大厂高频题（1 Easy + 2 Medium）
- **通俗易懂解释** — 初中生也能看懂的解题思路，不用算法基础
- **Mermaid 算法流程图** — 直观展示算法每一步的执行过程
- **分步讲解** — 点击每个步骤查看详细说明和代码示例
- **Monaco 代码编辑器** — 和 VS Code 一样的体验，支持 Python/Java/JS/C++
- **直接提交到 LeetCode** — 配置 Cookie 后，提交代码直接看 LeetCode 官方结果
- **进度追踪** — 记录今日完成情况和连续打卡

## 题库

包含 25+ 道 FAANG 高频题，涵盖：

| 分类     | 题目                                       |
| -------- | ------------------------------------------ |
| 哈希表   | 两数之和、存在重复元素                     |
| 栈       | 有效的括号                                 |
| 链表     | 合并有序链表、反转链表、环形链表           |
| 动态规划 | 最大子数组和、爬楼梯、零钱兑换、比特位计数 |
| 贪心     | 买卖股票最佳时机                           |
| 双指针   | 移动零、三数之和                           |
| 滑动窗口 | 无重复字符最长子串、找所有字母异位词       |
| 二分查找 | 二分查找                                   |
| 树       | 最大深度、翻转二叉树                       |
| DFS/BFS  | 岛屿数量                                   |
| 设计     | LRU 缓存                                   |
| 位运算   | 只出现一次的数字                           |

## 快速开始

### 方式一：一键启动

```bash
chmod +x start.sh
./start.sh
```

### 方式二：分别启动

**后端：**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**前端：**

```bash
cd frontend
npm install
npm run dev
```

然后打开 http://localhost:5173

## 配置 LeetCode 提交功能

1. 打开 http://localhost:5173/settings
2. 按照页面指引获取 LeetCode Cookie
3. 粘贴 `LEETCODE_SESSION` 和 `csrftoken`
4. 点击「保存并验证」

> Cookie 存储在浏览器 localStorage 中，不会上传到任何服务器。

## 项目结构

```
leetcode/
├── backend/               # FastAPI 后端
│   ├── main.py            # 应用入口
│   ├── routers/           # API 路由
│   │   ├── problems.py    # 题目接口
│   │   ├── submit.py      # 提交接口
│   │   └── auth.py        # 认证接口
│   ├── services/          # 服务层
│   │   ├── leetcode_client.py  # LeetCode API 封装
│   │   └── daily_scheduler.py # 每日题目调度
│   └── data/
│       └── problems.json  # 题库（含中文图解）
└── frontend/              # Vue3 前端
    └── src/
        ├── views/         # 页面
        │   ├── HomeView.vue      # 首页（今日三题）
        │   ├── ProblemView.vue   # 题目详情页
        │   └── SettingsView.vue  # 设置页
        ├── components/    # 组件
        │   ├── CodeEditor.vue    # Monaco 代码编辑器
        │   ├── FlowChart.vue     # Mermaid 流程图
        │   ├── StepExplanation.vue # 步骤讲解
        │   └── ResultPanel.vue   # 提交结果
        └── stores/
            └── problemStore.js   # Pinia 状态管理
```

## 页面截图说明

- **首页**：今日 3 道题卡片，显示大厂来源、热度、难度、简介
- **题目页**：左侧（题目/图解/题解）三标签 + 右侧 Monaco 编辑器 + 提交结果
- **图解标签**：通俗文字解释 + 核心思路 + 分步操作 + Mermaid 流程图
- **结果面板**：直接展示 LeetCode 返回的运行时间、内存消耗、通过百分比

## 技术栈

- **前端**：Vue 3 + Pinia + Vue Router + Monaco Editor + Mermaid
- **后端**：FastAPI + httpx（异步 HTTP）+ Python 3.10+
- **LeetCode API**：非官方 GraphQL API + 提交接口（需要 Cookie）
