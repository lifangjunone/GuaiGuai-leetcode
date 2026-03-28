#!/usr/bin/env python3
"""批次3：字符串 + 链表 + 动态规划经典题（10道）"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 28,
    "title": "Find the Index of the First Occurrence in a String",
    "titleCn": "找出字符串中第一个匹配项的下标",
    "slug": "find-the-index-of-the-first-occurrence-in-a-string",
    "difficulty": "Easy",
    "companies": ["Amazon","Microsoft","Facebook"],
    "frequency": 81,
    "tags": ["字符串","双指针","字符串匹配"],
    "category": "字符串",
    "simpleExplanation": "在字符串 haystack 中找 needle 第一次出现的位置。最简单：逐位滑动，每次检查 haystack[i:i+len(needle)] 是否等于 needle。",
    "keyInsight": "💡 滑动窗口：逐位检查，找到则返回起始下标",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"haystack=\"hello\" needle=\"ll\" → 返回2","visual":"h e l l o\n↑↑ ≠ ll\n  ↑↑ = ll → 返回 2 ✅"},
      {"step":2,"title":"🔑 边界","desc":"若 needle 比 haystack 长，直接返回-1","visual":"for i in range(len(haystack)-len(needle)+1):\n  if haystack[i:i+m] == needle:\n    return i\nreturn -1"}
    ],
    "flowchart": "flowchart TD\n    A[m=len-needle] --> B[i 从 0 到 n-m]\n    B --> C{haystack-i:i+m == needle?}\n    C -->|是| D[返回 i]\n    C -->|否| B\n    B -->|完| E[返回 -1]",
    "complexity": {"time":"O((n-m)×m)","timeCn":"n为haystack长，m为needle长","space":"O(1)","spaceCn":"只用索引"},
    "solution": {
      "python": "class Solution:\n    def strStr(self, haystack: str, needle: str) -> int:\n        n, m = len(haystack), len(needle)\n        for i in range(n - m + 1):\n            if haystack[i:i+m] == needle:\n                return i\n        return -1",
      "java": "class Solution {\n    public int strStr(String haystack, String needle) {\n        int n = haystack.length(), m = needle.length();\n        for (int i = 0; i <= n - m; i++)\n            if (haystack.substring(i, i + m).equals(needle)) return i;\n        return -1;\n    }\n}",
      "javascript": "var strStr = function(haystack, needle) {\n    const n = haystack.length, m = needle.length;\n    for (let i = 0; i <= n - m; i++)\n        if (haystack.slice(i, i + m) === needle) return i;\n    return -1;\n};"
    }
  },
  {
    "id": 58,
    "title": "Length of Last Word",
    "titleCn": "最后一个单词的长度",
    "slug": "length-of-last-word",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","Bloomberg"],
    "frequency": 75,
    "tags": ["字符串"],
    "category": "字符串",
    "simpleExplanation": "给你一句话，找最后一个单词有多少个字母。先去掉末尾空格，然后从后往前数，遇到空格就停。",
    "keyInsight": "💡 从末尾往前遍历：跳过空格，再数字母直到下一个空格",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"Hello World  \" → 5","visual":"\"Hello World  \"\n先去尾部空格 → \"Hello World\"\n从末尾数: d,l,r,o,W → 5个 ✅"},
      {"step":2,"title":"🔑 一行解法（Python）","desc":"split()自动分割，取最后一个","visual":"return len(s.split()[-1])"}
    ],
    "flowchart": "flowchart TD\n    A[去掉末尾空格 s.rstrip] --> B[i=末尾, cnt=0]\n    B --> C{i>=0 且 s-i!=' '?}\n    C -->|是| D[cnt++, i--]\n    D --> C\n    C -->|否| E[返回 cnt]",
    "complexity": {"time":"O(n)","timeCn":"最多遍历整个字符串","space":"O(1)","spaceCn":"只用计数器"},
    "solution": {
      "python": "class Solution:\n    def lengthOfLastWord(self, s: str) -> int:\n        return len(s.split()[-1])",
      "java": "class Solution {\n    public int lengthOfLastWord(String s) {\n        s = s.stripTrailing();\n        int cnt = 0;\n        for (int i = s.length() - 1; i >= 0 && s.charAt(i) != ' '; i--) cnt++;\n        return cnt;\n    }\n}",
      "javascript": "var lengthOfLastWord = function(s) {\n    return s.trimEnd().split(' ').pop().length;\n};"
    }
  },
  {
    "id": 83,
    "title": "Remove Duplicates from Sorted List",
    "titleCn": "删除排序链表中的重复元素",
    "slug": "remove-duplicates-from-sorted-list",
    "difficulty": "Easy",
    "companies": ["Amazon","Microsoft","Google"],
    "frequency": 78,
    "tags": ["链表"],
    "category": "链表",
    "simpleExplanation": "有序链表里有重复的节点，把重复的删掉，只保留每个值出现一次。因为链表已排好序，相同的值一定相邻。遍历时跳过值和当前节点相同的下一个节点即可。",
    "keyInsight": "💡 跳过相同值：while cur.next and cur.val == cur.next.val: cur.next = cur.next.next",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"1→1→2→3→3 → 1→2→3","visual":"cur=1, next=1(相同) → cur.next=2\ncur=1, next=2(不同) → cur前进\ncur=2, next=3(不同) → cur前进\ncur=3, next=3(相同) → cur.next=None\n结果: 1→2→3 ✅"},
      {"step":2,"title":"🔄 循环逻辑","desc":"相同就把next指针跳过去","visual":"while cur and cur.next:\n  if cur.val == cur.next.val:\n    cur.next = cur.next.next\n  else:\n    cur = cur.next"}
    ],
    "flowchart": "flowchart TD\n    A[cur = head] --> B{cur且cur.next存在?}\n    B -->|否| C[返回 head]\n    B -->|是| D{cur.val == cur.next.val?}\n    D -->|是| E[cur.next = cur.next.next]\n    D -->|否| F[cur = cur.next]\n    E --> B\n    F --> B",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用一个指针"},
    "solution": {
      "python": "class Solution:\n    def deleteDuplicates(self, head):\n        cur = head\n        while cur and cur.next:\n            if cur.val == cur.next.val:\n                cur.next = cur.next.next\n            else:\n                cur = cur.next\n        return head",
      "java": "class Solution {\n    public ListNode deleteDuplicates(ListNode head) {\n        ListNode cur = head;\n        while (cur != null && cur.next != null) {\n            if (cur.val == cur.next.val) cur.next = cur.next.next;\n            else cur = cur.next;\n        }\n        return head;\n    }\n}",
      "javascript": "var deleteDuplicates = function(head) {\n    let cur = head;\n    while (cur && cur.next) {\n        if (cur.val === cur.next.val) cur.next = cur.next.next;\n        else cur = cur.next;\n    }\n    return head;\n};"
    }
  },
  {
    "id": 88,
    "title": "Merge Sorted Array",
    "titleCn": "合并两个有序数组",
    "slug": "merge-sorted-array",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","Microsoft","Google"],
    "frequency": 89,
    "tags": ["数组","双指针","排序"],
    "category": "双指针",
    "simpleExplanation": "两个有序数组，把 nums2 合并进 nums1（nums1 末尾有足够空间）。技巧：从末尾往前填，每次取两数中较大的放到 nums1 最后。",
    "keyInsight": "💡 从尾部往前填：避免覆盖还没比较的元素",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[1,2,3,0,0,0] 和 [2,5,6] → [1,2,2,3,5,6]","visual":"i=2(3), j=2(6), k=5: 6>3,填6,j=1,k=4\ni=2(3), j=1(5), k=4: 5>3,填5,j=0,k=3\ni=2(3), j=0(2), k=3: 3>2,填3,i=1,k=2\ni=1(2), j=0(2), k=2: 相等,填2(nums1),i=0,k=1\ni=0(1), j=0(2), k=1: 2>1,填2,j=-1,k=0\n→ nums1=[1,2,2,3,5,6] ✅"},
      {"step":2,"title":"🔑 三指针从后往前","desc":"i指向nums1有效末尾，j指向nums2末尾，k指向nums1总末尾","visual":"i=m-1, j=n-1, k=m+n-1\nwhile j>=0:\n  if i>=0 and nums1[i]>nums2[j]:\n    nums1[k]=nums1[i]; i--\n  else:\n    nums1[k]=nums2[j]; j--\n  k--"}
    ],
    "flowchart": "flowchart TD\n    A[i=m-1,j=n-1,k=m+n-1] --> B{j >= 0?}\n    B -->|否| C[完成]\n    B -->|是| D{i>=0 且 nums1-i>nums2-j?}\n    D -->|是| E[nums1-k=nums1-i, i--]\n    D -->|否| F[nums1-k=nums2-j, j--]\n    E --> G[k--]\n    F --> G\n    G --> B",
    "complexity": {"time":"O(m+n)","timeCn":"各走一遍","space":"O(1)","spaceCn":"原地操作"},
    "solution": {
      "python": "class Solution:\n    def merge(self, nums1, m: int, nums2, n: int) -> None:\n        i, j, k = m - 1, n - 1, m + n - 1\n        while j >= 0:\n            if i >= 0 and nums1[i] > nums2[j]:\n                nums1[k] = nums1[i]\n                i -= 1\n            else:\n                nums1[k] = nums2[j]\n                j -= 1\n            k -= 1",
      "java": "class Solution {\n    public void merge(int[] nums1, int m, int[] nums2, int n) {\n        int i = m-1, j = n-1, k = m+n-1;\n        while (j >= 0) {\n            if (i >= 0 && nums1[i] > nums2[j]) nums1[k--] = nums1[i--];\n            else nums1[k--] = nums2[j--];\n        }\n    }\n}",
      "javascript": "var merge = function(nums1, m, nums2, n) {\n    let i = m-1, j = n-1, k = m+n-1;\n    while (j >= 0) {\n        if (i >= 0 && nums1[i] > nums2[j]) nums1[k--] = nums1[i--];\n        else nums1[k--] = nums2[j--];\n    }\n};"
    }
  },
  {
    "id": 111,
    "title": "Minimum Depth of Binary Tree",
    "titleCn": "二叉树的最小深度",
    "slug": "minimum-depth-of-binary-tree",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","LinkedIn"],
    "frequency": 77,
    "tags": ["树","广度优先搜索","深度优先搜索"],
    "category": "树",
    "simpleExplanation": "二叉树最小深度 = 从根到最近叶节点的路径长度。用 BFS 层序遍历，第一个遇到的叶节点（左右子树都为空）所在层数就是答案。",
    "keyInsight": "💡 BFS找第一个叶节点：层序遍历遇到叶子立即返回当前层数",
    "steps": [
      {"step":1,"title":"🎯 注意陷阱","desc":"只有一个子节点时不算叶子","visual":"    1\n   /      ← 最小深度是2，不是1！\n  2\n  叶子是 2，深度=2"},
      {"step":2,"title":"🔄 BFS逐层搜索","desc":"第一个左右都为None的节点就是最近叶子","visual":"queue=[(root,1)]\n弹出(node,depth):\n  if not node.left and not node.right: return depth\n  if node.left: queue.append((node.left, depth+1))\n  if node.right: queue.append((node.right, depth+1))"}
    ],
    "flowchart": "flowchart TD\n    A[queue=deque-root,1] --> B[弹出 node,depth]\n    B --> C{无左右子节点?}\n    C -->|是| D[返回 depth 最小深度]\n    C -->|否| E[加左子到队列]\n    E --> F[加右子到队列]\n    F --> B",
    "complexity": {"time":"O(n)","timeCn":"最坏遍历所有节点","space":"O(n)","spaceCn":"队列最多一层节点"},
    "solution": {
      "python": "from collections import deque\nclass Solution:\n    def minDepth(self, root) -> int:\n        if not root: return 0\n        q = deque([(root, 1)])\n        while q:\n            node, depth = q.popleft()\n            if not node.left and not node.right:\n                return depth\n            if node.left: q.append((node.left, depth + 1))\n            if node.right: q.append((node.right, depth + 1))\n        return 0",
      "java": "class Solution {\n    public int minDepth(TreeNode root) {\n        if (root == null) return 0;\n        Queue<int[]> q = new LinkedList<>();  // [node_ref, depth]\n        // Use object array or wrapper\n        return bfs(root);\n    }\n    int bfs(TreeNode root) {\n        Queue<TreeNode> q = new LinkedList<>();\n        q.offer(root);\n        int depth = 1;\n        while (!q.isEmpty()) {\n            int size = q.size();\n            for (int i = 0; i < size; i++) {\n                TreeNode node = q.poll();\n                if (node.left == null && node.right == null) return depth;\n                if (node.left != null) q.offer(node.left);\n                if (node.right != null) q.offer(node.right);\n            }\n            depth++;\n        }\n        return depth;\n    }\n}",
      "javascript": "var minDepth = function(root) {\n    if (!root) return 0;\n    const q = [[root, 1]];\n    while (q.length) {\n        const [node, depth] = q.shift();\n        if (!node.left && !node.right) return depth;\n        if (node.left) q.push([node.left, depth + 1]);\n        if (node.right) q.push([node.right, depth + 1]);\n    }\n    return 0;\n};"
    }
  },
  {
    "id": 144,
    "title": "Binary Tree Preorder Traversal",
    "titleCn": "二叉树的前序遍历",
    "slug": "binary-tree-preorder-traversal",
    "difficulty": "Easy",
    "companies": ["Amazon","Microsoft","Google"],
    "frequency": 79,
    "tags": ["树","深度优先搜索","栈"],
    "category": "树",
    "simpleExplanation": "二叉树前序遍历 = 根→左→右。递归版本极简：先记录根，再递归左子树，再递归右子树。迭代版用栈：压入右子树再压左子树（因为栈后进先出，左先出）。",
    "keyInsight": "💡 前序 = 根左右；迭代时先压右再压左，保证左先被处理",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"前序遍历 [1,null,2,3] → [1,2,3]… 不对，是[1,2,3]按根左右","visual":"    1\n     \\\n      2\n     /\n    3\n前序: 1 → 2 → 3"},
      {"step":2,"title":"🔄 迭代栈过程","desc":"压右再压左，每次弹出就记录","visual":"stack=[1]\n弹1→记录1, 压右(2)\nstack=[2]\n弹2→记录2, 压左(3)\nstack=[3]\n弹3→记录3\n结果=[1,2,3]"}
    ],
    "flowchart": "flowchart TD\n    A[stack=-root] --> B{stack非空?}\n    B -->|否| C[返回结果]\n    B -->|是| D[pop node]\n    D --> E[记录 node.val]\n    E --> F[压入 node.right]\n    F --> G[压入 node.left]\n    G --> B",
    "complexity": {"time":"O(n)","timeCn":"每个节点访问一次","space":"O(n)","spaceCn":"栈最多n个节点"},
    "solution": {
      "python": "class Solution:\n    def preorderTraversal(self, root):\n        if not root: return []\n        res, stack = [], [root]\n        while stack:\n            node = stack.pop()\n            res.append(node.val)\n            if node.right: stack.append(node.right)\n            if node.left: stack.append(node.left)\n        return res",
      "java": "class Solution {\n    public List<Integer> preorderTraversal(TreeNode root) {\n        List<Integer> res = new ArrayList<>();\n        if (root == null) return res;\n        Deque<TreeNode> stack = new ArrayDeque<>();\n        stack.push(root);\n        while (!stack.isEmpty()) {\n            TreeNode node = stack.pop();\n            res.add(node.val);\n            if (node.right != null) stack.push(node.right);\n            if (node.left != null) stack.push(node.left);\n        }\n        return res;\n    }\n}",
      "javascript": "var preorderTraversal = function(root) {\n    if (!root) return [];\n    const res = [], stack = [root];\n    while (stack.length) {\n        const node = stack.pop();\n        res.push(node.val);\n        if (node.right) stack.push(node.right);\n        if (node.left) stack.push(node.left);\n    }\n    return res;\n};"
    }
  },
  {
    "id": 203,
    "title": "Remove Linked List Elements",
    "titleCn": "移除链表元素",
    "slug": "remove-linked-list-elements",
    "difficulty": "Easy",
    "companies": ["Amazon","Adobe","Microsoft"],
    "frequency": 77,
    "tags": ["链表","递归"],
    "category": "链表",
    "simpleExplanation": "删除链表中所有值等于 val 的节点。用虚拟头节点（dummy）简化处理：dummy.next = head，然后遍历，遇到值等于 val 的节点就跳过（cur.next = cur.next.next）。",
    "keyInsight": "💡 虚拟头节点（dummy）避免处理头节点被删的边界情况",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[1,2,6,3,4,5,6], val=6 → [1,2,3,4,5]","visual":"dummy→1→2→6→3→4→5→6\ncur=dummy\ncur.next=1(≠6) → cur前进\ncur.next=2(≠6) → cur前进\ncur.next=6(=6) → cur.next=3 (跳过6)\ncur.next=3(≠6) → ...以此类推"},
      {"step":2,"title":"🔑 虚拟头节点","desc":"dummy.next=head，最后返回dummy.next","visual":"dummy = ListNode(0)\ndummy.next = head\ncur = dummy\nwhile cur.next:\n  if cur.next.val == val:\n    cur.next = cur.next.next\n  else:\n    cur = cur.next\nreturn dummy.next"}
    ],
    "flowchart": "flowchart TD\n    A[dummy->head, cur=dummy] --> B{cur.next 存在?}\n    B -->|否| C[返回 dummy.next]\n    B -->|是| D{cur.next.val == val?}\n    D -->|是| E[cur.next = cur.next.next]\n    D -->|否| F[cur = cur.next]\n    E --> B\n    F --> B",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用一个额外节点"},
    "solution": {
      "python": "class Solution:\n    def removeElements(self, head, val: int):\n        dummy = ListNode(0)\n        dummy.next = head\n        cur = dummy\n        while cur.next:\n            if cur.next.val == val:\n                cur.next = cur.next.next\n            else:\n                cur = cur.next\n        return dummy.next",
      "java": "class Solution {\n    public ListNode removeElements(ListNode head, int val) {\n        ListNode dummy = new ListNode(0, head);\n        ListNode cur = dummy;\n        while (cur.next != null) {\n            if (cur.next.val == val) cur.next = cur.next.next;\n            else cur = cur.next;\n        }\n        return dummy.next;\n    }\n}",
      "javascript": "var removeElements = function(head, val) {\n    const dummy = { val: 0, next: head };\n    let cur = dummy;\n    while (cur.next) {\n        if (cur.next.val === val) cur.next = cur.next.next;\n        else cur = cur.next;\n    }\n    return dummy.next;\n};"
    }
  },
  {
    "id": 228,
    "title": "Summary Ranges",
    "titleCn": "汇总区间",
    "slug": "summary-ranges",
    "difficulty": "Easy",
    "companies": ["Google","Amazon","Oracle"],
    "frequency": 74,
    "tags": ["数组"],
    "category": "数组",
    "simpleExplanation": "给你有序不重复数组，把连续的数字合并成区间表示。比如 [0,1,2,4,5,7] → [\"0->2\",\"4->5\",\"7\"]。遍历数组，找到每段连续区间的起点和终点。",
    "keyInsight": "💡 遍历找连续区间：记录start，当下一个不连续时输出[start->end]",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[0,1,2,4,5,7] → [\"0->2\",\"4->5\",\"7\"]","visual":"i=0(0): start=0\ni=1(1): 连续\ni=2(2): 连续\ni=3(4): 不连续! 输出\"0->2\", start=4\ni=4(5): 连续\ni=5(7): 不连续 → 输出\"4->5\", start=7\n最后输出\"7\""},
      {"step":2,"title":"🔑 判断断点","desc":"nums[i+1] != nums[i]+1 时是断点","visual":"start = nums[0]\nfor i in range(len(nums)):\n  if i+1==n or nums[i+1]!=nums[i]+1:\n    if start==nums[i]: res.append(str(start))\n    else: res.append(f\"{start}->{nums[i]}\")\n    if i+1<n: start=nums[i+1]"}
    ],
    "flowchart": "flowchart TD\n    A[start=nums-0] --> B[i遍历]\n    B --> C{是最后一个或下一个不连续?}\n    C -->|否| B\n    C -->|是| D{start==nums-i?}\n    D -->|是| E[输出 str-start]\n    D -->|否| F[输出 start->nums-i]\n    E --> G[start=nums-i+1]\n    F --> G\n    G --> B",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"不算输出空间"},
    "solution": {
      "python": "class Solution:\n    def summaryRanges(self, nums):\n        res, n = [], len(nums)\n        if not n: return res\n        start = nums[0]\n        for i in range(n):\n            if i + 1 == n or nums[i + 1] != nums[i] + 1:\n                if start == nums[i]:\n                    res.append(str(start))\n                else:\n                    res.append(f\"{start}->{nums[i]}\")\n                if i + 1 < n:\n                    start = nums[i + 1]\n        return res",
      "java": "class Solution {\n    public List<String> summaryRanges(int[] nums) {\n        List<String> res = new ArrayList<>();\n        int n = nums.length, i = 0;\n        while (i < n) {\n            int start = nums[i];\n            while (i + 1 < n && nums[i + 1] == nums[i] + 1) i++;\n            if (start == nums[i]) res.add(String.valueOf(start));\n            else res.add(start + \"->\" + nums[i]);\n            i++;\n        }\n        return res;\n    }\n}",
      "javascript": "var summaryRanges = function(nums) {\n    const res = [];\n    let i = 0;\n    while (i < nums.length) {\n        const start = nums[i];\n        while (i + 1 < nums.length && nums[i+1] === nums[i] + 1) i++;\n        res.push(start === nums[i] ? `${start}` : `${start}->${nums[i]}`);\n        i++;\n    }\n    return res;\n};"
    }
  },
  {
    "id": 278,
    "title": "First Bad Version",
    "titleCn": "第一个错误的版本",
    "slug": "first-bad-version",
    "difficulty": "Easy",
    "companies": ["Amazon","Facebook","Google"],
    "frequency": 80,
    "tags": ["二分查找"],
    "category": "二分查找",
    "simpleExplanation": "有 n 个版本 1~n，某个版本开始出错，之后所有版本都是错的。用二分查找找到第一个错误版本——每次检查中间版本，如果是错的就往左找，否则往右找。",
    "keyInsight": "💡 二分找「第一个True」：isBadVersion(mid)为True则r=mid，否则l=mid+1",
    "steps": [
      {"step":1,"title":"🎯 示例 n=5, bad=4","desc":"版本[1,2,3,4,5]，4开始出错","visual":"l=1, r=5, mid=3: isBad(3)=False → l=4\nl=4, r=5, mid=4: isBad(4)=True → r=4\nl=4, r=4 → 返回4 ✅"},
      {"step":2,"title":"🔑 左闭右闭二分","desc":"当 isBad(mid)=True 时 r=mid（不是mid-1），防止错过答案","visual":"while l < r:\n  mid = (l+r)//2\n  if isBadVersion(mid):\n    r = mid  # 答案可能就是mid本身\n  else:\n    l = mid + 1\nreturn l"}
    ],
    "flowchart": "flowchart TD\n    A[l=1, r=n] --> B{l < r?}\n    B -->|否| C[返回 l]\n    B -->|是| D[mid = l+r//2]\n    D --> E{isBadVersion-mid?}\n    E -->|是| F[r = mid]\n    E -->|否| G[l = mid+1]\n    F --> B\n    G --> B",
    "complexity": {"time":"O(log n)","timeCn":"二分查找","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def firstBadVersion(self, n: int) -> int:\n        l, r = 1, n\n        while l < r:\n            mid = (l + r) // 2\n            if isBadVersion(mid):\n                r = mid\n            else:\n                l = mid + 1\n        return l",
      "java": "public class Solution extends VersionControl {\n    public int firstBadVersion(int n) {\n        int l = 1, r = n;\n        while (l < r) {\n            int mid = l + (r - l) / 2;\n            if (isBadVersion(mid)) r = mid;\n            else l = mid + 1;\n        }\n        return l;\n    }\n}",
      "javascript": "var solution = function(isBadVersion) {\n    return function(n) {\n        let l = 1, r = n;\n        while (l < r) {\n            const mid = (l + r) >> 1;\n            if (isBadVersion(mid)) r = mid;\n            else l = mid + 1;\n        }\n        return l;\n    };\n};"
    }
  },
  {
    "id": 374,
    "title": "Guess Number Higher or Lower",
    "titleCn": "猜数字大小",
    "slug": "guess-number-higher-or-lower",
    "difficulty": "Easy",
    "companies": ["Google","Amazon"],
    "frequency": 73,
    "tags": ["二分查找","交互"],
    "category": "二分查找",
    "simpleExplanation": "系统心里想一个1到n的数，你来猜，每次猜完系统告诉你猜高了(-1)、猜低了(1)还是猜对了(0)。经典二分查找：每次猜中间值，根据反馈缩小范围。",
    "keyInsight": "💡 标准二分：猜mid，-1则r=mid-1，1则l=mid+1，0则找到",
    "steps": [
      {"step":1,"title":"🎯 示例 n=10, pick=6","desc":"从1到10猜数字6","visual":"l=1,r=10,mid=5: guess(5)=1(低了) → l=6\nl=6,r=10,mid=8: guess(8)=-1(高了) → r=7\nl=6,r=7,mid=6: guess(6)=0 → 找到! ✅"},
      {"step":2,"title":"🔄 二分模板","desc":"标准左闭右闭","visual":"while l <= r:\n  mid=(l+r)//2\n  g=guess(mid)\n  if g==0: return mid\n  elif g==-1: r=mid-1\n  else: l=mid+1"}
    ],
    "flowchart": "flowchart TD\n    A[l=1, r=n] --> B{l<=r?}\n    B -->|否| C[无答案]\n    B -->|是| D[mid=l+r//2]\n    D --> E[g=guess-mid]\n    E --> F{g==0?}\n    F -->|是| G[返回 mid]\n    F -->|否| H{g==-1?}\n    H -->|是| I[r=mid-1]\n    H -->|否| J[l=mid+1]\n    I --> B\n    J --> B",
    "complexity": {"time":"O(log n)","timeCn":"二分查找","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def guessNumber(self, n: int) -> int:\n        l, r = 1, n\n        while l <= r:\n            mid = (l + r) // 2\n            g = guess(mid)\n            if g == 0: return mid\n            elif g == -1: r = mid - 1\n            else: l = mid + 1\n        return -1",
      "java": "public class Solution extends GuessGame {\n    public int guessNumber(int n) {\n        int l = 1, r = n;\n        while (l <= r) {\n            int mid = l + (r - l) / 2;\n            int g = guess(mid);\n            if (g == 0) return mid;\n            else if (g == -1) r = mid - 1;\n            else l = mid + 1;\n        }\n        return -1;\n    }\n}",
      "javascript": "var guessNumber = function(n) {\n    let l = 1, r = n;\n    while (l <= r) {\n        const mid = (l + r) >> 1;\n        const g = guess(mid);\n        if (g === 0) return mid;\n        else if (g === -1) r = mid - 1;\n        else l = mid + 1;\n    }\n    return -1;\n};"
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

    print(f"\n✅ 批次3完成！新增 {added} 道，当前总计 {len(problems)} 道")

if __name__ == "__main__":
    main()
