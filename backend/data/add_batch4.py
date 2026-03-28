#!/usr/bin/env python3
"""批次4：动态规划 + 回溯 + 贪心经典题（10道）"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 39,
    "title": "Combination Sum",
    "titleCn": "组合总和",
    "slug": "combination-sum",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook"],
    "frequency": 86,
    "tags": ["数组","回溯"],
    "category": "回溯",
    "simpleExplanation": "从候选数组中选出若干数字（可重复使用），使它们的和等于目标值。用回溯：每次从当前位置开始选，加入后继续往深搜，撤销后试下一个。",
    "keyInsight": "💡 回溯+剪枝：排序后从当前索引i开始选（可重复），sum超target就剪枝",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"candidates=[2,3,6,7], target=7 → [[2,2,3],[7]]","visual":"选2→选2→选2(6)→选2(8>7剪枝)→选3(9>7剪枝)→9→回退\n   →选3→选2(7)✅→选3(11>7)\n选3→选3(6)→选3(9>7剪枝)→结束\n选7→7✅"},
      {"step":2,"title":"🔄 回溯框架","desc":"start索引避免重复，每次可以再选自己","visual":"def bt(start, path, total):\n  if total==target: res.append(list(path))\n  if total>=target: return\n  for i in range(start, len(cands)):\n    path.append(cands[i])\n    bt(i, path, total+cands[i])  # i不是i+1，允许重复\n    path.pop()"}
    ],
    "flowchart": "flowchart TD\n    A[排序candidates] --> B[bt-start=0,path=[],total=0]\n    B --> C{total==target?}\n    C -->|是| D[加入结果]\n    C -->|否| E{total>target?}\n    E -->|是| F[剪枝返回]\n    E -->|否| G[i从start到末尾]\n    G --> H[选candidates-i]\n    H --> B\n    B --> I[撤销]",
    "complexity": {"time":"O(n^(t/min))","timeCn":"t为target，min为最小候选值","space":"O(t/min)","spaceCn":"递归深度"},
    "solution": {
      "python": "class Solution:\n    def combinationSum(self, candidates, target: int):\n        candidates.sort()\n        res = []\n        def bt(start, path, total):\n            if total == target:\n                res.append(list(path))\n                return\n            for i in range(start, len(candidates)):\n                if candidates[i] > target - total:\n                    break\n                path.append(candidates[i])\n                bt(i, path, total + candidates[i])\n                path.pop()\n        bt(0, [], 0)\n        return res",
      "java": "class Solution {\n    List<List<Integer>> res = new ArrayList<>();\n    public List<List<Integer>> combinationSum(int[] candidates, int target) {\n        Arrays.sort(candidates);\n        bt(candidates, target, 0, new ArrayList<>(), 0);\n        return res;\n    }\n    void bt(int[] c, int target, int start, List<Integer> path, int total) {\n        if (total == target) { res.add(new ArrayList<>(path)); return; }\n        for (int i = start; i < c.length && c[i] <= target - total; i++) {\n            path.add(c[i]);\n            bt(c, target, i, path, total + c[i]);\n            path.remove(path.size() - 1);\n        }\n    }\n}",
      "javascript": "var combinationSum = function(candidates, target) {\n    candidates.sort((a,b)=>a-b);\n    const res = [];\n    function bt(start, path, total) {\n        if (total === target) { res.push([...path]); return; }\n        for (let i = start; i < candidates.length && candidates[i] <= target-total; i++) {\n            path.push(candidates[i]);\n            bt(i, path, total + candidates[i]);\n            path.pop();\n        }\n    }\n    bt(0, [], 0);\n    return res;\n};"
    }
  },
  {
    "id": 48,
    "title": "Rotate Image",
    "titleCn": "旋转图像",
    "slug": "rotate-image",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Apple","Google"],
    "frequency": 84,
    "tags": ["数组","数学","矩阵"],
    "category": "矩阵",
    "simpleExplanation": "把一个 n×n 矩阵顺时针旋转90度，不能用额外空间。技巧：先沿主对角线转置（交换[i][j]和[j][i]），再左右镜像翻转每一行。",
    "keyInsight": "💡 先转置再横向翻转 = 顺时针旋转90°",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[[1,2,3],[4,5,6],[7,8,9]] → [[7,4,1],[8,5,2],[9,6,3]]","visual":"原始:      转置:      翻转:\n1 2 3      1 4 7      7 4 1\n4 5 6  →   2 5 8  →   8 5 2\n7 8 9      3 6 9      9 6 3"},
      {"step":2,"title":"🔑 两步操作","desc":"转置：swap(matrix[i][j], matrix[j][i])；翻转：reverse每行","visual":"# 步骤1：转置\nfor i in range(n):\n  for j in range(i+1,n):\n    matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]\n# 步骤2：每行翻转\nfor row in matrix:\n  row.reverse()"}
    ],
    "flowchart": "flowchart TD\n    A[转置矩阵] --> B[交换i,j和j,i]\n    B --> C[每行reverse]\n    C --> D[完成顺时针旋转]",
    "complexity": {"time":"O(n²)","timeCn":"处理每个元素一次","space":"O(1)","spaceCn":"原地操作"},
    "solution": {
      "python": "class Solution:\n    def rotate(self, matrix) -> None:\n        n = len(matrix)\n        for i in range(n):\n            for j in range(i + 1, n):\n                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]\n        for row in matrix:\n            row.reverse()",
      "java": "class Solution {\n    public void rotate(int[][] matrix) {\n        int n = matrix.length;\n        for (int i = 0; i < n; i++)\n            for (int j = i+1; j < n; j++) {\n                int tmp = matrix[i][j];\n                matrix[i][j] = matrix[j][i];\n                matrix[j][i] = tmp;\n            }\n        for (int[] row : matrix) {\n            int l = 0, r = n-1;\n            while (l < r) { int t=row[l]; row[l]=row[r]; row[r]=t; l++; r--; }\n        }\n    }\n}",
      "javascript": "var rotate = function(matrix) {\n    const n = matrix.length;\n    for (let i = 0; i < n; i++)\n        for (let j = i+1; j < n; j++)\n            [matrix[i][j], matrix[j][i]] = [matrix[j][i], matrix[i][j]];\n    for (const row of matrix) row.reverse();\n};"
    }
  },
  {
    "id": 64,
    "title": "Minimum Path Sum",
    "titleCn": "最小路径和",
    "slug": "minimum-path-sum",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Bloomberg","Microsoft"],
    "frequency": 85,
    "tags": ["数组","动态规划","矩阵"],
    "category": "动态规划",
    "simpleExplanation": "从矩阵左上角走到右下角，每步只能向右或向下，求经过数字之和最小的路径。动态规划：dp[i][j] = 到达该格的最小路径和 = grid[i][j] + min(来自上方, 来自左方)。",
    "keyInsight": "💡 dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[[1,3,1],[1,5,1],[4,2,1]] → 7","visual":"1 3 1     1  4  5\n1 5 1  →  2  7  6\n4 2 1     6  8  7\n路径: 1→3→1→1→1=7 ✅"},
      {"step":2,"title":"🔄 填DP表","desc":"先初始化第一行和第一列，再逐格填dp","visual":"dp[0][0]=grid[0][0]\n# 第一行\nfor j in 1..n: dp[0][j]=dp[0][j-1]+grid[0][j]\n# 第一列\nfor i in 1..m: dp[i][0]=dp[i-1][0]+grid[i][0]\n# 其余格\nfor i,j: dp[i][j]=grid[i][j]+min(dp[i-1][j],dp[i][j-1])"}
    ],
    "flowchart": "flowchart TD\n    A[初始化dp-0-0=grid-0-0] --> B[初始化第一行]\n    B --> C[初始化第一列]\n    C --> D[逐格dp-i-j=grid-i-j+min-上,左]\n    D --> E[返回dp-m-1-n-1]",
    "complexity": {"time":"O(m×n)","timeCn":"填满整个DP表","space":"O(m×n)","spaceCn":"可优化为O(n)"},
    "solution": {
      "python": "class Solution:\n    def minPathSum(self, grid) -> int:\n        m, n = len(grid), len(grid[0])\n        dp = [[0]*n for _ in range(m)]\n        dp[0][0] = grid[0][0]\n        for j in range(1, n): dp[0][j] = dp[0][j-1] + grid[0][j]\n        for i in range(1, m): dp[i][0] = dp[i-1][0] + grid[i][0]\n        for i in range(1, m):\n            for j in range(1, n):\n                dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])\n        return dp[m-1][n-1]",
      "java": "class Solution {\n    public int minPathSum(int[][] grid) {\n        int m = grid.length, n = grid[0].length;\n        int[][] dp = new int[m][n];\n        dp[0][0] = grid[0][0];\n        for (int j = 1; j < n) dp[0][j] = dp[0][j-1] + grid[0][j];\n        for (int i = 1; i < m; i++) dp[i][0] = dp[i-1][0] + grid[i][0];\n        for (int i = 1; i < m; i++)\n            for (int j = 1; j < n; j++)\n                dp[i][j] = grid[i][j] + Math.min(dp[i-1][j], dp[i][j-1]);\n        return dp[m-1][n-1];\n    }\n}",
      "javascript": "var minPathSum = function(grid) {\n    const m = grid.length, n = grid[0].length;\n    const dp = Array.from({length:m},()=>new Array(n).fill(0));\n    dp[0][0] = grid[0][0];\n    for (let j = 1; j < n; j++) dp[0][j] = dp[0][j-1] + grid[0][j];\n    for (let i = 1; i < m; i++) dp[i][0] = dp[i-1][0] + grid[i][0];\n    for (let i = 1; i < m; i++)\n        for (let j = 1; j < n; j++)\n            dp[i][j] = grid[i][j] + Math.min(dp[i-1][j], dp[i][j-1]);\n    return dp[m-1][n-1];\n};"
    }
  },
  {
    "id": 72,
    "title": "Edit Distance",
    "titleCn": "编辑距离",
    "slug": "edit-distance",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","Twitter"],
    "frequency": 88,
    "tags": ["字符串","动态规划"],
    "category": "动态规划",
    "simpleExplanation": "将字符串 word1 转换成 word2 所需的最少操作数（插入/删除/替换）。经典DP：dp[i][j] 表示 word1 前 i 个字符转换成 word2 前 j 个字符所需操作数。",
    "keyInsight": "💡 dp[i][j]：若末尾字符相同则dp[i-1][j-1]；否则取插/删/替三者最小值+1",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"horse → ros，最少3步","visual":"horse→rorse(替h→r) →rose(删r中间的o?)\n实际: horse→rorse→orse→rorse... 不对\n正确: horse →(删e)→hors→(替o→o跳过)→... min=3"},
      {"step":2,"title":"🔄 DP转移","desc":"dp表(m+1)×(n+1)，初始化边界","visual":"dp[i][0]=i (全删)\ndp[0][j]=j (全插)\nif w1[i-1]==w2[j-1]: dp[i][j]=dp[i-1][j-1]\nelse: dp[i][j]=1+min(\n  dp[i-1][j],   # 删\n  dp[i][j-1],   # 插\n  dp[i-1][j-1]  # 替\n)"}
    ],
    "flowchart": "flowchart TD\n    A[dp-i-0=i, dp-0-j=j] --> B[遍历i,j]\n    B --> C{w1-i-1==w2-j-1?}\n    C -->|是| D[dp-i-j=dp-i-1-j-1]\n    C -->|否| E[dp-i-j=1+min-删,插,替]\n    D --> B\n    E --> B\n    B -->|完| F[返回dp-m-n]",
    "complexity": {"time":"O(m×n)","timeCn":"填满DP表","space":"O(m×n)","spaceCn":"可用滚动数组优化"},
    "solution": {
      "python": "class Solution:\n    def minDistance(self, word1: str, word2: str) -> int:\n        m, n = len(word1), len(word2)\n        dp = [[0]*(n+1) for _ in range(m+1)]\n        for i in range(m+1): dp[i][0] = i\n        for j in range(n+1): dp[0][j] = j\n        for i in range(1, m+1):\n            for j in range(1, n+1):\n                if word1[i-1] == word2[j-1]:\n                    dp[i][j] = dp[i-1][j-1]\n                else:\n                    dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])\n        return dp[m][n]",
      "java": "class Solution {\n    public int minDistance(String word1, String word2) {\n        int m = word1.length(), n = word2.length();\n        int[][] dp = new int[m+1][n+1];\n        for (int i = 0; i <= m; i++) dp[i][0] = i;\n        for (int j = 0; j <= n; j++) dp[0][j] = j;\n        for (int i = 1; i <= m; i++)\n            for (int j = 1; j <= n; j++)\n                if (word1.charAt(i-1) == word2.charAt(j-1)) dp[i][j] = dp[i-1][j-1];\n                else dp[i][j] = 1 + Math.min(dp[i-1][j-1], Math.min(dp[i-1][j], dp[i][j-1]));\n        return dp[m][n];\n    }\n}",
      "javascript": "var minDistance = function(word1, word2) {\n    const m = word1.length, n = word2.length;\n    const dp = Array.from({length:m+1},(_,i)=>[i,...new Array(n).fill(0)]);\n    for (let j = 0; j <= n; j++) dp[0][j] = j;\n    for (let i = 1; i <= m; i++)\n        for (let j = 1; j <= n; j++)\n            dp[i][j] = word1[i-1]===word2[j-1] ? dp[i-1][j-1] : 1+Math.min(dp[i-1][j-1],dp[i-1][j],dp[i][j-1]);\n    return dp[m][n];\n};"
    }
  },
  {
    "id": 74,
    "title": "Search a 2D Matrix",
    "titleCn": "搜索二维矩阵",
    "slug": "search-a-2d-matrix",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Apple"],
    "frequency": 82,
    "tags": ["数组","二分查找","矩阵"],
    "category": "二分查找",
    "simpleExplanation": "矩阵每行升序，每行第一个大于上一行最后一个。可以把整个矩阵看成一个有序一维数组，用二分查找。mid 对应矩阵中的 matrix[mid//n][mid%n]。",
    "keyInsight": "💡 把矩阵看成一维有序数组，二分：第k个元素 = matrix[k//n][k%n]",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"目标=3，矩阵展开为[1,3,5,7,10,11,16,20,23]","visual":"[[1, 3, 5, 7],\n [10,11,16,20],\n [23,30,34,60]]\n展开: 0 1 2 3 4 5 6 7 8\n索引4=10,在row=4//4=1,col=4%4=0"},
      {"step":2,"title":"🔄 二分","desc":"l=0, r=m*n-1，每次计算行列坐标","visual":"while l<=r:\n  mid=(l+r)//2\n  val=matrix[mid//n][mid%n]\n  if val==target: return True\n  elif val<target: l=mid+1\n  else: r=mid-1\nreturn False"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, r=m×n-1] --> B{l<=r?}\n    B -->|否| C[返回 False]\n    B -->|是| D[mid=l+r//2]\n    D --> E[val=matrix-mid//n-mid%n]\n    E --> F{val==target?}\n    F -->|是| G[返回 True]\n    F -->|否| H{val<target?}\n    H -->|是| I[l=mid+1]\n    H -->|否| J[r=mid-1]\n    I --> B\n    J --> B",
    "complexity": {"time":"O(log(m×n))","timeCn":"对m*n个元素二分","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def searchMatrix(self, matrix, target: int) -> bool:\n        m, n = len(matrix), len(matrix[0])\n        l, r = 0, m * n - 1\n        while l <= r:\n            mid = (l + r) // 2\n            val = matrix[mid // n][mid % n]\n            if val == target: return True\n            elif val < target: l = mid + 1\n            else: r = mid - 1\n        return False",
      "java": "class Solution {\n    public boolean searchMatrix(int[][] matrix, int target) {\n        int m = matrix.length, n = matrix[0].length;\n        int l = 0, r = m * n - 1;\n        while (l <= r) {\n            int mid = (l + r) / 2;\n            int val = matrix[mid / n][mid % n];\n            if (val == target) return true;\n            else if (val < target) l = mid + 1;\n            else r = mid - 1;\n        }\n        return false;\n    }\n}",
      "javascript": "var searchMatrix = function(matrix, target) {\n    const m = matrix.length, n = matrix[0].length;\n    let l = 0, r = m * n - 1;\n    while (l <= r) {\n        const mid = (l + r) >> 1;\n        const val = matrix[Math.floor(mid/n)][mid%n];\n        if (val === target) return true;\n        else if (val < target) l = mid + 1;\n        else r = mid - 1;\n    }\n    return false;\n};"
    }
  },
  {
    "id": 139,
    "title": "Word Break",
    "titleCn": "单词拆分",
    "slug": "word-break",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Bloomberg"],
    "frequency": 90,
    "tags": ["哈希表","字符串","动态规划"],
    "category": "动态规划",
    "simpleExplanation": "判断字符串 s 能否被字典里的单词拼接成。动态规划：dp[i] 表示前 i 个字符能否被单词表完全分词，若 dp[j] 为 True 且 s[j:i] 在字典中，则 dp[i] = True。",
    "keyInsight": "💡 dp[i]=True 若存在 j<i 使 dp[j]=True 且 s[j:i] 在字典中",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"s=\"leetcode\", words=[\"leet\",\"code\"] → True","visual":"dp[0]=True (空串)\ndp[4]: s[0:4]=\"leet\"在字典 且 dp[0]=True → dp[4]=True\ndp[8]: s[4:8]=\"code\"在字典 且 dp[4]=True → dp[8]=True ✅"},
      {"step":2,"title":"🔄 DP填表","desc":"外循环i从1到n，内循环j从0到i","visual":"dp=[True]+[False]*n\nword_set=set(wordDict)\nfor i in range(1,n+1):\n  for j in range(i):\n    if dp[j] and s[j:i] in word_set:\n      dp[i]=True\n      break\nreturn dp[n]"}
    ],
    "flowchart": "flowchart TD\n    A[dp-0=True, word_set] --> B[i从1到n]\n    B --> C[j从0到i-1]\n    C --> D{dp-j且s-j:i在字典?}\n    D -->|是| E[dp-i=True, break]\n    D -->|否| C\n    E --> B\n    B -->|完| F[返回dp-n]",
    "complexity": {"time":"O(n²)","timeCn":"两层循环，每次切片O(n)→实际O(n³)可优化","space":"O(n)","spaceCn":"dp数组和字典集合"},
    "solution": {
      "python": "class Solution:\n    def wordBreak(self, s: str, wordDict) -> bool:\n        n = len(s)\n        dp = [False] * (n + 1)\n        dp[0] = True\n        word_set = set(wordDict)\n        for i in range(1, n + 1):\n            for j in range(i):\n                if dp[j] and s[j:i] in word_set:\n                    dp[i] = True\n                    break\n        return dp[n]",
      "java": "class Solution {\n    public boolean wordBreak(String s, List<String> wordDict) {\n        int n = s.length();\n        boolean[] dp = new boolean[n + 1];\n        dp[0] = true;\n        Set<String> set = new HashSet<>(wordDict);\n        for (int i = 1; i <= n; i++)\n            for (int j = 0; j < i; j++)\n                if (dp[j] && set.contains(s.substring(j, i))) {\n                    dp[i] = true; break;\n                }\n        return dp[n];\n    }\n}",
      "javascript": "var wordBreak = function(s, wordDict) {\n    const n = s.length, set = new Set(wordDict);\n    const dp = new Array(n+1).fill(false);\n    dp[0] = true;\n    for (let i = 1; i <= n; i++)\n        for (let j = 0; j < i; j++)\n            if (dp[j] && set.has(s.slice(j,i))) { dp[i]=true; break; }\n    return dp[n];\n};"
    }
  },
  {
    "id": 207,
    "title": "Course Schedule",
    "titleCn": "课程表",
    "slug": "course-schedule",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Microsoft"],
    "frequency": 87,
    "tags": ["深度优先搜索","广度优先搜索","图","拓扑排序"],
    "category": "图",
    "simpleExplanation": "有 n 门课，有些课有先修要求（a 要先上 b）。判断能否修完所有课，本质是判断有向图是否有环——有环则无法完成。用拓扑排序（BFS/Kahn算法）：入度为0的课先上，不断去掉已上的课，看能不能排完。",
    "keyInsight": "💡 拓扑排序（BFS）：入度0入队，消除边后再入队，最终队列处理数==n则无环",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"n=4, [[1,0],[2,0],[3,1],[3,2]] → True（可以完成）","visual":"0→1→3\n0→2→3\n课0→课1→课3\n       ↑\n课0→课2\n无环，可以完成 ✅"},
      {"step":2,"title":"🔄 Kahn算法","desc":"统计入度，入度0入队，BFS消除依赖","visual":"in_degree=[0]*n\nadj=建邻接表\nqueue=[入度为0的节点]\ncount=0\nwhile queue:\n  u=dequeue; count++\n  for v in adj[u]: in_degree[v]-=1; if 0: enqueue\nreturn count==n"}
    ],
    "flowchart": "flowchart TD\n    A[建图,统计入度] --> B[入度0的节点入队]\n    B --> C[BFS: 取出节点u]\n    C --> D[count++]\n    D --> E[减少u的邻居入度]\n    E --> F{入度变0?}\n    F -->|是| G[入队]\n    F -->|否| C\n    G --> C\n    C -->|队空| H{count==n?}\n    H -->|是| I[True 无环]\n    H -->|否| J[False 有环]",
    "complexity": {"time":"O(V+E)","timeCn":"V节点E边各处理一次","space":"O(V+E)","spaceCn":"邻接表和队列"},
    "solution": {
      "python": "from collections import deque\nclass Solution:\n    def canFinish(self, numCourses: int, prerequisites) -> bool:\n        adj = [[] for _ in range(numCourses)]\n        in_deg = [0] * numCourses\n        for a, b in prerequisites:\n            adj[b].append(a)\n            in_deg[a] += 1\n        q = deque(i for i in range(numCourses) if in_deg[i] == 0)\n        count = 0\n        while q:\n            u = q.popleft()\n            count += 1\n            for v in adj[u]:\n                in_deg[v] -= 1\n                if in_deg[v] == 0:\n                    q.append(v)\n        return count == numCourses",
      "java": "class Solution {\n    public boolean canFinish(int n, int[][] prereqs) {\n        List<List<Integer>> adj = new ArrayList<>();\n        int[] inDeg = new int[n];\n        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());\n        for (int[] p : prereqs) { adj.get(p[1]).add(p[0]); inDeg[p[0]]++; }\n        Queue<Integer> q = new LinkedList<>();\n        for (int i = 0; i < n; i++) if (inDeg[i] == 0) q.offer(i);\n        int cnt = 0;\n        while (!q.isEmpty()) {\n            int u = q.poll(); cnt++;\n            for (int v : adj.get(u)) if (--inDeg[v] == 0) q.offer(v);\n        }\n        return cnt == n;\n    }\n}",
      "javascript": "var canFinish = function(numCourses, prerequisites) {\n    const adj = Array.from({length:numCourses},()=>[]);\n    const inDeg = new Array(numCourses).fill(0);\n    for (const [a,b] of prerequisites) { adj[b].push(a); inDeg[a]++; }\n    const q = [];\n    for (let i = 0; i < numCourses; i++) if (inDeg[i]===0) q.push(i);\n    let cnt = 0;\n    while (q.length) {\n        const u = q.shift(); cnt++;\n        for (const v of adj[u]) if (--inDeg[v]===0) q.push(v);\n    }\n    return cnt === numCourses;\n};"
    }
  },
  {
    "id": 253,
    "title": "Meeting Rooms II",
    "titleCn": "会议室 II",
    "slug": "meeting-rooms-ii",
    "difficulty": "Medium",
    "companies": ["Google","Amazon","Facebook","Microsoft"],
    "frequency": 88,
    "tags": ["数组","双指针","贪心","排序","堆"],
    "category": "贪心",
    "simpleExplanation": "给一堆会议的开始结束时间，问最少需要几个会议室。方法：把开始时间和结束时间分开排序，用双指针扫描，新会议开始时若有会议已结束就复用房间，否则新开一间。",
    "keyInsight": "💡 分别排序开始/结束时间，双指针模拟：有空房则复用，否则rooms++",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[[0,30],[5,10],[15,20]] → 2个会议室","visual":"开始: [0, 5, 15]\n结束: [10,20, 30]\ni=0(start=0),j=0(end=10): 0<10→新房rooms=1,i++\ni=1(start=5),j=0(end=10): 5<10→新房rooms=2,i++\ni=2(start=15),j=0(end=10): 15>=10→空房end_ptr++,i++\n结果: rooms=2 ✅"},
      {"step":2,"title":"🔄 双指针","desc":"i遍历会议开始，j追踪最早结束","visual":"starts.sort(), ends.sort()\nrooms=0, j=0\nfor i in range(n):\n  if starts[i] < ends[j]:\n    rooms += 1  # 需要新房\n  else:\n    j += 1      # 复用，end指针移动\nreturn rooms"}
    ],
    "flowchart": "flowchart TD\n    A[分别排序starts和ends] --> B[rooms=0, j=0]\n    B --> C[i遍历0到n-1]\n    C --> D{starts-i < ends-j?}\n    D -->|是| E[rooms++]\n    D -->|否| F[j++ 有空房]\n    E --> C\n    F --> C\n    C -->|完| G[返回 rooms]",
    "complexity": {"time":"O(n log n)","timeCn":"排序主导","space":"O(n)","spaceCn":"存两个数组"},
    "solution": {
      "python": "class Solution:\n    def minMeetingRooms(self, intervals) -> int:\n        n = len(intervals)\n        if not n: return 0\n        starts = sorted(i[0] for i in intervals)\n        ends = sorted(i[1] for i in intervals)\n        rooms, j = 0, 0\n        for i in range(n):\n            if starts[i] < ends[j]:\n                rooms += 1\n            else:\n                j += 1\n        return rooms",
      "java": "class Solution {\n    public int minMeetingRooms(int[][] intervals) {\n        int n = intervals.length;\n        int[] starts = new int[n], ends = new int[n];\n        for (int i = 0; i < n; i++) { starts[i]=intervals[i][0]; ends[i]=intervals[i][1]; }\n        Arrays.sort(starts); Arrays.sort(ends);\n        int rooms = 0, j = 0;\n        for (int i = 0; i < n; i++) {\n            if (starts[i] < ends[j]) rooms++;\n            else j++;\n        }\n        return rooms;\n    }\n}",
      "javascript": "var minMeetingRooms = function(intervals) {\n    const n = intervals.length;\n    const starts = intervals.map(i=>i[0]).sort((a,b)=>a-b);\n    const ends = intervals.map(i=>i[1]).sort((a,b)=>a-b);\n    let rooms = 0, j = 0;\n    for (let i = 0; i < n; i++) {\n        if (starts[i] < ends[j]) rooms++;\n        else j++;\n    }\n    return rooms;\n};"
    }
  },
  {
    "id": 287,
    "title": "Find the Duplicate Number",
    "titleCn": "寻找重复数",
    "slug": "find-the-duplicate-number",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","Facebook"],
    "frequency": 85,
    "tags": ["数组","双指针","二分查找","位运算"],
    "category": "双指针",
    "simpleExplanation": "数组含 n+1 个数，每个数在 1到n 之间，恰好有一个重复数，找出它。经典方法：把数组看成链表（index→nums[index]），用快慢指针找环（Floyd判圈法），环的入口就是重复数。",
    "keyInsight": "💡 Floyd判圈：快慢指针找到相遇点，再用一个指针从头出发，再次相遇处就是重复数",
    "steps": [
      {"step":1,"title":"🎯 Floyd判圈","desc":"把nums[i]看作从i指向nums[i]的边","visual":"slow=fast=nums[0]\nPhase1: 找相遇点\n  slow=nums[slow], fast=nums[nums[fast]]\n  直到slow==fast\nPhase2: 找环入口\n  ptr=nums[0]\n  while ptr!=slow: ptr=nums[ptr]; slow=nums[slow]\n  ptr就是重复数 ✅"},
      {"step":2,"title":"🔄 为什么有环？","desc":"n+1个数值范围1~n，必有重复，也必有环","visual":"例: [1,3,4,2,2]\n0→1→3→2→4→2→4→...（有环，环入口2就是重复数）"}
    ],
    "flowchart": "flowchart TD\n    A[slow=fast=nums-0] --> B[slow=nums-slow\nfast=nums-nums-fast]\n    B --> C{slow==fast?}\n    C -->|否| B\n    C -->|是| D[ptr=nums-0]\n    D --> E[ptr=nums-ptr\nslow=nums-slow]\n    E --> F{ptr==slow?}\n    F -->|否| E\n    F -->|是| G[返回 ptr]",
    "complexity": {"time":"O(n)","timeCn":"快慢指针各走O(n)步","space":"O(1)","spaceCn":"只用几个指针"},
    "solution": {
      "python": "class Solution:\n    def findDuplicate(self, nums) -> int:\n        slow = fast = nums[0]\n        while True:\n            slow = nums[slow]\n            fast = nums[nums[fast]]\n            if slow == fast:\n                break\n        ptr = nums[0]\n        while ptr != slow:\n            ptr = nums[ptr]\n            slow = nums[slow]\n        return ptr",
      "java": "class Solution {\n    public int findDuplicate(int[] nums) {\n        int slow = nums[0], fast = nums[0];\n        do { slow = nums[slow]; fast = nums[nums[fast]]; } while (slow != fast);\n        int ptr = nums[0];\n        while (ptr != slow) { ptr = nums[ptr]; slow = nums[slow]; }\n        return ptr;\n    }\n}",
      "javascript": "var findDuplicate = function(nums) {\n    let slow = nums[0], fast = nums[0];\n    do { slow = nums[slow]; fast = nums[nums[fast]]; } while (slow !== fast);\n    let ptr = nums[0];\n    while (ptr !== slow) { ptr = nums[ptr]; slow = nums[slow]; }\n    return ptr;\n};"
    }
  },
  {
    "id": 295,
    "title": "Find Median from Data Stream",
    "titleCn": "数据流的中位数",
    "slug": "find-median-from-data-stream",
    "difficulty": "Hard",
    "companies": ["Amazon","Google","Microsoft","Goldman Sachs"],
    "frequency": 86,
    "tags": ["设计","双指针","数据流","排序","堆"],
    "category": "堆",
    "simpleExplanation": "动态插入数字，每次查询当前所有数的中位数。核心思想：维护两个堆：大根堆（存较小的一半）和小根堆（存较大的一半），保持两堆大小相差不超过1，中位数就在堆顶。",
    "keyInsight": "💡 大根堆存小半 + 小根堆存大半：保持 |大根堆| ≤ |小根堆|+1，中位数在堆顶",
    "steps": [
      {"step":1,"title":"🎯 举例","desc":"插入1,2,3,4,5","visual":"大根堆(小半): [1,2] → 顶=2\n小根堆(大半): [3,4,5] → 顶=3\n奇数个→中位数=大根堆顶=3\n（或按大小维护策略取中位数）"},
      {"step":2,"title":"🔄 插入逻辑","desc":"先加大根堆，调平","visual":"def addNum(num):\n  heappush(max_heap, -num)  # 大根堆取负\n  # 把大根堆最大值转给小根堆\n  heappush(min_heap, -heappop(max_heap))\n  # 若小根堆比大根堆多，则移回来\n  if len(min_heap)>len(max_heap):\n    heappush(max_heap,-heappop(min_heap))\ndef findMedian():\n  if len(max_heap)>len(min_heap): return -max_heap[0]\n  return (-max_heap[0]+min_heap[0])/2"}
    ],
    "flowchart": "flowchart TD\n    A[addNum: 先加大根堆] --> B[大根堆顶移到小根堆)\n    B --> C{小根堆大于大根堆?}\n    C -->|是| D[小根堆顶移回大根堆]\n    C -->|否| E[保持平衡]\n    F[findMedian] --> G{大根堆多一个?}\n    G -->|是| H[返回大根堆顶]\n    G -->|否| I[返回两堆顶的平均]",
    "complexity": {"time":"O(log n) addNum / O(1) findMedian","timeCn":"堆操作log n","space":"O(n)","spaceCn":"两个堆共存n个元素"},
    "solution": {
      "python": "import heapq\nclass MedianFinder:\n    def __init__(self):\n        self.max_heap = []  # 大根堆（取负）\n        self.min_heap = []  # 小根堆\n\n    def addNum(self, num: int) -> None:\n        heapq.heappush(self.max_heap, -num)\n        heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))\n        if len(self.min_heap) > len(self.max_heap):\n            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))\n\n    def findMedian(self) -> float:\n        if len(self.max_heap) > len(self.min_heap):\n            return -self.max_heap[0]\n        return (-self.max_heap[0] + self.min_heap[0]) / 2",
      "java": "class MedianFinder {\n    PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());\n    PriorityQueue<Integer> minHeap = new PriorityQueue<>();\n\n    public void addNum(int num) {\n        maxHeap.offer(num);\n        minHeap.offer(maxHeap.poll());\n        if (minHeap.size() > maxHeap.size()) maxHeap.offer(minHeap.poll());\n    }\n\n    public double findMedian() {\n        if (maxHeap.size() > minHeap.size()) return maxHeap.peek();\n        return (maxHeap.peek() + minHeap.peek()) / 2.0;\n    }\n}",
      "javascript": "// JS无内置堆，用简化版\nclass MedianFinder {\n    constructor() { this.data = []; }\n    addNum(num) {\n        let l=0,r=this.data.length;\n        while(l<r){const m=(l+r)>>1;if(this.data[m]<num)l=m+1;else r=m;}\n        this.data.splice(l,0,num);\n    }\n    findMedian() {\n        const n=this.data.length;\n        return n%2===1 ? this.data[n>>1] : (this.data[(n>>1)-1]+this.data[n>>1])/2;\n    }\n}"
    }
  }
]

def main():
    data_path = os.path.join(os.path.dirname(__file__), "problems.json")
    with open(data_path, "r", encoding="utf-8") as f:
        problems = json.load(f)

    existing_ids = {p["id"] for p in problems}
    added = 0

    for p in NEW_PROBLEMS:
        if p["id"] in existing_ids:
            print(f"  跳过(已存在): #{p['id']} {p['titleCn']}")
        else:
            problems.append(p)
            existing_ids.add(p["id"])
            print(f"  ✅ 新增: #{p['id']} {p['titleCn']}")
            added += 1

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(problems, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 批次4完成！新增 {added} 道，当前总计 {len(problems)} 道")

if __name__ == "__main__":
    main()
