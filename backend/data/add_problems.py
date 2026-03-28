#!/usr/bin/env python3
"""追加 20 道高频面试题到 problems.json"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 11,
    "title": "Container With Most Water",
    "titleCn": "盛最多水的容器",
    "slug": "container-with-most-water",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Microsoft"],
    "frequency": 91,
    "tags": ["数组","双指针","贪心"],
    "category": "双指针",
    "simpleExplanation": "给你一排木桩，每根高度不同，你要在里面选两根，中间装水。水的容量 = 两根中较矮的那根 × 它们之间的距离。\n\n双指针：左指针从最左，右指针从最右，每次把较矮的那根向中间移动——因为宽度已经在缩小，只有换一根更高的才有可能装更多水。",
    "keyInsight": "💡 贪心：每次移动较矮的指针，因为移动较高的只会让结果更差",
    "steps": [
      {"step":1,"title":"🎯 问题理解","desc":"数组 [1,8,6,2,5,4,8,3,7]，选两根柱子围成最大容积","visual":"高度: 1 8 6 2 5 4 8 3 7\n       0 1 2 3 4 5 6 7 8\n\n选 i=1(高8) 和 i=8(高7)\n容积 = min(8,7) × (8-1) = 7 × 7 = 49 ✅"},
      {"step":2,"title":"🔄 双指针移动规则","desc":"左右指针向中间夹逼，每次移动较矮的一侧","visual":"初始: L=0(高1), R=8(高7)\n容积 = min(1,7)×8 = 8, 移动较矮的L\nL=1(高8), R=8(高7)\n容积 = min(8,7)×7 = 49 ← 最大!\nL=1(高8), R=7(高3)\n容积 = min(8,3)×6 = 18 ..."}
    ],
    "flowchart": "flowchart TD\n    A[L=0, R=n-1, ans=0] --> B[计算 area=min-h-L,h-R × R-L]\n    B --> C[ans = max-ans, area]\n    C --> D{h-L < h-R ?}\n    D -->|是| E[L++]\n    D -->|否| F[R--]\n    E --> G{L < R ?}\n    F --> G\n    G -->|是| B\n    G -->|否| H[返回 ans]",
    "complexity": {"time":"O(n)","timeCn":"双指针各走一遍","space":"O(1)","spaceCn":"只用两个指针"},
    "solution": {
      "python": "class Solution:\n    def maxArea(self, height: List[int]) -> int:\n        l, r = 0, len(height) - 1\n        ans = 0\n        while l < r:\n            ans = max(ans, min(height[l], height[r]) * (r - l))\n            if height[l] < height[r]:\n                l += 1\n            else:\n                r -= 1\n        return ans",
      "java": "class Solution {\n    public int maxArea(int[] height) {\n        int l = 0, r = height.length - 1, ans = 0;\n        while (l < r) {\n            ans = Math.max(ans, Math.min(height[l], height[r]) * (r - l));\n            if (height[l] < height[r]) l++;\n            else r--;\n        }\n        return ans;\n    }\n}",
      "javascript": "var maxArea = function(height) {\n    let l = 0, r = height.length - 1, ans = 0;\n    while (l < r) {\n        ans = Math.max(ans, Math.min(height[l], height[r]) * (r - l));\n        if (height[l] < height[r]) l++;\n        else r--;\n    }\n    return ans;\n};"
    }
  },
  {
    "id": 19,
    "title": "Remove Nth Node From End of List",
    "titleCn": "删除链表的倒数第 N 个节点",
    "slug": "remove-nth-node-from-end-of-list",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Facebook"],
    "frequency": 85,
    "tags": ["链表","双指针"],
    "category": "链表",
    "simpleExplanation": "链表就像排队的人，只能从前往后看，看不到倒数第几个。\n\n妙招：用两个指针，快指针先走 N 步，然后快慢指针同时走，等快指针到达终点，慢指针正好在倒数第 N+1 个位置，把它的 next 跳过一个就删掉了。",
    "keyInsight": "💡 快慢指针：快指针先走N步，再一起走，快到头时慢在倒数第N+1个",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"链表 1→2→3→4→5，删除倒数第2个（节点4）","visual":"1 → 2 → 3 → 4 → 5\n删倒数第2: 1 → 2 → 3 → 5"},
      {"step":2,"title":"🚀 快慢指针","desc":"用虚拟头节点简化边界处理","visual":"dummy → 1 → 2 → 3 → 4 → 5\n快指针先走N=2步: 快在3, 慢在dummy\n一起走直到快到末尾(5): 快在5, 慢在3\n删掉 slow.next(4): slow.next = slow.next.next"}
    ],
    "flowchart": "flowchart TD\n    A[创建dummy节点] --> B[fast=dummy, slow=dummy]\n    B --> C[fast 先走 n+1 步]\n    C --> D[fast 和 slow 同时走直到 fast=None]\n    D --> E[slow.next = slow.next.next]\n    E --> F[返回 dummy.next]",
    "complexity": {"time":"O(L)","timeCn":"L为链表长度，只遍历一次","space":"O(1)","spaceCn":"只用两个指针"},
    "solution": {
      "python": "class Solution:\n    def removeNthFromEnd(self, head, n: int):\n        dummy = ListNode(0, head)\n        fast = slow = dummy\n        for _ in range(n + 1):\n            fast = fast.next\n        while fast:\n            fast = fast.next\n            slow = slow.next\n        slow.next = slow.next.next\n        return dummy.next",
      "java": "class Solution {\n    public ListNode removeNthFromEnd(ListNode head, int n) {\n        ListNode dummy = new ListNode(0, head);\n        ListNode fast = dummy, slow = dummy;\n        for (int i = 0; i <= n; i++) fast = fast.next;\n        while (fast != null) { fast = fast.next; slow = slow.next; }\n        slow.next = slow.next.next;\n        return dummy.next;\n    }\n}",
      "javascript": "var removeNthFromEnd = function(head, n) {\n    const dummy = new ListNode(0, head);\n    let fast = dummy, slow = dummy;\n    for (let i = 0; i <= n; i++) fast = fast.next;\n    while (fast) { fast = fast.next; slow = slow.next; }\n    slow.next = slow.next.next;\n    return dummy.next;\n};"
    }
  },
  {
    "id": 33,
    "title": "Search in Rotated Sorted Array",
    "titleCn": "搜索旋转排序数组",
    "slug": "search-in-rotated-sorted-array",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Facebook","Google"],
    "frequency": 88,
    "tags": ["数组","二分查找"],
    "category": "二分查找",
    "simpleExplanation": "有一个有序数组，但在某个位置被「折断」旋转了，比如 [4,5,6,7,0,1,2]。还是用二分查找，但每次判断：左半或右半哪段是有序的，然后判断目标值落在哪段里。",
    "keyInsight": "💡 旋转数组二分：每次找出「哪半段是连续有序的」，再决定往哪走",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"数组 [4,5,6,7,0,1,2]，找 target=0","visual":"[4, 5, 6, 7, 0, 1, 2]\n mid=7, 左半[4,5,6,7]有序\n0不在[4,7]之间 → 去右半找\n右半[0,1,2], mid=1\n0在[0,1]左边 → 去左半\n找到 0 ✅"},
      {"step":2,"title":"🔑 判断逻辑","desc":"每次检查左半是否有序（nums[l] <= nums[mid]）","visual":"条件: nums[l] <= nums[mid]  → 左半有序\n  如果 nums[l] <= target < nums[mid] → 去左\n  否则 → 去右\n\n否则右半有序\n  如果 nums[mid] < target <= nums[r] → 去右\n  否则 → 去左"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, r=n-1] --> B[mid = l+r//2]\n    B --> C{nums-mid == target?}\n    C -->|是| D[返回 mid]\n    C -->|否| E{左半有序? nums-l<=nums-mid}\n    E -->|是| F{target 在左半范围?}\n    F -->|是| G[r = mid-1]\n    F -->|否| H[l = mid+1]\n    E -->|否| I{target 在右半范围?}\n    I -->|是| J[l = mid+1]\n    I -->|否| K[r = mid-1]",
    "complexity": {"time":"O(log n)","timeCn":"二分查找","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def search(self, nums: List[int], target: int) -> int:\n        l, r = 0, len(nums) - 1\n        while l <= r:\n            mid = (l + r) // 2\n            if nums[mid] == target:\n                return mid\n            if nums[l] <= nums[mid]:  # 左半有序\n                if nums[l] <= target < nums[mid]:\n                    r = mid - 1\n                else:\n                    l = mid + 1\n            else:  # 右半有序\n                if nums[mid] < target <= nums[r]:\n                    l = mid + 1\n                else:\n                    r = mid - 1\n        return -1",
      "java": "class Solution {\n    public int search(int[] nums, int target) {\n        int l = 0, r = nums.length - 1;\n        while (l <= r) {\n            int mid = (l + r) / 2;\n            if (nums[mid] == target) return mid;\n            if (nums[l] <= nums[mid]) {\n                if (nums[l] <= target && target < nums[mid]) r = mid - 1;\n                else l = mid + 1;\n            } else {\n                if (nums[mid] < target && target <= nums[r]) l = mid + 1;\n                else r = mid - 1;\n            }\n        }\n        return -1;\n    }\n}",
      "javascript": "var search = function(nums, target) {\n    let l = 0, r = nums.length - 1;\n    while (l <= r) {\n        const mid = (l + r) >> 1;\n        if (nums[mid] === target) return mid;\n        if (nums[l] <= nums[mid]) {\n            if (nums[l] <= target && target < nums[mid]) r = mid - 1;\n            else l = mid + 1;\n        } else {\n            if (nums[mid] < target && target <= nums[r]) l = mid + 1;\n            else r = mid - 1;\n        }\n    }\n    return -1;\n};"
    }
  },
  {
    "id": 35,
    "title": "Search Insert Position",
    "titleCn": "搜索插入位置",
    "slug": "search-insert-position",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","Apple"],
    "frequency": 80,
    "tags": ["数组","二分查找"],
    "category": "二分查找",
    "simpleExplanation": "有序数组里找目标值，找到就返回下标；找不到就返回它「应该插入的位置」。直接用二分查找，找不到时，左指针停的地方就是插入位置。",
    "keyInsight": "💡 二分查找结束时，左指针 l 就是目标插入的位置",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[1,3,5,6], target=5 → 返回2；target=2 → 返回1","visual":"[1, 3, 5, 6], target=2\nl=0, r=3, mid=1(值3): 3>2, r=0\nl=0, r=0, mid=0(值1): 1<2, l=1\nl>r, 结束 → 返回 l=1 ✅"},
      {"step":2,"title":"📍 结论","desc":"循环结束时 l 就是答案","visual":"找到: nums[mid]==target → 返回mid\n未找到: l 就是第一个 ≥ target 的位置\n        也是 target 该插入的位置"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, r=n-1] --> B[mid=l+r//2]\n    B --> C{nums-mid == target?}\n    C -->|是| D[返回 mid]\n    C -->|否| E{nums-mid < target?}\n    E -->|是| F[l = mid+1]\n    E -->|否| G[r = mid-1]\n    F --> H{l<=r?}\n    G --> H\n    H -->|是| B\n    H -->|否| I[返回 l]",
    "complexity": {"time":"O(log n)","timeCn":"二分查找","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def searchInsert(self, nums: List[int], target: int) -> int:\n        l, r = 0, len(nums) - 1\n        while l <= r:\n            mid = (l + r) // 2\n            if nums[mid] == target:\n                return mid\n            elif nums[mid] < target:\n                l = mid + 1\n            else:\n                r = mid - 1\n        return l",
      "java": "class Solution {\n    public int searchInsert(int[] nums, int target) {\n        int l = 0, r = nums.length - 1;\n        while (l <= r) {\n            int mid = (l + r) / 2;\n            if (nums[mid] == target) return mid;\n            else if (nums[mid] < target) l = mid + 1;\n            else r = mid - 1;\n        }\n        return l;\n    }\n}",
      "javascript": "var searchInsert = function(nums, target) {\n    let l = 0, r = nums.length - 1;\n    while (l <= r) {\n        const mid = (l + r) >> 1;\n        if (nums[mid] === target) return mid;\n        else if (nums[mid] < target) l = mid + 1;\n        else r = mid - 1;\n    }\n    return l;\n};"
    }
  },
  {
    "id": 55,
    "title": "Jump Game",
    "titleCn": "跳跃游戏",
    "slug": "jump-game",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Google"],
    "frequency": 83,
    "tags": ["数组","贪心","动态规划"],
    "category": "贪心",
    "simpleExplanation": "地上有一排格子，每格写了从这里最多能跳多少步。问你从第一格出发，能不能跳到最后一格？\n\n贪心：用一个变量记录「目前能到达的最远位置」，遍历每格时更新它。只要最远位置能覆盖到终点就行。",
    "keyInsight": "💡 贪心：维护「最远可达位置」，若当前位置超出范围就失败",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[2,3,1,1,4] 能跳到末尾；[3,2,1,0,4] 不能","visual":"[2,3,1,1,4]\n  i=0: maxReach=max(0, 0+2)=2\n  i=1: maxReach=max(2, 1+3)=4 ← 已到达末尾!\n  → 能跳到 ✅"},
      {"step":2,"title":"❌ 失败情况","desc":"若遍历时当前位置超过最远可达位置，就卡住了","visual":"[3,2,1,0,4]\n  i=0: maxReach=3\n  i=1: maxReach=3\n  i=2: maxReach=3\n  i=3: maxReach=3\n  i=4: i>maxReach(3) → 返回 False ❌"}
    ],
    "flowchart": "flowchart TD\n    A[maxReach=0] --> B[遍历 i 从 0 到 n-1]\n    B --> C{i > maxReach?}\n    C -->|是| D[返回 False]\n    C -->|否| E[maxReach=max-maxReach, i+nums-i]\n    E --> F{maxReach >= n-1?}\n    F -->|是| G[返回 True]\n    F -->|否| B",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用一个变量"},
    "solution": {
      "python": "class Solution:\n    def canJump(self, nums: List[int]) -> bool:\n        max_reach = 0\n        for i, jump in enumerate(nums):\n            if i > max_reach:\n                return False\n            max_reach = max(max_reach, i + jump)\n        return True",
      "java": "class Solution {\n    public boolean canJump(int[] nums) {\n        int maxReach = 0;\n        for (int i = 0; i < nums.length; i++) {\n            if (i > maxReach) return false;\n            maxReach = Math.max(maxReach, i + nums[i]);\n        }\n        return true;\n    }\n}",
      "javascript": "var canJump = function(nums) {\n    let maxReach = 0;\n    for (let i = 0; i < nums.length; i++) {\n        if (i > maxReach) return false;\n        maxReach = Math.max(maxReach, i + nums[i]);\n    }\n    return true;\n};"
    }
  },
  {
    "id": 62,
    "title": "Unique Paths",
    "titleCn": "不同路径",
    "slug": "unique-paths",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","Bloomberg"],
    "frequency": 82,
    "tags": ["动态规划","数学"],
    "category": "动态规划",
    "simpleExplanation": "机器人在 m×n 的格子里，只能向右或向下走，从左上角走到右下角有多少种走法？\n\ndp[i][j] 表示走到 (i,j) 的路数 = 从上面来的 + 从左面来的。第一行和第一列都只有1种走法。",
    "keyInsight": "💡 dp[i][j] = dp[i-1][j] + dp[i][j-1]，边界全是1",
    "steps": [
      {"step":1,"title":"🎯 3×3 示例","desc":"3行3列，从(0,0)到(2,2)","visual":"1 1 1\n1 2 3\n1 3 6\n\n右下角答案=6"},
      {"step":2,"title":"📐 状态转移","desc":"每格=上方格+左方格","visual":"dp[0][...] = 1  (第一行只能一直向右)\ndp[...][0] = 1  (第一列只能一直向下)\ndp[i][j] = dp[i-1][j] + dp[i][j-1]"}
    ],
    "flowchart": "flowchart TD\n    A[初始化 dp m×n 全为1] --> B[i 从 1 到 m-1]\n    B --> C[j 从 1 到 n-1]\n    C --> D[dp-i-j = dp-i-1-j + dp-i-j-1]\n    D --> C\n    C -->|j完| B\n    B -->|i完| E[返回 dp-m-1-n-1]",
    "complexity": {"time":"O(m×n)","timeCn":"填满整张表","space":"O(n)","spaceCn":"滚动数组可优化到O(n)"},
    "solution": {
      "python": "class Solution:\n    def uniquePaths(self, m: int, n: int) -> int:\n        dp = [1] * n\n        for i in range(1, m):\n            for j in range(1, n):\n                dp[j] += dp[j - 1]\n        return dp[-1]",
      "java": "class Solution {\n    public int uniquePaths(int m, int n) {\n        int[] dp = new int[n];\n        Arrays.fill(dp, 1);\n        for (int i = 1; i < m; i++)\n            for (int j = 1; j < n; j++)\n                dp[j] += dp[j - 1];\n        return dp[n - 1];\n    }\n}",
      "javascript": "var uniquePaths = function(m, n) {\n    const dp = new Array(n).fill(1);\n    for (let i = 1; i < m; i++)\n        for (let j = 1; j < n; j++)\n            dp[j] += dp[j - 1];\n    return dp[n - 1];\n};"
    }
  },
  {
    "id": 98,
    "title": "Validate Binary Search Tree",
    "titleCn": "验证二叉搜索树",
    "slug": "validate-binary-search-tree",
    "difficulty": "Medium",
    "companies": ["Amazon","Facebook","Microsoft","Bloomberg"],
    "frequency": 84,
    "tags": ["树","深度优先搜索","二叉搜索树"],
    "category": "树",
    "simpleExplanation": "二叉搜索树（BST）的规则：每个节点的左子树所有值都比它小，右子树所有值都比它大。\n\n验证方法：用递归，给每个节点传一个「合法范围」（min, max），进入左子树时把max更新为当前值，进入右子树时把min更新为当前值。",
    "keyInsight": "💡 递归传递上下界：每个节点必须在 (min, max) 范围内",
    "steps": [
      {"step":1,"title":"🎯 BST 规则","desc":"所有左边的值 < 根 < 所有右边的值","visual":"     5\n    / \\\n   3   7   ✅ 合法\n  / \\\n 1   4\n\n     5\n    / \\\n   3   7   ❌ 非法\n  / \\\n 1   6   ← 6 > 5,不该在5的左子树里!"},
      {"step":2,"title":"🔑 传递范围","desc":"递归时传入合法范围","visual":"validate(5, -∞, +∞)  ✅\n  validate(3, -∞, 5)   ✅\n    validate(1, -∞, 3) ✅\n    validate(6, 3,  5) ❌ 6>5超出上界!"}
    ],
    "flowchart": "flowchart TD\n    A[validate-node, min, max] --> B{node 为 None?}\n    B -->|是| C[返回 True]\n    B -->|否| D{node.val在-min,max-范围内?}\n    D -->|否| E[返回 False]\n    D -->|是| F[验证左子树-min, node.val]\n    F --> G[验证右子树-node.val, max]\n    G --> H[返回 左&&右]",
    "complexity": {"time":"O(n)","timeCn":"每个节点访问一次","space":"O(h)","spaceCn":"递归栈高度h"},
    "solution": {
      "python": "class Solution:\n    def isValidBST(self, root) -> bool:\n        def validate(node, min_val, max_val):\n            if not node:\n                return True\n            if not (min_val < node.val < max_val):\n                return False\n            return (validate(node.left, min_val, node.val) and\n                    validate(node.right, node.val, max_val))\n        return validate(root, float('-inf'), float('inf'))",
      "java": "class Solution {\n    public boolean isValidBST(TreeNode root) {\n        return validate(root, Long.MIN_VALUE, Long.MAX_VALUE);\n    }\n    boolean validate(TreeNode node, long min, long max) {\n        if (node == null) return true;\n        if (node.val <= min || node.val >= max) return false;\n        return validate(node.left, min, node.val) && validate(node.right, node.val, max);\n    }\n}",
      "javascript": "var isValidBST = function(root) {\n    function validate(node, min, max) {\n        if (!node) return true;\n        if (node.val <= min || node.val >= max) return false;\n        return validate(node.left, min, node.val) && validate(node.right, node.val, max);\n    }\n    return validate(root, -Infinity, Infinity);\n};"
    }
  },
  {
    "id": 102,
    "title": "Binary Tree Level Order Traversal",
    "titleCn": "二叉树的层序遍历",
    "slug": "binary-tree-level-order-traversal",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Facebook","Google"],
    "frequency": 87,
    "tags": ["树","广度优先搜索","队列"],
    "category": "树",
    "simpleExplanation": "层序遍历就像按楼层点名：先说第1层的，再说第2层的，再说第3层….用队列（先进先出）来实现：把根节点放进队列，每次把当前这一层的所有节点取出来，把它们的子节点加入队列，如此反复。",
    "keyInsight": "💡 BFS + 队列：每次循环处理完一整层（记录当前队列大小）",
    "steps": [
      {"step":1,"title":"🎯 示例树","desc":"层序遍历结果 [[3],[9,20],[15,7]]","visual":"    3\n   / \\\n  9  20\n    /  \\\n   15   7"},
      {"step":2,"title":"🔄 BFS 过程","desc":"每次循环处理一整层","visual":"初始队列: [3]\n第1层: 取出3, 结果[[3]], 加入9,20\n第2层: 取出9和20, 结果[[3],[9,20]], 加入15,7\n第3层: 取出15和7, 结果[[3],[9,20],[15,7]]"}
    ],
    "flowchart": "flowchart TD\n    A[queue = deque-root] --> B{queue非空?}\n    B -->|是| C[level_size = len-queue]\n    C --> D[循环 level_size 次]\n    D --> E[node=queue.popleft]\n    E --> F[收集 node.val]\n    F --> G[左子加队列]\n    G --> H[右子加队列]\n    H --> D\n    D -->|完成一层| I[把这层结果加入答案]\n    I --> B\n    B -->|否| J[返回结果]",
    "complexity": {"time":"O(n)","timeCn":"每个节点进出队列一次","space":"O(n)","spaceCn":"队列最多存一层节点"},
    "solution": {
      "python": "from collections import deque\nclass Solution:\n    def levelOrder(self, root) -> List[List[int]]:\n        if not root:\n            return []\n        result, queue = [], deque([root])\n        while queue:\n            level = []\n            for _ in range(len(queue)):\n                node = queue.popleft()\n                level.append(node.val)\n                if node.left: queue.append(node.left)\n                if node.right: queue.append(node.right)\n            result.append(level)\n        return result",
      "java": "class Solution {\n    public List<List<Integer>> levelOrder(TreeNode root) {\n        List<List<Integer>> res = new ArrayList<>();\n        if (root == null) return res;\n        Queue<TreeNode> q = new LinkedList<>();\n        q.offer(root);\n        while (!q.isEmpty()) {\n            List<Integer> level = new ArrayList<>();\n            int size = q.size();\n            for (int i = 0; i < size; i++) {\n                TreeNode node = q.poll();\n                level.add(node.val);\n                if (node.left != null) q.offer(node.left);\n                if (node.right != null) q.offer(node.right);\n            }\n            res.add(level);\n        }\n        return res;\n    }\n}",
      "javascript": "var levelOrder = function(root) {\n    if (!root) return [];\n    const result = [], queue = [root];\n    while (queue.length) {\n        const level = [], size = queue.length;\n        for (let i = 0; i < size; i++) {\n            const node = queue.shift();\n            level.push(node.val);\n            if (node.left) queue.push(node.left);\n            if (node.right) queue.push(node.right);\n        }\n        result.push(level);\n    }\n    return result;\n};"
    }
  },
  {
    "id": 112,
    "title": "Path Sum",
    "titleCn": "路径总和",
    "slug": "path-sum",
    "difficulty": "Easy",
    "companies": ["Amazon","Microsoft","Google"],
    "frequency": 79,
    "tags": ["树","深度优先搜索","递归"],
    "category": "树",
    "simpleExplanation": "二叉树里有没有一条从根到叶的路径，路上所有数字加起来等于目标值？用递归：每到一个节点，把 target 减去当前值，到叶节点时看剩余值是否为0。",
    "keyInsight": "💡 DFS递归：每步减去当前节点值，到叶子时检查是否恰好减到0",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"target=22，树中路径 5→4→11→2 = 22","visual":"    5\n   / \\\n  4   8\n /   / \\\n11  13   4\n/\\        \\\n7  2       1\n\n路径5→4→11→2=22 ✅"},
      {"step":2,"title":"🔑 递归思路","desc":"每次把 target 减去当前节点值传下去","visual":"hasPath(5, 22) → hasPath(4,17) or hasPath(8,17)\nhasPath(4,17) → hasPath(11,13)\nhasPath(11,13) → hasPath(7,2) or hasPath(2,2)\nhasPath(2,2): 叶节点且2-2=0 → True ✅"}
    ],
    "flowchart": "flowchart TD\n    A[hasPath-node, target] --> B{node 为 None?}\n    B -->|是| C[返回 False]\n    B -->|否| D[target -= node.val]\n    D --> E{是叶节点且target==0?}\n    E -->|是| F[返回 True]\n    E -->|否| G[返回 hasPath-左||hasPath-右]",
    "complexity": {"time":"O(n)","timeCn":"最坏每个节点都访问","space":"O(h)","spaceCn":"递归栈深度"},
    "solution": {
      "python": "class Solution:\n    def hasPathSum(self, root, targetSum: int) -> bool:\n        if not root:\n            return False\n        targetSum -= root.val\n        if not root.left and not root.right:\n            return targetSum == 0\n        return self.hasPathSum(root.left, targetSum) or self.hasPathSum(root.right, targetSum)",
      "java": "class Solution {\n    public boolean hasPathSum(TreeNode root, int targetSum) {\n        if (root == null) return false;\n        targetSum -= root.val;\n        if (root.left == null && root.right == null) return targetSum == 0;\n        return hasPathSum(root.left, targetSum) || hasPathSum(root.right, targetSum);\n    }\n}",
      "javascript": "var hasPathSum = function(root, targetSum) {\n    if (!root) return false;\n    targetSum -= root.val;\n    if (!root.left && !root.right) return targetSum === 0;\n    return hasPathSum(root.left, targetSum) || hasPathSum(root.right, targetSum);\n};"
    }
  },
  {
    "id": 125,
    "title": "Valid Palindrome",
    "titleCn": "验证回文串",
    "slug": "valid-palindrome",
    "difficulty": "Easy",
    "companies": ["Facebook","Amazon","Microsoft","Apple"],
    "frequency": 86,
    "tags": ["字符串","双指针"],
    "category": "字符串",
    "simpleExplanation": "回文串就是正读反读都一样，比如「level」「上海自来水来自海上」。只考虑字母和数字（忽略空格、标点），大小写不区分。\n\n用双指针，左右各一个，跳过非字母数字，对比两端字符，如果有不一样就不是回文。",
    "keyInsight": "💡 双指针：跳过非字母数字，左右比较，不相等就返回False",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"A man, a plan, a canal: Panama\" → true","visual":"清理后: \"amanaplanacanalpanama\"\n左指针→ a m a n a ...\n         ← a m a n a\n完全对称 ✅"},
      {"step":2,"title":"🔄 双指针流程","desc":"跳过特殊字符，比较两端","visual":"\"A man...\" → l=0(A), r=29(a)\n跳过非字母数字...\n比较时统一转小写\n如果 s[l].lower() != s[r].lower() → False"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, r=len-s-1] --> B{l < r?}\n    B -->|否| C[返回 True]\n    B -->|是| D{s-l 是字母或数字?}\n    D -->|否| E[l++]\n    E --> B\n    D -->|是| F{s-r 是字母或数字?}\n    F -->|否| G[r--]\n    G --> B\n    F -->|是| H{s-l.lower==s-r.lower?}\n    H -->|否| I[返回 False]\n    H -->|是| J[l++, r--]\n    J --> B",
    "complexity": {"time":"O(n)","timeCn":"双指针各走一遍","space":"O(1)","spaceCn":"只用两个指针"},
    "solution": {
      "python": "class Solution:\n    def isPalindrome(self, s: str) -> bool:\n        l, r = 0, len(s) - 1\n        while l < r:\n            while l < r and not s[l].isalnum():\n                l += 1\n            while l < r and not s[r].isalnum():\n                r -= 1\n            if s[l].lower() != s[r].lower():\n                return False\n            l += 1\n            r -= 1\n        return True",
      "java": "class Solution {\n    public boolean isPalindrome(String s) {\n        int l = 0, r = s.length() - 1;\n        while (l < r) {\n            while (l < r && !Character.isLetterOrDigit(s.charAt(l))) l++;\n            while (l < r && !Character.isLetterOrDigit(s.charAt(r))) r--;\n            if (Character.toLowerCase(s.charAt(l)) != Character.toLowerCase(s.charAt(r))) return false;\n            l++; r--;\n        }\n        return true;\n    }\n}",
      "javascript": "var isPalindrome = function(s) {\n    let l = 0, r = s.length - 1;\n    while (l < r) {\n        while (l < r && !/[a-zA-Z0-9]/.test(s[l])) l++;\n        while (l < r && !/[a-zA-Z0-9]/.test(s[r])) r--;\n        if (s[l].toLowerCase() !== s[r].toLowerCase()) return false;\n        l++; r--;\n    }\n    return true;\n};"
    }
  },
  {
    "id": 155,
    "title": "Min Stack",
    "titleCn": "最小栈",
    "slug": "min-stack",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Bloomberg","Microsoft"],
    "frequency": 85,
    "tags": ["栈","设计"],
    "category": "栈",
    "simpleExplanation": "设计一个栈，在正常压栈出栈的同时，还能在 O(1) 时间内查到「当前栈里最小值是多少」。\n\n秘诀：用两个栈，一个正常存数据，另一个「辅助栈」只存每个时刻的最小值。入栈时，辅助栈压入当前最小值；出栈时两个栈同步弹出。",
    "keyInsight": "💡 两个栈同步：辅助栈的栈顶始终是「当前栈的最小值」",
    "steps": [
      {"step":1,"title":"🎯 操作示例","desc":"依次压入 5,3,7,2，查最小值","visual":"push(5): 栈=[5], 辅助=[5]\npush(3): 栈=[5,3], 辅助=[5,3]\npush(7): 栈=[5,3,7], 辅助=[5,3,3]\npush(2): 栈=[5,3,7,2], 辅助=[5,3,3,2]\ngetMin()=2 ✅\npop(): 栈=[5,3,7], 辅助=[5,3,3]\ngetMin()=3 ✅"},
      {"step":2,"title":"🔑 辅助栈规则","desc":"辅助栈记录每个时刻的全局最小","visual":"push(x): min_stack.push(min(x, min_stack.top()))\npop(): 两个栈同时 pop\ngetMin(): 返回 min_stack.top()"}
    ],
    "flowchart": "flowchart TD\n    A[push-x] --> B[stack.push-x]\n    B --> C{min_stack 为空?}\n    C -->|是| D[min_stack.push-x]\n    C -->|否| E[min_stack.push-min-x,min_stack.top]\n    F[pop] --> G[stack.pop]\n    G --> H[min_stack.pop]\n    I[getMin] --> J[返回 min_stack.top]",
    "complexity": {"time":"O(1)","timeCn":"所有操作均为O(1)","space":"O(n)","spaceCn":"辅助栈最多存n个元素"},
    "solution": {
      "python": "class MinStack:\n    def __init__(self):\n        self.stack = []\n        self.min_stack = []\n\n    def push(self, val: int) -> None:\n        self.stack.append(val)\n        min_val = val if not self.min_stack else min(val, self.min_stack[-1])\n        self.min_stack.append(min_val)\n\n    def pop(self) -> None:\n        self.stack.pop()\n        self.min_stack.pop()\n\n    def top(self) -> int:\n        return self.stack[-1]\n\n    def getMin(self) -> int:\n        return self.min_stack[-1]",
      "java": "class MinStack {\n    Deque<Integer> stack = new ArrayDeque<>();\n    Deque<Integer> minStack = new ArrayDeque<>();\n    public void push(int val) {\n        stack.push(val);\n        minStack.push(minStack.isEmpty() ? val : Math.min(val, minStack.peek()));\n    }\n    public void pop() { stack.pop(); minStack.pop(); }\n    public int top() { return stack.peek(); }\n    public int getMin() { return minStack.peek(); }\n}",
      "javascript": "class MinStack {\n    constructor() { this.stack = []; this.minStack = []; }\n    push(val) {\n        this.stack.push(val);\n        const min = this.minStack.length === 0 ? val : Math.min(val, this.minStack[this.minStack.length-1]);\n        this.minStack.push(min);\n    }\n    pop() { this.stack.pop(); this.minStack.pop(); }\n    top() { return this.stack[this.stack.length-1]; }\n    getMin() { return this.minStack[this.minStack.length-1]; }\n}"
    }
  },
  {
    "id": 160,
    "title": "Intersection of Two Linked Lists",
    "titleCn": "相交链表",
    "slug": "intersection-of-two-linked-lists",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","Microsoft"],
    "frequency": 81,
    "tags": ["链表","双指针","哈希表"],
    "category": "链表",
    "simpleExplanation": "两条链表从某个节点开始合并成一条，找到这个合并点。妙招：两个指针各从一个链表头出发，走完本链表就从对方链表头继续走——这样两人走的总路程相同，会在交点相遇！",
    "keyInsight": "💡 双指针：走完自己的就换走对方的，总路程相同必然在交点相遇",
    "steps": [
      {"step":1,"title":"🎯 为什么会相遇","desc":"A走完去B，B走完去A，总路程都是len(A)+len(B)","visual":"A:  a1→a2→c1→c2→c3\nB:  b1→b2→b3→c1→c2→c3\n\n指针A走: a1 a2 c1 c2 c3 b1 b2 b3 [c1] ←\n指针B走: b1 b2 b3 c1 c2 c3 a1 a2 [c1] ←\n两者同时到达 c1 ✅"},
      {"step":2,"title":"📍 代码逻辑","desc":"若无交点最终两指针都是None，循环结束","visual":"pA = headA, pB = headB\nwhile pA != pB:\n    pA = pA.next if pA else headB\n    pB = pB.next if pB else headA\nreturn pA  # 交点或None"}
    ],
    "flowchart": "flowchart TD\n    A[pA=headA, pB=headB] --> B{pA != pB?}\n    B -->|否| C[返回 pA 即交点或None]\n    B -->|是| D[pA = pA?pA.next:headB]\n    D --> E[pB = pB?pB.next:headA]\n    E --> B",
    "complexity": {"time":"O(m+n)","timeCn":"两指针各走m+n步","space":"O(1)","spaceCn":"只用两个指针"},
    "solution": {
      "python": "class Solution:\n    def getIntersectionNode(self, headA, headB):\n        pA, pB = headA, headB\n        while pA != pB:\n            pA = pA.next if pA else headB\n            pB = pB.next if pB else headA\n        return pA",
      "java": "public class Solution {\n    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {\n        ListNode pA = headA, pB = headB;\n        while (pA != pB) {\n            pA = pA != null ? pA.next : headB;\n            pB = pB != null ? pB.next : headA;\n        }\n        return pA;\n    }\n}",
      "javascript": "var getIntersectionNode = function(headA, headB) {\n    let pA = headA, pB = headB;\n    while (pA !== pB) {\n        pA = pA ? pA.next : headB;\n        pB = pB ? pB.next : headA;\n    }\n    return pA;\n};"
    }
  },
  {
    "id": 198,
    "title": "House Robber",
    "titleCn": "打家劫舍",
    "slug": "house-robber",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Airbnb","Microsoft"],
    "frequency": 88,
    "tags": ["数组","动态规划"],
    "category": "动态规划",
    "simpleExplanation": "一排房子，相邻两间不能同时抢，怎么抢到最多钱？\n\ndp[i] 表示偷到第 i 家时能获得的最多钱。每家要么偷（拿dp[i-2]+当前），要么不偷（拿dp[i-1]），取最大值。",
    "keyInsight": "💡 dp[i] = max(dp[i-1], dp[i-2] + nums[i])，不偷 vs 偷当前",
    "steps": [
      {"step":1,"title":"🎯 示例 [2,7,9,3,1]","desc":"最优方案：偷2+9+1=12","visual":"nums: [2,  7,  9,  3,  1]\ndp:   [2,  7, 11, 11, 12]\n         ↑\n     max(7, 2+9=11)=11\n                  ↑\n              max(11,7+3=10)=11"},
      {"step":2,"title":"🔑 状态转移","desc":"只需记住前两个值，空间可以优化","visual":"prev2=0, prev1=0\n遍历每个数 n:\n    curr = max(prev1, prev2 + n)\n    prev2 = prev1\n    prev1 = curr\n返回 prev1"}
    ],
    "flowchart": "flowchart TD\n    A[prev2=0, prev1=0] --> B[遍历 nums 中每个 n]\n    B --> C[curr = max-prev1, prev2+n]\n    C --> D[prev2=prev1, prev1=curr]\n    D --> B\n    B -->|遍历完| E[返回 prev1]",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用两个变量"},
    "solution": {
      "python": "class Solution:\n    def rob(self, nums: List[int]) -> int:\n        prev2 = prev1 = 0\n        for n in nums:\n            curr = max(prev1, prev2 + n)\n            prev2, prev1 = prev1, curr\n        return prev1",
      "java": "class Solution {\n    public int rob(int[] nums) {\n        int prev2 = 0, prev1 = 0;\n        for (int n : nums) {\n            int curr = Math.max(prev1, prev2 + n);\n            prev2 = prev1;\n            prev1 = curr;\n        }\n        return prev1;\n    }\n}",
      "javascript": "var rob = function(nums) {\n    let prev2 = 0, prev1 = 0;\n    for (const n of nums) {\n        const curr = Math.max(prev1, prev2 + n);\n        prev2 = prev1;\n        prev1 = curr;\n    }\n    return prev1;\n};"
    }
  },
  {
    "id": 226,
    "title": "Invert Binary Tree",
    "titleCn": "翻转二叉树（已存在，跳过）",
    "slug": "invert-binary-tree",
    "difficulty": "Easy",
    "companies": [],
    "frequency": 0,
    "tags": [],
    "category": "树",
    "simpleExplanation": "SKIP",
    "keyInsight": "SKIP",
    "steps": [],
    "flowchart": "",
    "complexity": {"time":"O(n)","timeCn":"","space":"O(h)","spaceCn":""},
    "solution": {"python": "", "java": "", "javascript": ""}
  },
  {
    "id": 234,
    "title": "Palindrome Linked List",
    "titleCn": "回文链表",
    "slug": "palindrome-linked-list",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","Microsoft","Apple"],
    "frequency": 84,
    "tags": ["链表","双指针","递归"],
    "category": "链表",
    "simpleExplanation": "判断链表是否是回文的（比如 1→2→2→1）。策略：用快慢指针找到链表中间，把后半段反转，然后从头和后半段同时对比。",
    "keyInsight": "💡 快慢指针找中点 + 反转后半段 + 对比两半",
    "steps": [
      {"step":1,"title":"🎯 1→2→2→1 的处理","desc":"找中点→反转后半→比较","visual":"1→2→2→1\n快慢指针: 慢=2(中), 快=1(末)\n反转后半: 1→2\n比较: 1==1 ✅, 2==2 ✅"},
      {"step":2,"title":"🔄 三步走","desc":"1.找中点 2.反转后半 3.逐个比较","visual":"慢指针走1步,快指针走2步,快到末尾时慢在中间\n反转: head=slow.next\n比较左半(从原head)和右半(从反转后head)"}
    ],
    "flowchart": "flowchart TD\n    A[快慢指针找中点] --> B[反转后半链表]\n    B --> C[p1=head, p2=后半头]\n    C --> D{p2 != None?}\n    D -->|是| E{p1.val==p2.val?}\n    E -->|否| F[返回 False]\n    E -->|是| G[p1=p1.next, p2=p2.next]\n    G --> D\n    D -->|否| H[返回 True]",
    "complexity": {"time":"O(n)","timeCn":"各步骤均O(n)","space":"O(1)","spaceCn":"只用几个指针"},
    "solution": {
      "python": "class Solution:\n    def isPalindrome(self, head) -> bool:\n        # 快慢指针找中点\n        slow = fast = head\n        while fast and fast.next:\n            slow = slow.next\n            fast = fast.next.next\n        # 反转后半\n        prev = None\n        while slow:\n            nxt = slow.next\n            slow.next = prev\n            prev = slow\n            slow = nxt\n        # 对比\n        left, right = head, prev\n        while right:\n            if left.val != right.val:\n                return False\n            left = left.next\n            right = right.next\n        return True",
      "java": "class Solution {\n    public boolean isPalindrome(ListNode head) {\n        ListNode slow = head, fast = head;\n        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }\n        ListNode prev = null;\n        while (slow != null) { ListNode nxt = slow.next; slow.next = prev; prev = slow; slow = nxt; }\n        ListNode left = head, right = prev;\n        while (right != null) {\n            if (left.val != right.val) return false;\n            left = left.next; right = right.next;\n        }\n        return true;\n    }\n}",
      "javascript": "var isPalindrome = function(head) {\n    let slow = head, fast = head;\n    while (fast && fast.next) { slow = slow.next; fast = fast.next.next; }\n    let prev = null;\n    while (slow) { const nxt = slow.next; slow.next = prev; prev = slow; slow = nxt; }\n    let left = head, right = prev;\n    while (right) {\n        if (left.val !== right.val) return false;\n        left = left.next; right = right.next;\n    }\n    return true;\n};"
    }
  },
  {
    "id": 235,
    "title": "Lowest Common Ancestor of a BST",
    "titleCn": "二叉搜索树的最近公共祖先",
    "slug": "lowest-common-ancestor-of-a-binary-search-tree",
    "difficulty": "Medium",
    "companies": ["Amazon","Facebook","Microsoft","Google"],
    "frequency": 83,
    "tags": ["树","深度优先搜索","二叉搜索树"],
    "category": "树",
    "simpleExplanation": "BST 中，找两个节点 p 和 q 的最近公共祖先（LCA）。利用 BST 性质：如果当前节点值在 p 和 q 之间，它就是 LCA；如果都比当前节点小，去左子树找；如果都比当前节点大，去右子树找。",
    "keyInsight": "💡 BST性质：p和q值夹住当前节点，当前节点就是LCA",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"BST中找6和2的LCA","visual":"      6\n     / \\\n    2   8\n   / \\ / \\\n  0  4 7  9\n    / \\\n   3   5\n\n找p=2,q=8: root=6在[2,8]之间 → LCA=6 ✅\n找p=2,q=4: root=6>两者 → 去左; root=2==p → LCA=2 ✅"},
      {"step":2,"title":"✈️ 迭代实现","desc":"不断根据BST性质向下走","visual":"while node:\n  if p,q 都 < node.val → node=node.left\n  elif p,q 都 > node.val → node=node.right\n  else → return node  ← LCA!"}
    ],
    "flowchart": "flowchart TD\n    A[node = root] --> B{p,q都 < node.val?}\n    B -->|是| C[node = node.left]\n    B -->|否| D{p,q都 > node.val?}\n    D -->|是| E[node = node.right]\n    D -->|否| F[返回 node 即LCA]\n    C --> A\n    E --> A",
    "complexity": {"time":"O(h)","timeCn":"h为树高，最坏O(n)","space":"O(1)","spaceCn":"迭代不用栈"},
    "solution": {
      "python": "class Solution:\n    def lowestCommonAncestor(self, root, p, q):\n        node = root\n        while node:\n            if p.val < node.val and q.val < node.val:\n                node = node.left\n            elif p.val > node.val and q.val > node.val:\n                node = node.right\n            else:\n                return node",
      "java": "class Solution {\n    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {\n        TreeNode node = root;\n        while (node != null) {\n            if (p.val < node.val && q.val < node.val) node = node.left;\n            else if (p.val > node.val && q.val > node.val) node = node.right;\n            else return node;\n        }\n        return null;\n    }\n}",
      "javascript": "var lowestCommonAncestor = function(root, p, q) {\n    let node = root;\n    while (node) {\n        if (p.val < node.val && q.val < node.val) node = node.left;\n        else if (p.val > node.val && q.val > node.val) node = node.right;\n        else return node;\n    }\n};"
    }
  },
  {
    "id": 300,
    "title": "Longest Increasing Subsequence",
    "titleCn": "最长递增子序列",
    "slug": "longest-increasing-subsequence",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft","Facebook"],
    "frequency": 86,
    "tags": ["数组","动态规划","二分查找"],
    "category": "动态规划",
    "simpleExplanation": "给一串数字，找出最长的「严格递增」子序列（不需要连续）。比如 [10,9,2,5,3,7,101,18] 里，[2,3,7,101] 长度4是最长的。\n\ndp[i] 表示以第 i 个数结尾的最长递增子序列长度。",
    "keyInsight": "💡 dp[i] = max(dp[j]+1) 对所有 j<i 且 nums[j]<nums[i]",
    "steps": [
      {"step":1,"title":"🎯 示例 [10,9,2,5,3,7,101,18]","desc":"答案4 → [2,3,7,101]","visual":"i=0(10): dp=[1]\ni=1(9):  dp=[1,1]\ni=2(2):  dp=[1,1,1]\ni=3(5):  5>2,dp[3]=dp[2]+1=2\ni=4(3):  3>2,dp[4]=dp[2]+1=2\ni=5(7):  7>5,7>3,dp[5]=max+1=3\ni=6(101):>所有,dp[6]=4 ← 最大"},
      {"step":2,"title":"🔑 状态转移","desc":"对每个i，找所有j<i且nums[j]<nums[i]","visual":"for i in range(n):\n  dp[i] = 1\n  for j in range(i):\n    if nums[j] < nums[i]:\n      dp[i] = max(dp[i], dp[j]+1)"}
    ],
    "flowchart": "flowchart TD\n    A[dp = 全1数组] --> B[i 从 0 到 n-1]\n    B --> C[j 从 0 到 i-1]\n    C --> D{nums-j < nums-i?}\n    D -->|是| E[dp-i = max-dp-i, dp-j+1]\n    D -->|否| C\n    E --> C\n    C -->|j完| B\n    B -->|i完| F[返回 max-dp]",
    "complexity": {"time":"O(n²)","timeCn":"两层循环","space":"O(n)","spaceCn":"dp数组"},
    "solution": {
      "python": "class Solution:\n    def lengthOfLIS(self, nums: List[int]) -> int:\n        dp = [1] * len(nums)\n        for i in range(len(nums)):\n            for j in range(i):\n                if nums[j] < nums[i]:\n                    dp[i] = max(dp[i], dp[j] + 1)\n        return max(dp)",
      "java": "class Solution {\n    public int lengthOfLIS(int[] nums) {\n        int[] dp = new int[nums.length];\n        Arrays.fill(dp, 1);\n        int ans = 1;\n        for (int i = 0; i < nums.length; i++)\n            for (int j = 0; j < i; j++)\n                if (nums[j] < nums[i]) {\n                    dp[i] = Math.max(dp[i], dp[j] + 1);\n                    ans = Math.max(ans, dp[i]);\n                }\n        return ans;\n    }\n}",
      "javascript": "var lengthOfLIS = function(nums) {\n    const dp = new Array(nums.length).fill(1);\n    for (let i = 0; i < nums.length; i++)\n        for (let j = 0; j < i; j++)\n            if (nums[j] < nums[i])\n                dp[i] = Math.max(dp[i], dp[j] + 1);\n    return Math.max(...dp);\n};"
    }
  },
  {
    "id": 344,
    "title": "Reverse String",
    "titleCn": "反转字符串",
    "slug": "reverse-string",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","Facebook"],
    "frequency": 78,
    "tags": ["字符串","双指针"],
    "category": "字符串",
    "simpleExplanation": "把字符数组原地反转，不能用额外空间。双指针：左指针从头，右指针从尾，两两交换，向中间靠拢，直到相遇。",
    "keyInsight": "💡 双指针原地交换：swap(s[l], s[r])，l++, r--",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"['h','e','l','l','o'] → ['o','l','l','e','h']","visual":"h e l l o\n↑       ↑ → swap → o e l l h\n  ↑   ↑   → swap → o l l e h\n    ↑     → 中间单个不动\n结果: o l l e h ✅"},
      {"step":2,"title":"🔄 循环","desc":"l<r 时持续交换","visual":"l=0, r=4\nswap(s[0],s[4]), l=1,r=3\nswap(s[1],s[3]), l=2,r=2\nl==r, 停止"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, r=n-1] --> B{l < r?}\n    B -->|否| C[结束]\n    B -->|是| D[swap-s-l, s-r]\n    D --> E[l++, r--]\n    E --> B",
    "complexity": {"time":"O(n)","timeCn":"各走一半","space":"O(1)","spaceCn":"原地操作"},
    "solution": {
      "python": "class Solution:\n    def reverseString(self, s: List[str]) -> None:\n        l, r = 0, len(s) - 1\n        while l < r:\n            s[l], s[r] = s[r], s[l]\n            l += 1\n            r -= 1",
      "java": "class Solution {\n    public void reverseString(char[] s) {\n        int l = 0, r = s.length - 1;\n        while (l < r) {\n            char tmp = s[l]; s[l] = s[r]; s[r] = tmp;\n            l++; r--;\n        }\n    }\n}",
      "javascript": "var reverseString = function(s) {\n    let l = 0, r = s.length - 1;\n    while (l < r) {\n        [s[l], s[r]] = [s[r], s[l]];\n        l++; r--;\n    }\n};"
    }
  },
  {
    "id": 416,
    "title": "Partition Equal Subset Sum",
    "titleCn": "分割等和子集",
    "slug": "partition-equal-subset-sum",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Microsoft"],
    "frequency": 82,
    "tags": ["数组","动态规划","背包问题"],
    "category": "动态规划",
    "simpleExplanation": "把数组分成两份，使两份的和相等。等价于：能不能从数组里挑几个数，加起来正好等于总和的一半？这是经典的「0/1背包」问题。",
    "keyInsight": "💡 0/1背包：dp[j] 表示能否凑出和 j，从后往前更新避免重复使用",
    "steps": [
      {"step":1,"title":"🎯 示例 [1,5,11,5]","desc":"总和22，目标11，能凑出[1,5,5]=11 ✅","visual":"target = 22//2 = 11\ndp = [T,F,F,...,F]  (长度12)\n\n处理1: dp[1]=True\n处理5: dp[6]=True, dp[5]=True  (1+5,5)\n处理11: dp[11]=True ← 找到了!"},
      {"step":2,"title":"🔑 从后往前更新","desc":"防止一个数被用多次","visual":"for num in nums:\n  for j in range(target, num-1, -1):\n    dp[j] = dp[j] or dp[j - num]"}
    ],
    "flowchart": "flowchart TD\n    A{总和是奇数?} -->|是| B[返回 False]\n    A -->|否| C[target = sum//2]\n    C --> D[dp = bool数组,dp-0=True]\n    D --> E[遍历每个 num]\n    E --> F[j 从 target 到 num 逆序]\n    F --> G[dp-j = dp-j or dp-j-num]\n    G --> F\n    F -->|完| E\n    E -->|完| H[返回 dp-target]",
    "complexity": {"time":"O(n×target)","timeCn":"n个数，每个更新target次","space":"O(target)","spaceCn":"dp数组"},
    "solution": {
      "python": "class Solution:\n    def canPartition(self, nums: List[int]) -> bool:\n        total = sum(nums)\n        if total % 2 != 0:\n            return False\n        target = total // 2\n        dp = [False] * (target + 1)\n        dp[0] = True\n        for num in nums:\n            for j in range(target, num - 1, -1):\n                dp[j] = dp[j] or dp[j - num]\n        return dp[target]",
      "java": "class Solution {\n    public boolean canPartition(int[] nums) {\n        int total = 0;\n        for (int n : nums) total += n;\n        if (total % 2 != 0) return false;\n        int target = total / 2;\n        boolean[] dp = new boolean[target + 1];\n        dp[0] = true;\n        for (int num : nums)\n            for (int j = target; j >= num; j--)\n                dp[j] = dp[j] || dp[j - num];\n        return dp[target];\n    }\n}",
      "javascript": "var canPartition = function(nums) {\n    const total = nums.reduce((a, b) => a + b, 0);\n    if (total % 2 !== 0) return false;\n    const target = total / 2;\n    const dp = new Array(target + 1).fill(false);\n    dp[0] = true;\n    for (const num of nums)\n        for (let j = target; j >= num; j--)\n            dp[j] = dp[j] || dp[j - num];\n    return dp[target];\n};"
    }
  },
  {
    "id": 572,
    "title": "Subtree of Another Tree",
    "titleCn": "另一棵树的子树",
    "slug": "subtree-of-another-tree",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","LinkedIn"],
    "frequency": 79,
    "tags": ["树","深度优先搜索","递归"],
    "category": "树",
    "simpleExplanation": "判断树 subRoot 是不是树 root 的子树（完全相同的子结构）。方法：对 root 的每一个节点，检查以它为根的子树是否和 subRoot 完全相同。",
    "keyInsight": "💡 双重DFS：外层遍历每个节点，内层判断两树是否相同",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"root大树中有和subRoot完全一样的子树","visual":"root:       3          subRoot: 4\n           / \\                  / \\\n          4   5                1   2\n         / \\\n        1   2\n\n4节点子树 = subRoot ✅"},
      {"step":2,"title":"🔑 isSameTree 辅助函数","desc":"递归判断两棵树是否完全相同","visual":"isSame(p,q):\n  if p==q==None → True\n  if p or q is None → False\n  return p.val==q.val and isSame(p.left,q.left) and isSame(p.right,q.right)"}
    ],
    "flowchart": "flowchart TD\n    A[isSubtree-root,sub] --> B{root is None?}\n    B -->|是| C[返回 False]\n    B -->|否| D{isSameTree-root,sub?}\n    D -->|是| E[返回 True]\n    D -->|否| F[isSubtree-root.left,sub or isSubtree-root.right,sub]",
    "complexity": {"time":"O(m×n)","timeCn":"m,n为两树节点数","space":"O(max(m,n))","spaceCn":"递归栈"},
    "solution": {
      "python": "class Solution:\n    def isSubtree(self, root, subRoot) -> bool:\n        if not root:\n            return False\n        if self.isSameTree(root, subRoot):\n            return True\n        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)\n\n    def isSameTree(self, p, q) -> bool:\n        if not p and not q:\n            return True\n        if not p or not q:\n            return False\n        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)",
      "java": "class Solution {\n    public boolean isSubtree(TreeNode root, TreeNode subRoot) {\n        if (root == null) return false;\n        if (isSameTree(root, subRoot)) return true;\n        return isSubtree(root.left, subRoot) || isSubtree(root.right, subRoot);\n    }\n    boolean isSameTree(TreeNode p, TreeNode q) {\n        if (p == null && q == null) return true;\n        if (p == null || q == null) return false;\n        return p.val == q.val && isSameTree(p.left, q.left) && isSameTree(p.right, q.right);\n    }\n}",
      "javascript": "var isSubtree = function(root, subRoot) {\n    if (!root) return false;\n    if (isSameTree(root, subRoot)) return true;\n    return isSubtree(root.left, subRoot) || isSubtree(root.right, subRoot);\n};\nfunction isSameTree(p, q) {\n    if (!p && !q) return true;\n    if (!p || !q) return false;\n    return p.val === q.val && isSameTree(p.left, q.left) && isSameTree(p.right, q.right);\n}"
    }
  }
]

def main():
    data_path = os.path.join(os.path.dirname(__file__), "problems.json")
    with open(data_path, "r", encoding="utf-8") as f:
        problems = json.load(f)

    existing_ids = {p["id"] for p in problems}
    added = 0
    skipped = 0

    for p in NEW_PROBLEMS:
        if p["id"] in existing_ids:
            print(f"  跳过 (已存在): #{p['id']} {p.get('titleCn','')}")
            skipped += 1
        else:
            problems.append(p)
            existing_ids.add(p["id"])
            print(f"  ✅ 新增: #{p['id']} {p['titleCn']}")
            added += 1

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(problems, f, ensure_ascii=False, indent=2)

    print(f"\n完成！新增 {added} 道，跳过 {skipped} 道（已存在），总计 {len(problems)} 道题目")

if __name__ == "__main__":
    main()
