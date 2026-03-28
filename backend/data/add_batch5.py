#!/usr/bin/env python3
"""批次5：字符串 + 滑动窗口 + 栈 + 并查集经典题（10道）"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 5,
    "title": "Longest Palindromic Substring",
    "titleCn": "最长回文子串",
    "slug": "longest-palindromic-substring",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Google","Facebook"],
    "frequency": 91,
    "tags": ["字符串","动态规划"],
    "category": "字符串",
    "simpleExplanation": "找字符串中最长的回文子串。方法：中心扩展——以每个字符（或两字符间隙）为中心，向两边扩展，找到最长回文。",
    "keyInsight": "💡 中心扩展：以每个位置为中心向两边扩，记录最长回文的起止位置",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"babad\" → \"bab\" 或 \"aba\"","visual":"以a(index=1)为中心: b[a]b → \"bab\" 长度3\n以a(index=3)为中心: b[a]d → \"a\" 没扩展更多\n→ 最长: \"bab\" ✅"},
      {"step":2,"title":"🔄 中心扩展","desc":"奇数长度和偶数长度分别处理","visual":"def expand(l, r):\n  while l>=0 and r<n and s[l]==s[r]: l-=1; r+=1\n  return l+1, r-1  # 返回有效范围\n\nfor i in range(n):\n  # 奇数\n  l1,r1 = expand(i,i)\n  # 偶数\n  l2,r2 = expand(i,i+1)\n  更新最长结果"}
    ],
    "flowchart": "flowchart TD\n    A[遍历每个中心i] --> B[奇数: expand-i,i]\n    A --> C[偶数: expand-i,i+1]\n    B --> D[更新最长记录]\n    C --> D\n    D --> A\n    A -->|完| E[返回最长回文子串]",
    "complexity": {"time":"O(n²)","timeCn":"n个中心，每次扩展O(n)","space":"O(1)","spaceCn":"只记录索引"},
    "solution": {
      "python": "class Solution:\n    def longestPalindrome(self, s: str) -> str:\n        n = len(s)\n        start, max_len = 0, 1\n        def expand(l, r):\n            while l >= 0 and r < n and s[l] == s[r]:\n                l -= 1; r += 1\n            return l + 1, r - 1\n        for i in range(n):\n            for l, r in [expand(i, i), expand(i, i+1)]:\n                if r - l + 1 > max_len:\n                    max_len = r - l + 1\n                    start = l\n        return s[start:start+max_len]",
      "java": "class Solution {\n    public String longestPalindrome(String s) {\n        int n = s.length(), start = 0, maxLen = 1;\n        for (int i = 0; i < n; i++) {\n            int[] odd = expand(s, i, i), even = expand(s, i, i+1);\n            if (odd[1]-odd[0]+1 > maxLen) { maxLen=odd[1]-odd[0]+1; start=odd[0]; }\n            if (even[1]-even[0]+1 > maxLen) { maxLen=even[1]-even[0]+1; start=even[0]; }\n        }\n        return s.substring(start, start+maxLen);\n    }\n    int[] expand(String s, int l, int r) {\n        while (l>=0 && r<s.length() && s.charAt(l)==s.charAt(r)) { l--; r++; }\n        return new int[]{l+1, r-1};\n    }\n}",
      "javascript": "var longestPalindrome = function(s) {\n    const n = s.length;\n    let start = 0, maxLen = 1;\n    function expand(l, r) {\n        while (l>=0 && r<n && s[l]===s[r]) { l--; r++; }\n        return [l+1, r-1];\n    }\n    for (let i = 0; i < n; i++) {\n        for (const [l,r] of [expand(i,i), expand(i,i+1)]) {\n            if (r-l+1 > maxLen) { maxLen=r-l+1; start=l; }\n        }\n    }\n    return s.slice(start, start+maxLen);\n};"
    }
  },
  {
    "id": 17,
    "title": "Letter Combinations of a Phone Number",
    "titleCn": "电话号码的字母组合",
    "slug": "letter-combinations-of-a-phone-number",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Uber"],
    "frequency": 84,
    "tags": ["哈希表","字符串","回溯"],
    "category": "回溯",
    "simpleExplanation": "手机九宫格，给数字字符串，输出所有可能的字母组合。比如 \"23\" → 按键2(abc) × 按键3(def) = 9种组合。用回溯：逐个处理每个数字，对每个数字的所有字母分别往下递归。",
    "keyInsight": "💡 回溯：每次处理一位数字，枚举该数字对应的所有字母，递归直到处理完所有数字",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"23\" → [\"ad\",\"ae\",\"af\",\"bd\",\"be\",\"bf\",\"cd\",\"ce\",\"cf\"]","visual":"2→abc, 3→def\na→d,e,f\nb→d,e,f\nc→d,e,f"},
      {"step":2,"title":"🔄 回溯","desc":"index追踪当前处理的数字位置","visual":"def bt(index, path):\n  if index==len(digits):\n    res.append(''.join(path))\n    return\n  for c in phone[digits[index]]:\n    path.append(c)\n    bt(index+1, path)\n    path.pop()"}
    ],
    "flowchart": "flowchart TD\n    A[bt-index=0,path=[]] --> B{index==len?}\n    B -->|是| C[记录结果]\n    B -->|否| D[取digits-index对应字母]\n    D --> E[枚举每个字母]\n    E --> F[path追加]\n    F --> A\n    A --> G[path弹出]",
    "complexity": {"time":"O(4^n × n)","timeCn":"每位最多4个字母,n位","space":"O(n)","spaceCn":"递归栈深度n"},
    "solution": {
      "python": "class Solution:\n    def letterCombinations(self, digits: str):\n        if not digits: return []\n        phone = {'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}\n        res = []\n        def bt(index, path):\n            if index == len(digits):\n                res.append(''.join(path))\n                return\n            for c in phone[digits[index]]:\n                path.append(c)\n                bt(index + 1, path)\n                path.pop()\n        bt(0, [])\n        return res",
      "java": "class Solution {\n    String[] phone = {\"\",\"\",\"abc\",\"def\",\"ghi\",\"jkl\",\"mno\",\"pqrs\",\"tuv\",\"wxyz\"};\n    List<String> res = new ArrayList<>();\n    public List<String> letterCombinations(String digits) {\n        if (digits.isEmpty()) return res;\n        bt(digits, 0, new StringBuilder());\n        return res;\n    }\n    void bt(String digits, int idx, StringBuilder sb) {\n        if (idx == digits.length()) { res.add(sb.toString()); return; }\n        for (char c : phone[digits.charAt(idx)-'0'].toCharArray()) {\n            sb.append(c);\n            bt(digits, idx+1, sb);\n            sb.deleteCharAt(sb.length()-1);\n        }\n    }\n}",
      "javascript": "var letterCombinations = function(digits) {\n    if (!digits) return [];\n    const phone = {'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'};\n    const res = [];\n    function bt(idx, path) {\n        if (idx===digits.length) { res.push(path); return; }\n        for (const c of phone[digits[idx]]) bt(idx+1, path+c);\n    }\n    bt(0, '');\n    return res;\n};"
    }
  },
  {
    "id": 22,
    "title": "Generate Parentheses",
    "titleCn": "括号生成",
    "slug": "generate-parentheses",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","Facebook"],
    "frequency": 88,
    "tags": ["字符串","动态规划","回溯"],
    "category": "回溯",
    "simpleExplanation": "生成所有合法的 n 对括号组合。回溯：每次可以加左括号（只要左括号数量 < n）或右括号（只要右括号数量 < 左括号数量），这样保证括号永远合法。",
    "keyInsight": "💡 回溯：open<n可加'('，close<open可加')'，path长度==2n时记录结果",
    "steps": [
      {"step":1,"title":"🎯 示例 n=3","desc":"所有合法: [((())) (()())) (())() ()(())) ()()()] → 5种","visual":"bt(open=0,close=0,path='')\n→ 加( → bt(1,0,'(')\n  → 加( → bt(2,0,'((')\n    → 加( → (((  → 加) → ((()  → 加) → ((() → 加) → 完整..."},
      {"step":2,"title":"🔄 剪枝条件","desc":"open>=n不加左，close>=open不加右","visual":"def bt(open, close, path):\n  if len(path)==2*n:\n    res.append(path); return\n  if open<n:\n    bt(open+1, close, path+'(')\n  if close<open:\n    bt(open, close+1, path+')')"}
    ],
    "flowchart": "flowchart TD\n    A[bt-open=0,close=0,path] --> B{len==2n?}\n    B -->|是| C[记录结果]\n    B -->|否| D{open<n?}\n    D -->|是| E[加'(' bt-open+1]\n    D -->|否| F[跳过]\n    G{close<open?} -->|是| H[加')' bt-close+1]\n    G -->|否| I[跳过]\n    E --> G\n    F --> G",
    "complexity": {"time":"O(4^n/√n)","timeCn":"卡特兰数个结果","space":"O(n)","spaceCn":"递归栈深度2n"},
    "solution": {
      "python": "class Solution:\n    def generateParenthesis(self, n: int):\n        res = []\n        def bt(open, close, path):\n            if len(path) == 2 * n:\n                res.append(path)\n                return\n            if open < n:\n                bt(open + 1, close, path + '(')\n            if close < open:\n                bt(open, close + 1, path + ')')\n        bt(0, 0, '')\n        return res",
      "java": "class Solution {\n    List<String> res = new ArrayList<>();\n    public List<String> generateParenthesis(int n) {\n        bt(n, 0, 0, new StringBuilder());\n        return res;\n    }\n    void bt(int n, int open, int close, StringBuilder sb) {\n        if (sb.length() == 2*n) { res.add(sb.toString()); return; }\n        if (open < n) { sb.append('('); bt(n,open+1,close,sb); sb.deleteCharAt(sb.length()-1); }\n        if (close < open) { sb.append(')'); bt(n,open,close+1,sb); sb.deleteCharAt(sb.length()-1); }\n    }\n}",
      "javascript": "var generateParenthesis = function(n) {\n    const res = [];\n    function bt(open, close, path) {\n        if (path.length === 2*n) { res.push(path); return; }\n        if (open < n) bt(open+1, close, path+'(');\n        if (close < open) bt(open, close+1, path+')');\n    }\n    bt(0,0,'');\n    return res;\n};"
    }
  },
  {
    "id": 76,
    "title": "Minimum Window Substring",
    "titleCn": "最小覆盖子串",
    "slug": "minimum-window-substring",
    "difficulty": "Hard",
    "companies": ["Facebook","Amazon","Google","LinkedIn"],
    "frequency": 92,
    "tags": ["哈希表","字符串","滑动窗口"],
    "category": "滑动窗口",
    "simpleExplanation": "找 s 中包含 t 所有字符的最短子串。滑动窗口：右指针扩大窗口直到包含所有 t 的字符，然后左指针收缩窗口，记录最短结果，重复直到右指针到尾。",
    "keyInsight": "💡 滑动窗口：右扩到覆盖t所有字符，再左缩找最小窗口，need计数器追踪缺少的字符数",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"s=\"ADOBECODEBANC\", t=\"ABC\" → \"BANC\"","visual":"L  R\nA [A D O B E C O D E B A N C]\n→ 右扩到包含ABC: ADOBEC\n→ 左缩: DOBEC (-A不够了) → 右继续扩..."},
      {"step":2,"title":"🔑 need计数器","desc":"need=t字符频率表，missing=需要的字符总数。窗口内有had[c]>=need[c]时missing减少","visual":"missing=len(t)\nfor r in range(len(s)):\n  if s[r] in need:\n    if had[s[r]]<need[s[r]]: missing-=1\n    had[s[r]]+=1\n  while missing==0:\n    更新最短,缩小left"}
    ],
    "flowchart": "flowchart TD\n    A[need=t计数,missing=len-t] --> B[右扩r]\n    B --> C{s-r在need?}\n    C -->|是| D[had-s-r++,若需要则missing--]\n    C -->|否| E[继续]\n    D --> F{missing==0?}\n    F -->|是| G[更新最短结果]\n    G --> H[左缩l,更新had]\n    H --> F\n    F -->|否| B\n    B -->|完| I[返回最短子串]",
    "complexity": {"time":"O(|s|+|t|)","timeCn":"左右指针各走一遍s","space":"O(|t|)","spaceCn":"字符频率表"},
    "solution": {
      "python": "from collections import Counter\nclass Solution:\n    def minWindow(self, s: str, t: str) -> str:\n        need = Counter(t)\n        had = Counter()\n        missing = len(t)\n        l = 0\n        res = ''\n        for r, c in enumerate(s):\n            if need[c] > 0:\n                if had[c] < need[c]:\n                    missing -= 1\n                had[c] += 1\n            while missing == 0:\n                window = s[l:r+1]\n                if not res or len(window) < len(res):\n                    res = window\n                if s[l] in need:\n                    had[s[l]] -= 1\n                    if had[s[l]] < need[s[l]]:\n                        missing += 1\n                l += 1\n        return res",
      "java": "class Solution {\n    public String minWindow(String s, String t) {\n        int[] need = new int[128], had = new int[128];\n        int missing = t.length(), l = 0, start = 0, minLen = Integer.MAX_VALUE;\n        for (char c : t.toCharArray()) need[c]++;\n        for (int r = 0; r < s.length(); r++) {\n            if (need[s.charAt(r)] > 0) {\n                if (had[s.charAt(r)] < need[s.charAt(r)]) missing--;\n                had[s.charAt(r)]++;\n            }\n            while (missing == 0) {\n                if (r-l+1 < minLen) { minLen=r-l+1; start=l; }\n                if (need[s.charAt(l)] > 0) {\n                    had[s.charAt(l)]--;\n                    if (had[s.charAt(l)] < need[s.charAt(l)]) missing++;\n                }\n                l++;\n            }\n        }\n        return minLen==Integer.MAX_VALUE ? \"\" : s.substring(start, start+minLen);\n    }\n}",
      "javascript": "var minWindow = function(s, t) {\n    const need = {};\n    for (const c of t) need[c] = (need[c]||0)+1;\n    const had = {};\n    let missing = t.length, l = 0, res = '';\n    for (let r = 0; r < s.length; r++) {\n        const c = s[r];\n        if (need[c]) {\n            if ((had[c]||0) < need[c]) missing--;\n            had[c] = (had[c]||0)+1;\n        }\n        while (missing === 0) {\n            const w = s.slice(l, r+1);\n            if (!res || w.length < res.length) res = w;\n            const lc = s[l];\n            if (need[lc]) { had[lc]--; if (had[lc] < need[lc]) missing++; }\n            l++;\n        }\n    }\n    return res;\n};"
    }
  },
  {
    "id": 84,
    "title": "Largest Rectangle in Histogram",
    "titleCn": "柱状图中最大的矩形",
    "slug": "largest-rectangle-in-histogram",
    "difficulty": "Hard",
    "companies": ["Amazon","Google","Microsoft"],
    "frequency": 84,
    "tags": ["栈","数组","单调栈"],
    "category": "单调栈",
    "simpleExplanation": "在柱状图里找面积最大的矩形。用单调栈：维护一个递增栈，遇到比栈顶矮的柱子就弹出栈顶，用弹出的高度计算能形成的最大矩形面积。",
    "keyInsight": "💡 单调栈（递增）：弹出时以当前柱高为高，宽度为当前位置到新栈顶之间的距离",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[2,1,5,6,2,3] → 10","visual":"    6\n   56\n  256\n  256\n12256 3\n12256 3\n最大: 5×2=10 (柱5和6)"},
      {"step":2,"title":"🔄 单调栈","desc":"末尾追加0触发所有弹出操作","visual":"stack=[-1]  # 存索引\nheights.append(0)\nfor i,h in enumerate(heights):\n  while stack[-1]!=-1 and heights[stack[-1]]>=h:\n    top=stack.pop()\n    w=i-stack[-1]-1\n    area=heights[top]*w\n    max_area=max(max_area,area)\n  stack.append(i)"}
    ],
    "flowchart": "flowchart TD\n    A[stack=-1 哨兵, 末尾追加0] --> B[遍历i,h]\n    B --> C{栈顶高度>=h?}\n    C -->|是| D[弹出top]\n    D --> E[宽=i-新栈顶-1]\n    E --> F[更新最大面积]\n    F --> C\n    C -->|否| G[入栈i]\n    G --> B\n    B -->|完| H[返回最大面积]",
    "complexity": {"time":"O(n)","timeCn":"每个柱子只入栈出栈一次","space":"O(n)","spaceCn":"单调栈"},
    "solution": {
      "python": "class Solution:\n    def largestRectangleArea(self, heights) -> int:\n        heights.append(0)\n        stack = [-1]\n        max_area = 0\n        for i, h in enumerate(heights):\n            while stack[-1] != -1 and heights[stack[-1]] >= h:\n                top = stack.pop()\n                w = i - stack[-1] - 1\n                max_area = max(max_area, heights[top] * w)\n            stack.append(i)\n        return max_area",
      "java": "class Solution {\n    public int largestRectangleArea(int[] heights) {\n        int n = heights.length;\n        int[] h = Arrays.copyOf(heights, n+1);  // 末尾追加0\n        Deque<Integer> stack = new ArrayDeque<>();\n        stack.push(-1);\n        int maxArea = 0;\n        for (int i = 0; i <= n; i++) {\n            while (stack.peek() != -1 && h[stack.peek()] >= h[i]) {\n                int top = stack.pop();\n                int w = i - stack.peek() - 1;\n                maxArea = Math.max(maxArea, h[top] * w);\n            }\n            stack.push(i);\n        }\n        return maxArea;\n    }\n}",
      "javascript": "var largestRectangleArea = function(heights) {\n    heights.push(0);\n    const stack = [-1];\n    let maxArea = 0;\n    for (let i = 0; i < heights.length; i++) {\n        while (stack[stack.length-1] !== -1 && heights[stack[stack.length-1]] >= heights[i]) {\n            const top = stack.pop();\n            const w = i - stack[stack.length-1] - 1;\n            maxArea = Math.max(maxArea, heights[top]*w);\n        }\n        stack.push(i);\n    }\n    return maxArea;\n};"
    }
  },
  {
    "id": 124,
    "title": "Binary Tree Maximum Path Sum",
    "titleCn": "二叉树中的最大路径和",
    "slug": "binary-tree-maximum-path-sum",
    "difficulty": "Hard",
    "companies": ["Amazon","Microsoft","Google","Facebook"],
    "frequency": 87,
    "tags": ["树","深度优先搜索","动态规划"],
    "category": "树",
    "simpleExplanation": "二叉树中找一条路径使节点值之和最大（路径可以从任何节点到任何节点）。DFS后序遍历：对每个节点，计算经过它的最大路径和（左贡献+右贡献+当前节点），同时返回给父节点的「最大增益」（只能选左或右子路径之一）。",
    "keyInsight": "💡 后序DFS：对每节点，更新全局最大(左贡献+右贡献+val)，返回给父的增益=val+max(左,右,0)",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[-10,9,20,null,null,15,7] → 42","visual":"    -10\n    /  \\\n   9   20\n       / \\\n      15   7\n路径: 15→20→7 = 42 ✅"},
      {"step":2,"title":"🔄 后序DFS","desc":"返回给父节点的最大增益（单边）","visual":"def dfs(node):\n  if not node: return 0\n  left = max(dfs(node.left), 0)   # 负的不要\n  right = max(dfs(node.right), 0) # 负的不要\n  # 经过当前节点的路径\n  res[0] = max(res[0], node.val+left+right)\n  # 返回给父的贡献（只能选一边）\n  return node.val + max(left, right)"}
    ],
    "flowchart": "flowchart TD\n    A[dfs-node] --> B{node为空?}\n    B -->|是| C[返回0]\n    B -->|否| D[left=max-dfs-left,0]\n    D --> E[right=max-dfs-right,0]\n    E --> F[更新全局最大 val+left+right]\n    F --> G[返回 val+max-left,right]",
    "complexity": {"time":"O(n)","timeCn":"每个节点访问一次","space":"O(h)","spaceCn":"递归栈，h为树高"},
    "solution": {
      "python": "class Solution:\n    def maxPathSum(self, root) -> int:\n        self.max_sum = float('-inf')\n        def dfs(node):\n            if not node: return 0\n            left = max(dfs(node.left), 0)\n            right = max(dfs(node.right), 0)\n            self.max_sum = max(self.max_sum, node.val + left + right)\n            return node.val + max(left, right)\n        dfs(root)\n        return self.max_sum",
      "java": "class Solution {\n    int maxSum = Integer.MIN_VALUE;\n    public int maxPathSum(TreeNode root) {\n        dfs(root); return maxSum;\n    }\n    int dfs(TreeNode node) {\n        if (node == null) return 0;\n        int left = Math.max(dfs(node.left), 0);\n        int right = Math.max(dfs(node.right), 0);\n        maxSum = Math.max(maxSum, node.val + left + right);\n        return node.val + Math.max(left, right);\n    }\n}",
      "javascript": "var maxPathSum = function(root) {\n    let maxSum = -Infinity;\n    function dfs(node) {\n        if (!node) return 0;\n        const left = Math.max(dfs(node.left), 0);\n        const right = Math.max(dfs(node.right), 0);\n        maxSum = Math.max(maxSum, node.val + left + right);\n        return node.val + Math.max(left, right);\n    }\n    dfs(root);\n    return maxSum;\n};"
    }
  },
  {
    "id": 152,
    "title": "Maximum Product Subarray",
    "titleCn": "乘积最大子数组",
    "slug": "maximum-product-subarray",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","LinkedIn"],
    "frequency": 86,
    "tags": ["数组","动态规划"],
    "category": "动态规划",
    "simpleExplanation": "找连续子数组的最大乘积。因为负数×负数=正数，所以要同时维护当前最大值和最小值（最小值乘以负数可能变成最大值）。",
    "keyInsight": "💡 同时维护curMax和curMin：遇到新元素时，curMax=max(num, num×curMax, num×curMin)",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[2,3,-2,4] → 6（子数组[2,3]）","visual":"num=2: curMax=2, curMin=2\nnum=3: curMax=6, curMin=6\nnum=-2: curMax=max(-2,-2×6,-2×6)=-2, curMin=min(-2,-2×6,-2×6)=-12\nnum=4: curMax=max(4,4×(-2),4×(-12))=4\n全局最大: 6 ✅"},
      {"step":2,"title":"🔄 更新逻辑","desc":"每次先算temp保存旧curMax，防止curMin更新后影响curMax","visual":"curMax=curMin=res=nums[0]\nfor n in nums[1:]:\n  temp=curMax\n  curMax=max(n, n*curMax, n*curMin)\n  curMin=min(n, n*temp, n*curMin)\n  res=max(res,curMax)\nreturn res"}
    ],
    "flowchart": "flowchart TD\n    A[curMax=curMin=res=nums-0] --> B[遍历nums-1:]\n    B --> C[temp=curMax]\n    C --> D[curMax=max-n,n×curMax,n×curMin]\n    D --> E[curMin=min-n,n×temp,n×curMin]\n    E --> F[res=max-res,curMax]\n    F --> B\n    B -->|完| G[返回 res]",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def maxProduct(self, nums) -> int:\n        cur_max = cur_min = res = nums[0]\n        for n in nums[1:]:\n            temp = cur_max\n            cur_max = max(n, n * cur_max, n * cur_min)\n            cur_min = min(n, n * temp, n * cur_min)\n            res = max(res, cur_max)\n        return res",
      "java": "class Solution {\n    public int maxProduct(int[] nums) {\n        int curMax = nums[0], curMin = nums[0], res = nums[0];\n        for (int i = 1; i < nums.length; i++) {\n            int temp = curMax;\n            curMax = Math.max(nums[i], Math.max(nums[i]*curMax, nums[i]*curMin));\n            curMin = Math.min(nums[i], Math.min(nums[i]*temp, nums[i]*curMin));\n            res = Math.max(res, curMax);\n        }\n        return res;\n    }\n}",
      "javascript": "var maxProduct = function(nums) {\n    let curMax = nums[0], curMin = nums[0], res = nums[0];\n    for (let i = 1; i < nums.length; i++) {\n        const temp = curMax;\n        curMax = Math.max(nums[i], nums[i]*curMax, nums[i]*curMin);\n        curMin = Math.min(nums[i], nums[i]*temp, nums[i]*curMin);\n        res = Math.max(res, curMax);\n    }\n    return res;\n};"
    }
  },
  {
    "id": 200,
    "title": "Number of Islands",
    "titleCn": "岛屿数量",
    "slug": "number-of-islands",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Microsoft"],
    "frequency": 94,
    "tags": ["深度优先搜索","广度优先搜索","并查集","矩阵"],
    "category": "图",
    "simpleExplanation": "统计二维格子中岛屿的数量（连通的'1'算一个岛屿）。方法：遍历格子，遇到'1'就用DFS或BFS把整个岛屿的格子都改成'0'（标记已访问），同时岛屿数+1。",
    "keyInsight": "💡 DFS淹没岛屿：遇到'1'就dfs把连通区域全变'0'，islands计数+1",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"标准岛屿问题，4方向连通","visual":"1 1 0 0 0\n1 1 0 0 0   → 岛屿数=1\n0 0 1 0 0\n0 0 0 1 1   → 不对，这是3个岛"},
      {"step":2,"title":"🔄 DFS淹没","desc":"dfs把相邻的'1'都变成'0'","visual":"def dfs(i,j):\n  if i<0 or j<0 or i>=m or j>=n: return\n  if grid[i][j]!='1': return\n  grid[i][j]='0'\n  dfs(i+1,j);dfs(i-1,j)\n  dfs(i,j+1);dfs(i,j-1)\n\nfor i,j: if grid[i][j]=='1': islands+=1; dfs(i,j)"}
    ],
    "flowchart": "flowchart TD\n    A[遍历每格i,j] --> B{grid-i-j=='1'?}\n    B -->|是| C[islands++]\n    C --> D[DFS淹没连通岛屿]\n    D --> A\n    B -->|否| A\n    A -->|完| E[返回 islands]",
    "complexity": {"time":"O(m×n)","timeCn":"每格最多访问两次","space":"O(m×n)","spaceCn":"递归栈深度"},
    "solution": {
      "python": "class Solution:\n    def numIslands(self, grid) -> int:\n        if not grid: return 0\n        m, n = len(grid), len(grid[0])\n        def dfs(i, j):\n            if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] != '1': return\n            grid[i][j] = '0'\n            dfs(i+1,j); dfs(i-1,j); dfs(i,j+1); dfs(i,j-1)\n        islands = 0\n        for i in range(m):\n            for j in range(n):\n                if grid[i][j] == '1':\n                    islands += 1\n                    dfs(i, j)\n        return islands",
      "java": "class Solution {\n    public int numIslands(char[][] grid) {\n        int m = grid.length, n = grid[0].length, islands = 0;\n        for (int i = 0; i < m; i++)\n            for (int j = 0; j < n; j++)\n                if (grid[i][j] == '1') { islands++; dfs(grid, i, j, m, n); }\n        return islands;\n    }\n    void dfs(char[][] g, int i, int j, int m, int n) {\n        if (i<0||j<0||i>=m||j>=n||g[i][j]!='1') return;\n        g[i][j]='0';\n        dfs(g,i+1,j,m,n); dfs(g,i-1,j,m,n); dfs(g,i,j+1,m,n); dfs(g,i,j-1,m,n);\n    }\n}",
      "javascript": "var numIslands = function(grid) {\n    const m = grid.length, n = grid[0].length;\n    function dfs(i, j) {\n        if (i<0||j<0||i>=m||j>=n||grid[i][j]!=='1') return;\n        grid[i][j]='0';\n        dfs(i+1,j); dfs(i-1,j); dfs(i,j+1); dfs(i,j-1);\n    }\n    let islands = 0;\n    for (let i = 0; i < m; i++)\n        for (let j = 0; j < n; j++)\n            if (grid[i][j]==='1') { islands++; dfs(i,j); }\n    return islands;\n};"
    }
  },
  {
    "id": 239,
    "title": "Sliding Window Maximum",
    "titleCn": "滑动窗口最大值",
    "slug": "sliding-window-maximum",
    "difficulty": "Hard",
    "companies": ["Amazon","Google","Microsoft","Facebook"],
    "frequency": 88,
    "tags": ["队列","数组","滑动窗口","单调队列","堆"],
    "category": "单调队列",
    "simpleExplanation": "长度为k的滑动窗口在数组上滑动，求每个窗口的最大值。用单调递减双端队列（存索引）：队头始终是当前窗口最大值的索引，新元素入队时移除所有比它小的尾部元素。",
    "keyInsight": "💡 单调递减双端队列：队头=窗口最大值，加新元素前弹出比它小的，过期索引从队头删除",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[1,3,-1,-3,5,3,6,7], k=3 → [3,3,5,5,6,7]","visual":"[1,3,-1]: deque=[1(3)], max=3\n[3,-1,-3]: deque=[1(3)], max=3\n[-1,-3,5]: 5进队时清掉-1,-3; deque=[4(5)], max=5\n..."},
      {"step":2,"title":"🔄 双端队列","desc":"维护单调递减队列（存索引）","visual":"from collections import deque\ndq=deque()\nfor i in range(n):\n  # 移除过期元素（超出窗口左边）\n  while dq and dq[0]<i-k+1: dq.popleft()\n  # 移除比当前小的（不可能成为最大值）\n  while dq and nums[dq[-1]]<nums[i]: dq.pop()\n  dq.append(i)\n  if i>=k-1: res.append(nums[dq[0]])"}
    ],
    "flowchart": "flowchart TD\n    A[遍历i] --> B[队头过期?弹出]\n    B --> C[队尾<当前?循环弹出]\n    C --> D[i入队]\n    D --> E{i>=k-1?}\n    E -->|是| F[记录队头为最大值]\n    E -->|否| A\n    F --> A",
    "complexity": {"time":"O(n)","timeCn":"每元素最多入出队各一次","space":"O(k)","spaceCn":"双端队列最多k个元素"},
    "solution": {
      "python": "from collections import deque\nclass Solution:\n    def maxSlidingWindow(self, nums, k: int):\n        dq = deque()\n        res = []\n        for i in range(len(nums)):\n            while dq and dq[0] < i - k + 1:\n                dq.popleft()\n            while dq and nums[dq[-1]] < nums[i]:\n                dq.pop()\n            dq.append(i)\n            if i >= k - 1:\n                res.append(nums[dq[0]])\n        return res",
      "java": "class Solution {\n    public int[] maxSlidingWindow(int[] nums, int k) {\n        int n = nums.length;\n        int[] res = new int[n-k+1];\n        Deque<Integer> dq = new ArrayDeque<>();\n        for (int i = 0; i < n; i++) {\n            while (!dq.isEmpty() && dq.peekFirst() < i-k+1) dq.pollFirst();\n            while (!dq.isEmpty() && nums[dq.peekLast()] < nums[i]) dq.pollLast();\n            dq.offerLast(i);\n            if (i >= k-1) res[i-k+1] = nums[dq.peekFirst()];\n        }\n        return res;\n    }\n}",
      "javascript": "var maxSlidingWindow = function(nums, k) {\n    const dq = [], res = [];\n    for (let i = 0; i < nums.length; i++) {\n        while (dq.length && dq[0] < i-k+1) dq.shift();\n        while (dq.length && nums[dq[dq.length-1]] < nums[i]) dq.pop();\n        dq.push(i);\n        if (i >= k-1) res.push(nums[dq[0]]);\n    }\n    return res;\n};"
    }
  },
  {
    "id": 399,
    "title": "Evaluate Division",
    "titleCn": "除法求值",
    "slug": "evaluate-division",
    "difficulty": "Medium",
    "companies": ["Google","Amazon","Facebook"],
    "frequency": 82,
    "tags": ["深度优先搜索","广度优先搜索","并查集","图","数组","字符串"],
    "category": "图",
    "simpleExplanation": "给出一些变量之间的除法关系（比如 a/b=2.0），然后查询任意两变量的除法结果。建图：把每个除法关系建成带权有向边，查询时在图上做DFS找路径，乘上路径上的权重。",
    "keyInsight": "💡 带权有向图 + DFS：a/b=2 建边 a→b=2, b→a=0.5；查询a/c = DFS找a到c的路径乘积",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"equations=[[a,b],[b,c]], values=[2.0,3.0]，查询a/c=6","visual":"图: a→b=2, b→a=0.5, b→c=3, c→b=1/3\n查a/c: a→b(×2)→c(×3) = 6 ✅"},
      {"step":2,"title":"🔄 DFS建图","desc":"邻接表存(邻居,权重)，DFS累乘到达目标","visual":"graph=defaultdict(dict)\nfor (A,B),v in zip(equations,values):\n  graph[A][B]=v; graph[B][A]=1/v\ndef dfs(src,dst,visited):\n  if src not in graph: return -1\n  if src==dst: return 1.0\n  visited.add(src)\n  for nbr,w in graph[src].items():\n    if nbr not in visited:\n      r=dfs(nbr,dst,visited)\n      if r!=-1: return w*r\n  return -1"}
    ],
    "flowchart": "flowchart TD\n    A[建带权有向图] --> B[遍历每个查询-p,q]\n    B --> C{p或q不存在?}\n    C -->|是| D[结果=-1]\n    C -->|否| E[DFS-p,q,visited]\n    E --> F[沿路乘积]\n    F --> G[找到目标返回乘积]\n    F --> H[找不到返回-1]",
    "complexity": {"time":"O((N+Q)×E)","timeCn":"N方程E边Q查询","space":"O(N+E)","spaceCn":"图存储"},
    "solution": {
      "python": "from collections import defaultdict\nclass Solution:\n    def calcEquation(self, equations, values, queries):\n        graph = defaultdict(dict)\n        for (A, B), v in zip(equations, values):\n            graph[A][B] = v\n            graph[B][A] = 1 / v\n        def dfs(src, dst, visited):\n            if src not in graph: return -1.0\n            if src == dst: return 1.0\n            visited.add(src)\n            for nbr, w in graph[src].items():\n                if nbr not in visited:\n                    r = dfs(nbr, dst, visited)\n                    if r != -1.0: return w * r\n            return -1.0\n        return [dfs(p, q, set()) for p, q in queries]",
      "java": "class Solution {\n    Map<String,Map<String,Double>> graph = new HashMap<>();\n    public double[] calcEquation(List<List<String>> equations, double[] values, List<List<String>> queries) {\n        for (int i = 0; i < equations.size(); i++) {\n            String A=equations.get(i).get(0), B=equations.get(i).get(1);\n            graph.computeIfAbsent(A,k->new HashMap<>()).put(B,values[i]);\n            graph.computeIfAbsent(B,k->new HashMap<>()).put(A,1/values[i]);\n        }\n        double[] res = new double[queries.size()];\n        for (int i = 0; i < queries.size(); i++)\n            res[i] = dfs(queries.get(i).get(0), queries.get(i).get(1), new HashSet<>());\n        return res;\n    }\n    double dfs(String src, String dst, Set<String> vis) {\n        if (!graph.containsKey(src)) return -1;\n        if (src.equals(dst)) return 1.0;\n        vis.add(src);\n        for (Map.Entry<String,Double> e : graph.get(src).entrySet()) {\n            if (!vis.contains(e.getKey())) {\n                double r = dfs(e.getKey(), dst, vis);\n                if (r != -1) return e.getValue() * r;\n            }\n        }\n        return -1;\n    }\n}",
      "javascript": "var calcEquation = function(equations, values, queries) {\n    const graph = new Map();\n    equations.forEach(([A,B],i)=>{\n        if(!graph.has(A))graph.set(A,new Map());\n        if(!graph.has(B))graph.set(B,new Map());\n        graph.get(A).set(B,values[i]);\n        graph.get(B).set(A,1/values[i]);\n    });\n    function dfs(src,dst,vis){\n        if(!graph.has(src))return -1;\n        if(src===dst)return 1;\n        vis.add(src);\n        for(const[nbr,w]of graph.get(src)){\n            if(!vis.has(nbr)){const r=dfs(nbr,dst,vis);if(r!==-1)return w*r;}\n        }\n        return -1;\n    }\n    return queries.map(([p,q])=>dfs(p,q,new Set()));\n};"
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

    print(f"\n✅ 批次5完成！新增 {added} 道，当前总计 {len(problems)} 道")

if __name__ == "__main__":
    main()
