#!/usr/bin/env python3
"""批次2：回溯 + 树 + 数组经典题（10道）"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 46,
    "title": "Permutations",
    "titleCn": "全排列",
    "slug": "permutations",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Google","Facebook"],
    "frequency": 87,
    "tags": ["数组","回溯"],
    "category": "回溯",
    "simpleExplanation": "给你 [1,2,3]，列出所有可能的排列顺序，一共有 3!=6 种。\n\n回溯就像「拼积木」：每次从剩下的数里选一个放到当前位置，放完所有位置就记录一个答案，然后把刚才放的拿回来，换一个继续试。",
    "keyInsight": "💡 回溯模板：选择→递归→撤销。用 used 数组标记哪些数已被用",
    "steps": [
      {"step":1,"title":"🎯 [1,2,3] 全排列树形图","desc":"把所有选择展开成树","visual":"         []\n      /   |   \\\n     1    2    3\n    / \\  / \\  / \\\n   2  3 1  3 1  2\n   |  | |  | |  |\n   3  2 3  1 2  1\n共6个叶节点，每条路径是一个排列"},
      {"step":2,"title":"🔄 回溯过程","desc":"选→递归→撤销，三步一循环","visual":"path=[], used=[F,F,F]\n选1: path=[1], used=[T,F,F]\n  选2: path=[1,2], used=[T,T,F]\n    选3: path=[1,2,3] → 记录!\n    撤3: path=[1,2]\n  撤2: path=[1]\n  选3: path=[1,3]...\n撤1: path=[]..."}
    ],
    "flowchart": "flowchart TD\n    A[backtrack-path] --> B{path长度==n?}\n    B -->|是| C[记录path副本]\n    B -->|否| D[遍历 i 从0到n-1]\n    D --> E{used-i==True?}\n    E -->|是| D\n    E -->|否| F[used-i=True, path.append-nums-i]\n    F --> G[递归 backtrack-path]\n    G --> H[撤销: used-i=False, path.pop]\n    H --> D",
    "complexity": {"time":"O(n×n!)","timeCn":"n!种排列，每个长度n","space":"O(n)","spaceCn":"递归栈+path"},
    "solution": {
      "python": "class Solution:\n    def permute(self, nums):\n        res, path, used = [], [], [False] * len(nums)\n        def backtrack():\n            if len(path) == len(nums):\n                res.append(path[:])\n                return\n            for i, num in enumerate(nums):\n                if used[i]: continue\n                used[i] = True\n                path.append(num)\n                backtrack()\n                path.pop()\n                used[i] = False\n        backtrack()\n        return res",
      "java": "class Solution {\n    List<List<Integer>> res = new ArrayList<>();\n    public List<List<Integer>> permute(int[] nums) {\n        backtrack(nums, new ArrayList<>(), new boolean[nums.length]);\n        return res;\n    }\n    void backtrack(int[] nums, List<Integer> path, boolean[] used) {\n        if (path.size() == nums.length) { res.add(new ArrayList<>(path)); return; }\n        for (int i = 0; i < nums.length; i++) {\n            if (used[i]) continue;\n            used[i] = true; path.add(nums[i]);\n            backtrack(nums, path, used);\n            path.remove(path.size()-1); used[i] = false;\n        }\n    }\n}",
      "javascript": "var permute = function(nums) {\n    const res = [], used = new Array(nums.length).fill(false);\n    function bt(path) {\n        if (path.length === nums.length) { res.push([...path]); return; }\n        for (let i = 0; i < nums.length; i++) {\n            if (used[i]) continue;\n            used[i] = true; path.push(nums[i]);\n            bt(path);\n            path.pop(); used[i] = false;\n        }\n    }\n    bt([]);\n    return res;\n};"
    }
  },
  {
    "id": 78,
    "title": "Subsets",
    "titleCn": "子集",
    "slug": "subsets",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Bloomberg"],
    "frequency": 85,
    "tags": ["数组","回溯","位运算"],
    "category": "回溯",
    "simpleExplanation": "给你 [1,2,3]，列出所有子集（包括空集和本身），一共 2³=8 个。\n\n回溯：从每个位置开始，可以选或不选当前元素，每次进入递归都把当前路径记录为一个子集。",
    "keyInsight": "💡 每进一层递归都记录当前路径；从 start 开始避免重复",
    "steps": [
      {"step":1,"title":"🎯 子集树","desc":"[1,2,3] 的所有子集","visual":"[] ← 空集\n[1] [2] [3]\n[1,2] [1,3] [2,3]\n[1,2,3]\n共8个"},
      {"step":2,"title":"🔄 回溯过程","desc":"每次都记录，然后从start往后继续选","visual":"bt(0,[]):  记录[]\n  bt(1,[1]): 记录[1]\n    bt(2,[1,2]): 记录[1,2]\n      bt(3,[1,2,3]): 记录[1,2,3]\n    bt(3,[1,3]): 记录[1,3]\n  bt(2,[2]): 记录[2]\n    bt(3,[2,3]): 记录[2,3]\n  bt(3,[3]): 记录[3]"}
    ],
    "flowchart": "flowchart TD\n    A[backtrack-start,path] --> B[记录 path 副本]\n    B --> C[i 从 start 到 n-1]\n    C --> D[path.append-nums-i]\n    D --> E[backtrack-i+1,path]\n    E --> F[path.pop]\n    F --> C",
    "complexity": {"time":"O(n×2ⁿ)","timeCn":"2ⁿ个子集，每个最多长度n","space":"O(n)","spaceCn":"递归栈深度"},
    "solution": {
      "python": "class Solution:\n    def subsets(self, nums):\n        res, path = [], []\n        def backtrack(start):\n            res.append(path[:])\n            for i in range(start, len(nums)):\n                path.append(nums[i])\n                backtrack(i + 1)\n                path.pop()\n        backtrack(0)\n        return res",
      "java": "class Solution {\n    List<List<Integer>> res = new ArrayList<>();\n    public List<List<Integer>> subsets(int[] nums) {\n        backtrack(nums, 0, new ArrayList<>());\n        return res;\n    }\n    void backtrack(int[] nums, int start, List<Integer> path) {\n        res.add(new ArrayList<>(path));\n        for (int i = start; i < nums.length; i++) {\n            path.add(nums[i]);\n            backtrack(nums, i + 1, path);\n            path.remove(path.size() - 1);\n        }\n    }\n}",
      "javascript": "var subsets = function(nums) {\n    const res = [];\n    function bt(start, path) {\n        res.push([...path]);\n        for (let i = start; i < nums.length; i++) {\n            path.push(nums[i]);\n            bt(i + 1, path);\n            path.pop();\n        }\n    }\n    bt(0, []);\n    return res;\n};"
    }
  },
  {
    "id": 101,
    "title": "Symmetric Tree",
    "titleCn": "对称二叉树",
    "slug": "symmetric-tree",
    "difficulty": "Easy",
    "companies": ["Amazon","Microsoft","Google","Apple"],
    "frequency": 83,
    "tags": ["树","深度优先搜索","广度优先搜索"],
    "category": "树",
    "simpleExplanation": "判断一棵二叉树是否左右对称（像镜子一样）。递归判断：左子树的左节点要等于右子树的右节点，左子树的右节点要等于右子树的左节点。",
    "keyInsight": "💡 对称 = 左子树的左 vs 右子树的右，左子树的右 vs 右子树的左",
    "steps": [
      {"step":1,"title":"🎯 对称示例","desc":"根的左右子树互为镜像","visual":"    1\n   / \\\n  2   2   ← 对称 ✅\n /\\ /\\\n3 4 4 3\n\n    1\n   / \\\n  2   2   ← 不对称 ❌\n  \\   \\\n   3   3"},
      {"step":2,"title":"🔑 递归判断","desc":"同时递归比较两个子树","visual":"isMirror(left, right):\n  if both None → True\n  if one is None → False\n  if left.val != right.val → False\n  return isMirror(left.left, right.right)\n      and isMirror(left.right, right.left)"}
    ],
    "flowchart": "flowchart TD\n    A[isMirror-L,R] --> B{L和R都是None?}\n    B -->|是| C[True]\n    B -->|否| D{L或R其一是None?}\n    D -->|是| E[False]\n    D -->|否| F{L.val==R.val?}\n    F -->|否| G[False]\n    F -->|是| H[isMirror-L.left,R.right 且 isMirror-L.right,R.left]",
    "complexity": {"time":"O(n)","timeCn":"每个节点访问一次","space":"O(h)","spaceCn":"递归栈高度"},
    "solution": {
      "python": "class Solution:\n    def isSymmetric(self, root) -> bool:\n        def isMirror(l, r):\n            if not l and not r: return True\n            if not l or not r: return False\n            return l.val == r.val and isMirror(l.left, r.right) and isMirror(l.right, r.left)\n        return isMirror(root.left, root.right)",
      "java": "class Solution {\n    public boolean isSymmetric(TreeNode root) {\n        return isMirror(root.left, root.right);\n    }\n    boolean isMirror(TreeNode l, TreeNode r) {\n        if (l == null && r == null) return true;\n        if (l == null || r == null) return false;\n        return l.val == r.val && isMirror(l.left, r.right) && isMirror(l.right, r.left);\n    }\n}",
      "javascript": "var isSymmetric = function(root) {\n    function isMirror(l, r) {\n        if (!l && !r) return true;\n        if (!l || !r) return false;\n        return l.val === r.val && isMirror(l.left, r.right) && isMirror(l.right, r.left);\n    }\n    return isMirror(root.left, root.right);\n};"
    }
  },
  {
    "id": 110,
    "title": "Balanced Binary Tree",
    "titleCn": "平衡二叉树",
    "slug": "balanced-binary-tree",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","Facebook"],
    "frequency": 80,
    "tags": ["树","深度优先搜索","递归"],
    "category": "树",
    "simpleExplanation": "平衡二叉树：每个节点的左右子树高度差不超过1。递归计算每个节点的高度，如果发现某个子树不平衡就返回 -1 作为「报警信号」。",
    "keyInsight": "💡 后序遍历：先获取左右子树高度，高度差>1则返回-1标记不平衡",
    "steps": [
      {"step":1,"title":"🎯 平衡判断","desc":"每个节点左右子树高度差≤1","visual":"    3       OK: 左高2,右高2,差0✅\n   / \\\n  9  20\n    /  \\\n   15   7\n\n    1   NOT OK: 左高3,右高1,差2❌\n   /\n  2\n /\n3"},
      {"step":2,"title":"🔑 -1报警法","desc":"返回-1表示子树不平衡，否则返回真实高度","visual":"height(node):\n  if not node: return 0\n  l = height(node.left)\n  if l == -1: return -1  # 已不平衡\n  r = height(node.right)\n  if r == -1: return -1\n  if abs(l-r) > 1: return -1\n  return max(l,r) + 1"}
    ],
    "flowchart": "flowchart TD\n    A[height-node] --> B{node是None?}\n    B -->|是| C[返回0]\n    B -->|否| D[l=height-left]\n    D --> E{l==-1?}\n    E -->|是| F[返回-1]\n    E -->|否| G[r=height-right]\n    G --> H{r==-1 或 abs-l-r > 1?}\n    H -->|是| I[返回-1]\n    H -->|否| J[返回 max-l,r+1]",
    "complexity": {"time":"O(n)","timeCn":"每个节点访问一次","space":"O(h)","spaceCn":"递归栈高度"},
    "solution": {
      "python": "class Solution:\n    def isBalanced(self, root) -> bool:\n        def height(node):\n            if not node: return 0\n            l = height(node.left)\n            if l == -1: return -1\n            r = height(node.right)\n            if r == -1: return -1\n            if abs(l - r) > 1: return -1\n            return max(l, r) + 1\n        return height(root) != -1",
      "java": "class Solution {\n    public boolean isBalanced(TreeNode root) {\n        return height(root) != -1;\n    }\n    int height(TreeNode node) {\n        if (node == null) return 0;\n        int l = height(node.left);\n        if (l == -1) return -1;\n        int r = height(node.right);\n        if (r == -1) return -1;\n        if (Math.abs(l - r) > 1) return -1;\n        return Math.max(l, r) + 1;\n    }\n}",
      "javascript": "var isBalanced = function(root) {\n    function height(node) {\n        if (!node) return 0;\n        const l = height(node.left);\n        if (l === -1) return -1;\n        const r = height(node.right);\n        if (r === -1) return -1;\n        if (Math.abs(l - r) > 1) return -1;\n        return Math.max(l, r) + 1;\n    }\n    return height(root) !== -1;\n};"
    }
  },
  {
    "id": 118,
    "title": "Pascal's Triangle",
    "titleCn": "杨辉三角",
    "slug": "pascals-triangle",
    "difficulty": "Easy",
    "companies": ["Amazon","Apple","Google"],
    "frequency": 79,
    "tags": ["数组","动态规划"],
    "category": "动态规划",
    "simpleExplanation": "杨辉三角：每行首尾都是1，中间每个数等于上一行左右两个数相加。输出前 n 行。",
    "keyInsight": "💡 每行：首尾为1，中间 triangle[i][j] = triangle[i-1][j-1] + triangle[i-1][j]",
    "steps": [
      {"step":1,"title":"🎯 前5行","desc":"经典杨辉三角","visual":"[1]\n[1,1]\n[1,2,1]\n[1,3,3,1]\n[1,4,6,4,1]"},
      {"step":2,"title":"🔑 生成规则","desc":"每行基于上一行生成","visual":"row i: 长度 i+1\n  row[0] = row[-1] = 1\n  row[j] = prev[j-1] + prev[j]  (1 <= j <= i-1)"}
    ],
    "flowchart": "flowchart TD\n    A[结果=空] --> B[第1行: 加入-1]\n    B --> C[i 从 1 到 n-1]\n    C --> D[新行=[1]]\n    D --> E[j 从 1 到 i-1]\n    E --> F[新行.append-上行j-1+上行j]\n    F --> E\n    E -->|完| G[新行.append-1]\n    G --> H[结果加入新行]\n    H --> C\n    C -->|完| I[返回结果]",
    "complexity": {"time":"O(n²)","timeCn":"总元素数1+2+...+n","space":"O(n²)","spaceCn":"存储所有行"},
    "solution": {
      "python": "class Solution:\n    def generate(self, numRows: int):\n        triangle = [[1]]\n        for i in range(1, numRows):\n            row = [1]\n            for j in range(1, i):\n                row.append(triangle[i-1][j-1] + triangle[i-1][j])\n            row.append(1)\n            triangle.append(row)\n        return triangle",
      "java": "class Solution {\n    public List<List<Integer>> generate(int numRows) {\n        List<List<Integer>> tri = new ArrayList<>();\n        tri.add(List.of(1));\n        for (int i = 1; i < numRows; i++) {\n            List<Integer> row = new ArrayList<>();\n            row.add(1);\n            List<Integer> prev = tri.get(i - 1);\n            for (int j = 1; j < i; j++) row.add(prev.get(j-1) + prev.get(j));\n            row.add(1);\n            tri.add(row);\n        }\n        return tri;\n    }\n}",
      "javascript": "var generate = function(numRows) {\n    const tri = [[1]];\n    for (let i = 1; i < numRows; i++) {\n        const row = [1];\n        const prev = tri[i-1];\n        for (let j = 1; j < i; j++) row.push(prev[j-1] + prev[j]);\n        row.push(1);\n        tri.push(row);\n    }\n    return tri;\n};"
    }
  },
  {
    "id": 169,
    "title": "Majority Element",
    "titleCn": "多数元素",
    "slug": "majority-element",
    "difficulty": "Easy",
    "companies": ["Amazon","Apple","Google","Facebook"],
    "frequency": 88,
    "tags": ["数组","哈希表","排序","摩尔投票"],
    "category": "数组",
    "simpleExplanation": "数组里有一个元素出现次数超过 n/2，找出它。最巧妙的方法是「摩尔投票」：把多数派看作国王，遇到不同的元素就抵消一票，最后活下来的就是多数元素。",
    "keyInsight": "💡 摩尔投票：candidate抵消count，count=0时换候选人；多数派最终必然存活",
    "steps": [
      {"step":1,"title":"🎯 示例 [2,2,1,1,1,2,2]","desc":"2出现4次>7/2，答案是2","visual":"[2, 2, 1, 1, 1, 2, 2]\ncand=2, cnt=1\ncand=2, cnt=2\n遇到1: cnt=1\n遇到1: cnt=0 → 换候选\ncand=1, cnt=1\n遇到2: cnt=0 → 换候选\ncand=2, cnt=1\n遇到2: cnt=2\n最终 cand=2 ✅"},
      {"step":2,"title":"🔑 为什么有效","desc":"多数派 > n/2，即使每次被抵消1票，总票数还是正的","visual":"多数派出现M次(M>n/2)\n其他票最多n-M < M次\n=> 抵消完还剩 M-(n-M) = 2M-n > 0"} ],
    "flowchart": "flowchart TD\n    A[cand=nums-0, cnt=1] --> B[遍历 nums 从第2个]\n    B --> C{cnt == 0?}\n    C -->|是| D[cand=当前元素, cnt=1]\n    C -->|否| E{当前==cand?}\n    E -->|是| F[cnt++]\n    E -->|否| G[cnt--]\n    D --> B\n    F --> B\n    G --> B\n    B -->|完| H[返回 cand]",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用两个变量"},
    "solution": {
      "python": "class Solution:\n    def majorityElement(self, nums) -> int:\n        cand, cnt = nums[0], 1\n        for n in nums[1:]:\n            if cnt == 0:\n                cand, cnt = n, 1\n            elif n == cand:\n                cnt += 1\n            else:\n                cnt -= 1\n        return cand",
      "java": "class Solution {\n    public int majorityElement(int[] nums) {\n        int cand = nums[0], cnt = 1;\n        for (int i = 1; i < nums.length; i++) {\n            if (cnt == 0) { cand = nums[i]; cnt = 1; }\n            else if (nums[i] == cand) cnt++;\n            else cnt--;\n        }\n        return cand;\n    }\n}",
      "javascript": "var majorityElement = function(nums) {\n    let cand = nums[0], cnt = 1;\n    for (let i = 1; i < nums.length; i++) {\n        if (cnt === 0) { cand = nums[i]; cnt = 1; }\n        else if (nums[i] === cand) cnt++;\n        else cnt--;\n    }\n    return cand;\n};"
    }
  },
  {
    "id": 189,
    "title": "Rotate Array",
    "titleCn": "轮转数组",
    "slug": "rotate-array",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Apple"],
    "frequency": 81,
    "tags": ["数组","数学"],
    "category": "数组",
    "simpleExplanation": "把数组向右轮转 k 步，比如 [1,2,3,4,5] 转 2 步变成 [4,5,1,2,3]。\n\n技巧：三次翻转！先翻转整个数组，再翻转前k个，再翻转后n-k个。",
    "keyInsight": "💡 三次reverse：全部反转→前k反转→后n-k反转",
    "steps": [
      {"step":1,"title":"🎯 示例 k=3","desc":"[1,2,3,4,5,6,7] → [5,6,7,1,2,3,4]","visual":"原始: [1,2,3,4,5,6,7]\n1.全部翻: [7,6,5,4,3,2,1]\n2.前3翻:  [5,6,7,4,3,2,1]\n3.后4翻:  [5,6,7,1,2,3,4] ✅"},
      {"step":2,"title":"🔑 注意 k 要取模","desc":"k 可能大于 n","visual":"k = k % n\n（k=7, n=7 时 → 等于不转）"}
    ],
    "flowchart": "flowchart TD\n    A[k = k % n] --> B[reverse-0, n-1]\n    B --> C[reverse-0, k-1]\n    C --> D[reverse-k, n-1]\n    D --> E[完成]",
    "complexity": {"time":"O(n)","timeCn":"三次翻转各O(n/2)","space":"O(1)","spaceCn":"原地操作"},
    "solution": {
      "python": "class Solution:\n    def rotate(self, nums, k: int) -> None:\n        n = len(nums)\n        k %= n\n        def reverse(l, r):\n            while l < r:\n                nums[l], nums[r] = nums[r], nums[l]\n                l += 1; r -= 1\n        reverse(0, n - 1)\n        reverse(0, k - 1)\n        reverse(k, n - 1)",
      "java": "class Solution {\n    public void rotate(int[] nums, int k) {\n        int n = nums.length;\n        k %= n;\n        reverse(nums, 0, n - 1);\n        reverse(nums, 0, k - 1);\n        reverse(nums, k, n - 1);\n    }\n    void reverse(int[] nums, int l, int r) {\n        while (l < r) { int t = nums[l]; nums[l++] = nums[r]; nums[r--] = t; }\n    }\n}",
      "javascript": "var rotate = function(nums, k) {\n    const n = nums.length;\n    k %= n;\n    const rev = (l, r) => { while (l < r) { [nums[l], nums[r]] = [nums[r], nums[l]]; l++; r--; } };\n    rev(0, n - 1); rev(0, k - 1); rev(k, n - 1);\n};"
    }
  },
  {
    "id": 219,
    "title": "Contains Duplicate II",
    "titleCn": "存在重复元素 II",
    "slug": "contains-duplicate-ii",
    "difficulty": "Easy",
    "companies": ["Amazon","LinkedIn","Airbnb"],
    "frequency": 76,
    "tags": ["数组","哈希表","滑动窗口"],
    "category": "哈希",
    "simpleExplanation": "数组里是否存在两个相同的数，且它们的下标差不超过 k？用哈希表记录每个数最近出现的下标，遇到重复时检查下标差是否 ≤ k。",
    "keyInsight": "💡 哈希表记录「每个值最近的下标」，新遇到时检查距离",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[1,2,3,1], k=3 → true","visual":"i=0: seen={1:0}\ni=1: seen={1:0,2:1}\ni=2: seen={1:0,2:1,3:2}\ni=3: nums[3]=1在seen里,下标差3-0=3<=k=3 → True ✅"},
      {"step":2,"title":"📍 更新规则","desc":"找到后也要更新下标，保证记录的是最近位置","visual":"for i, num in enumerate(nums):\n  if num in seen and i - seen[num] <= k:\n    return True\n  seen[num] = i  # 更新为最新下标"}
    ],
    "flowchart": "flowchart TD\n    A[seen={}] --> B[遍历 i,num]\n    B --> C{num在seen里?}\n    C -->|是| D{i-seen-num <= k?}\n    D -->|是| E[返回 True]\n    D -->|否| F[seen-num=i]\n    C -->|否| F\n    F --> B\n    B -->|完| G[返回 False]",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(min(n,k))","spaceCn":"哈希表最多k+1个元素"},
    "solution": {
      "python": "class Solution:\n    def containsNearbyDuplicate(self, nums, k: int) -> bool:\n        seen = {}\n        for i, num in enumerate(nums):\n            if num in seen and i - seen[num] <= k:\n                return True\n            seen[num] = i\n        return False",
      "java": "class Solution {\n    public boolean containsNearbyDuplicate(int[] nums, int k) {\n        Map<Integer,Integer> seen = new HashMap<>();\n        for (int i = 0; i < nums.length; i++) {\n            if (seen.containsKey(nums[i]) && i - seen.get(nums[i]) <= k) return true;\n            seen.put(nums[i], i);\n        }\n        return false;\n    }\n}",
      "javascript": "var containsNearbyDuplicate = function(nums, k) {\n    const seen = new Map();\n    for (let i = 0; i < nums.length; i++) {\n        if (seen.has(nums[i]) && i - seen.get(nums[i]) <= k) return true;\n        seen.set(nums[i], i);\n    }\n    return false;\n};"
    }
  },
  {
    "id": 242,
    "title": "Valid Anagram",
    "titleCn": "有效的字母异位词",
    "slug": "valid-anagram",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","Google","Microsoft"],
    "frequency": 84,
    "tags": ["字符串","哈希表","排序"],
    "category": "哈希",
    "simpleExplanation": "判断两个字符串是不是「字母异位词」——包含完全相同的字母，只是顺序不同（比如 \"listen\" 和 \"silent\"）。\n\n用计数：统计 s 中每个字母出现次数，再对 t 减去，如果最后所有计数都是0就是异位词。",
    "keyInsight": "💡 26个字母计数数组：s加1，t减1，最后全为0则是异位词",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"anagram\" 和 \"nagaram\" 互为异位词","visual":"s: a(3) n(1) g(1) r(1) m(1)\nt: n(1) a(3) g(1) r(1) m(1)\n两者字母计数完全相同 ✅"},
      {"step":2,"title":"🔑 计数方法","desc":"用长度26的数组，s加1，t减1","visual":"count = [0]*26\nfor c in s: count[ord(c)-ord('a')] += 1\nfor c in t: count[ord(c)-ord('a')] -= 1\nreturn all(x==0 for x in count)"}
    ],
    "flowchart": "flowchart TD\n    A{len-s != len-t?} -->|是| B[返回 False]\n    A -->|否| C[count=26个0]\n    C --> D[遍历s,每个字母+1]\n    D --> E[遍历t,每个字母-1]\n    E --> F{count全为0?}\n    F -->|是| G[True]\n    F -->|否| H[False]",
    "complexity": {"time":"O(n)","timeCn":"遍历两个字符串","space":"O(1)","spaceCn":"固定26个字母计数"},
    "solution": {
      "python": "class Solution:\n    def isAnagram(self, s: str, t: str) -> bool:\n        if len(s) != len(t): return False\n        count = [0] * 26\n        for c in s: count[ord(c) - ord('a')] += 1\n        for c in t: count[ord(c) - ord('a')] -= 1\n        return all(x == 0 for x in count)",
      "java": "class Solution {\n    public boolean isAnagram(String s, String t) {\n        if (s.length() != t.length()) return false;\n        int[] cnt = new int[26];\n        for (char c : s.toCharArray()) cnt[c - 'a']++;\n        for (char c : t.toCharArray()) cnt[c - 'a']--;\n        for (int x : cnt) if (x != 0) return false;\n        return true;\n    }\n}",
      "javascript": "var isAnagram = function(s, t) {\n    if (s.length !== t.length) return false;\n    const cnt = new Array(26).fill(0);\n    for (const c of s) cnt[c.charCodeAt(0) - 97]++;\n    for (const c of t) cnt[c.charCodeAt(0) - 97]--;\n    return cnt.every(x => x === 0);\n};"
    }
  },
  {
    "id": 268,
    "title": "Missing Number",
    "titleCn": "丢失的数字",
    "slug": "missing-number",
    "difficulty": "Easy",
    "companies": ["Amazon","Apple","Microsoft"],
    "frequency": 82,
    "tags": ["数组","数学","位运算"],
    "category": "数组",
    "simpleExplanation": "数组包含 0 到 n 中的 n 个不同数字，找出缺少的那个。最简单：0到n的总和是 n*(n+1)/2，减去数组中所有数之和，差就是缺失的数。",
    "keyInsight": "💡 数学公式：缺失数 = n*(n+1)/2 - sum(nums)",
    "steps": [
      {"step":1,"title":"🎯 示例 [3,0,1]","desc":"n=3，0~3应有0,1,2,3，缺少2","visual":"期望和 = 3*4/2 = 6\n实际和 = 3+0+1 = 4\n缺失 = 6-4 = 2 ✅"},
      {"step":2,"title":"🔢 或用异或（XOR）","desc":"i XOR nums[i] XOR 0..n，重复的消掉","visual":"0^1^2^3 XOR 3^0^1\n= 2 ← 只出现一次的就是答案"}
    ],
    "flowchart": "flowchart TD\n    A[n = len-nums] --> B[expected = n*n+1//2]\n    B --> C[actual = sum-nums]\n    C --> D[返回 expected - actual]",
    "complexity": {"time":"O(n)","timeCn":"求和一次遍历","space":"O(1)","spaceCn":"只用常数变量"},
    "solution": {
      "python": "class Solution:\n    def missingNumber(self, nums) -> int:\n        n = len(nums)\n        return n * (n + 1) // 2 - sum(nums)",
      "java": "class Solution {\n    public int missingNumber(int[] nums) {\n        int n = nums.length, sum = 0;\n        for (int x : nums) sum += x;\n        return n * (n + 1) / 2 - sum;\n    }\n}",
      "javascript": "var missingNumber = function(nums) {\n    const n = nums.length;\n    return n * (n + 1) / 2 - nums.reduce((a, b) => a + b, 0);\n};"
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

    print(f"\n✅ 批次2完成！新增 {added} 道，当前总计 {len(problems)} 道")

if __name__ == "__main__":
    main()
