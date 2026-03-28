#!/usr/bin/env python3
"""批次6：最后冲刺到100+（贪心 + 位运算 + 哈希 + 设计）"""
import json, os

NEW_PROBLEMS = [
  {
    "id": 45,
    "title": "Jump Game II",
    "titleCn": "跳跃游戏 II",
    "slug": "jump-game-ii",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft"],
    "frequency": 83,
    "tags": ["贪心","数组","动态规划"],
    "category": "贪心",
    "simpleExplanation": "每次跳跃可以跳1到nums[i]步，用最少步数到达末尾。贪心：每一步都跳到能让下一步覆盖范围最远的位置，不需要枚举所有情况。",
    "keyInsight": "💡 贪心：每步在当前范围内找能跳到最远的位置，更新下一步最远可达",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[2,3,1,1,4] → 2步","visual":"index: 0 1 2 3 4\nvalue: 2 3 1 1 4\n第0步: 从0可到1,2 → 下一步最远可达:max(0+2,1+3)=4\n第1步: 从1可到4 → 到达终点！共2步 ✅"},
      {"step":2,"title":"🔄 贪心逻辑","desc":"curEnd=当前步能到的最远，farthest=下一步能到的最远","visual":"jumps=curEnd=farthest=0\nfor i in range(n-1):\n  farthest=max(farthest,i+nums[i])\n  if i==curEnd:\n    jumps+=1\n    curEnd=farthest\n    if curEnd>=n-1: break\nreturn jumps"}
    ],
    "flowchart": "flowchart TD\n    A[jumps=0,curEnd=0,farthest=0] --> B[遍历 i 到 n-2]\n    B --> C[farthest=max-farthest,i+nums-i]\n    C --> D{i==curEnd?}\n    D -->|是| E[jumps++, curEnd=farthest]\n    E --> F{curEnd>=n-1?}\n    F -->|是| G[break]\n    D -->|否| B\n    G --> H[返回 jumps]\n    B -->|完| H",
    "complexity": {"time":"O(n)","timeCn":"只遍历一次","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def jump(self, nums) -> int:\n        n = len(nums)\n        jumps = cur_end = farthest = 0\n        for i in range(n - 1):\n            farthest = max(farthest, i + nums[i])\n            if i == cur_end:\n                jumps += 1\n                cur_end = farthest\n                if cur_end >= n - 1:\n                    break\n        return jumps",
      "java": "class Solution {\n    public int jump(int[] nums) {\n        int jumps = 0, curEnd = 0, farthest = 0, n = nums.length;\n        for (int i = 0; i < n-1; i++) {\n            farthest = Math.max(farthest, i+nums[i]);\n            if (i == curEnd) { jumps++; curEnd=farthest; if(curEnd>=n-1) break; }\n        }\n        return jumps;\n    }\n}",
      "javascript": "var jump = function(nums) {\n    let jumps=0, curEnd=0, farthest=0, n=nums.length;\n    for (let i=0; i<n-1; i++) {\n        farthest = Math.max(farthest, i+nums[i]);\n        if (i===curEnd) { jumps++; curEnd=farthest; if(curEnd>=n-1) break; }\n    }\n    return jumps;\n};"
    }
  },
  {
    "id": 142,
    "title": "Linked List Cycle II",
    "titleCn": "环形链表 II",
    "slug": "linked-list-cycle-ii",
    "difficulty": "Medium",
    "companies": ["Amazon","Microsoft","Bloomberg"],
    "frequency": 82,
    "tags": ["哈希表","链表","双指针"],
    "category": "双指针",
    "simpleExplanation": "找链表中环的入口节点。用Floyd判圈：快慢指针相遇后，再用一个指针从头出发，与慢指针同速走，再次相遇处就是环的入口。",
    "keyInsight": "💡 Floyd判圈：相遇后ptr从head出发，ptr和slow同速，再次相遇=环入口",
    "steps": [
      {"step":1,"title":"🎯 数学原理","desc":"设链头到环入口距离a，环长c，相遇点到入口距离b","visual":"快指针走: a+b+nc\n慢指针走: a+b\n快=2×慢 → a+b+nc=2(a+b) → a=nc-b\n从相遇点再走a步 = 先走nc-b步 = 绕了n圈回到入口"},
      {"step":2,"title":"🔄 算法","desc":"第一阶段找相遇点，第二阶段找入口","visual":"slow=fast=head\nwhile fast and fast.next:\n  slow=slow.next; fast=fast.next.next\n  if slow==fast: break\nptr=head\nwhile ptr!=slow:\n  ptr=ptr.next; slow=slow.next\nreturn ptr"}
    ],
    "flowchart": "flowchart TD\n    A[slow=fast=head] --> B[slow=slow.next\nfast=fast.next.next]\n    B --> C{slow==fast?}\n    C -->|否| B\n    C -->|是| D[ptr=head]\n    D --> E[ptr=ptr.next\nslow=slow.next]\n    E --> F{ptr==slow?}\n    F -->|否| E\n    F -->|是| G[返回 ptr 环入口]",
    "complexity": {"time":"O(n)","timeCn":"快慢指针各走O(n)步","space":"O(1)","spaceCn":"只用几个指针"},
    "solution": {
      "python": "class Solution:\n    def detectCycle(self, head):\n        slow = fast = head\n        while fast and fast.next:\n            slow = slow.next\n            fast = fast.next.next\n            if slow == fast:\n                ptr = head\n                while ptr != slow:\n                    ptr = ptr.next\n                    slow = slow.next\n                return ptr\n        return None",
      "java": "public class Solution {\n    public ListNode detectCycle(ListNode head) {\n        ListNode slow = head, fast = head;\n        while (fast != null && fast.next != null) {\n            slow = slow.next; fast = fast.next.next;\n            if (slow == fast) {\n                ListNode ptr = head;\n                while (ptr != slow) { ptr=ptr.next; slow=slow.next; }\n                return ptr;\n            }\n        }\n        return null;\n    }\n}",
      "javascript": "var detectCycle = function(head) {\n    let slow = head, fast = head;\n    while (fast && fast.next) {\n        slow=slow.next; fast=fast.next.next;\n        if (slow===fast) {\n            let ptr=head;\n            while(ptr!==slow){ptr=ptr.next;slow=slow.next;}\n            return ptr;\n        }\n    }\n    return null;\n};"
    }
  },
  {
    "id": 221,
    "title": "Maximal Square",
    "titleCn": "最大正方形",
    "slug": "maximal-square",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Apple"],
    "frequency": 84,
    "tags": ["数组","动态规划","矩阵"],
    "category": "动态规划",
    "simpleExplanation": "在只含0和1的矩阵中找面积最大的全1正方形。DP：dp[i][j] 表示以(i,j)为右下角的最大正方形边长。若matrix[i][j]=1，则dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1。",
    "keyInsight": "💡 dp[i][j] = min(上,左,左上) + 1（若当前格为1）",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[[1,0,1,0,0],[1,0,1,1,1],[1,1,1,1,1],[1,0,0,1,0]] → 4（2×2）","visual":"dp:\n1 0 1 0 0\n1 0 1 1 1\n1 1 1 2 2\n1 0 0 1 0\n最大边长=2，面积=4"},
      {"step":2,"title":"🔄 转移方程","desc":"三个方向的最小值决定正方形大小","visual":"for i in 1..m:\n  for j in 1..n:\n    if matrix[i][j]=='1':\n      dp[i][j]=min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])+1\n      max_side=max(max_side,dp[i][j])\nreturn max_side**2"}
    ],
    "flowchart": "flowchart TD\n    A[dp全0,max_side=0] --> B[遍历i,j]\n    B --> C{matrix-i-j=='1'?}\n    C -->|是| D[dp-i-j=min-上,左,左上+1]\n    D --> E[更新max_side]\n    C -->|否| B\n    E --> B\n    B -->|完| F[返回 max_side^2]",
    "complexity": {"time":"O(m×n)","timeCn":"只遍历一次矩阵","space":"O(m×n)","spaceCn":"dp数组，可优化为O(n)"},
    "solution": {
      "python": "class Solution:\n    def maximalSquare(self, matrix) -> int:\n        m, n = len(matrix), len(matrix[0])\n        dp = [[0]*(n+1) for _ in range(m+1)]\n        max_side = 0\n        for i in range(1, m+1):\n            for j in range(1, n+1):\n                if matrix[i-1][j-1] == '1':\n                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1\n                    max_side = max(max_side, dp[i][j])\n        return max_side * max_side",
      "java": "class Solution {\n    public int maximalSquare(char[][] matrix) {\n        int m=matrix.length, n=matrix[0].length;\n        int[][] dp = new int[m+1][n+1];\n        int maxSide = 0;\n        for (int i=1;i<=m;i++)\n            for (int j=1;j<=n;j++)\n                if (matrix[i-1][j-1]=='1') {\n                    dp[i][j]=Math.min(dp[i-1][j],Math.min(dp[i][j-1],dp[i-1][j-1]))+1;\n                    maxSide=Math.max(maxSide,dp[i][j]);\n                }\n        return maxSide*maxSide;\n    }\n}",
      "javascript": "var maximalSquare = function(matrix) {\n    const m=matrix.length, n=matrix[0].length;\n    const dp=Array.from({length:m+1},()=>new Array(n+1).fill(0));\n    let maxSide=0;\n    for(let i=1;i<=m;i++)\n        for(let j=1;j<=n;j++)\n            if(matrix[i-1][j-1]==='1'){\n                dp[i][j]=Math.min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])+1;\n                maxSide=Math.max(maxSide,dp[i][j]);\n            }\n    return maxSide*maxSide;\n};"
    }
  },
  {
    "id": 315,
    "title": "Count of Smaller Numbers After Self",
    "titleCn": "计算右侧小于当前元素的个数",
    "slug": "count-of-smaller-numbers-after-self",
    "difficulty": "Hard",
    "companies": ["Amazon","Google","Google","Facebook"],
    "frequency": 80,
    "tags": ["数组","二分查找","分治","二叉搜索树","归并排序","索引树","线段树"],
    "category": "分治",
    "simpleExplanation": "对每个元素，统计它右边有多少个比它小的数。经典方法：从右往左维护一个有序列表，每次用二分找插入位置，插入位置就是右边比当前元素小的数量。",
    "keyInsight": "💡 从右往左构建有序列表，bisect_left找插入位置=右边比它小的元素数",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"[5,2,6,1] → [2,1,1,0]","visual":"从右往左:\ni=3: 1, sorted=[], bisect_left([],1)=0, 插入→[1]\ni=2: 6, bisect_left([1],6)=1, 插入→[1,6]  count=1\ni=1: 2, bisect_left([1,6],2)=1, 插入→[1,2,6] count=1\ni=0: 5, bisect_left([1,2,6],5)=2, count=2\n结果: [2,1,1,0] ✅"},
      {"step":2,"title":"🔑 二分插入","desc":"sorted_list从右往左建，bisect_left返回有多少元素比它小","visual":"import bisect\nsorted_list=[]\nres=[]\nfor n in reversed(nums):\n  pos=bisect.bisect_left(sorted_list,n)\n  res.append(pos)\n  sorted_list.insert(pos,n)\nreturn res[::-1]"}
    ],
    "flowchart": "flowchart TD\n    A[sorted_list=[], 从右往左] --> B[bisect_left找位置pos]\n    B --> C[res追加pos]\n    C --> D[在pos处插入当前元素]\n    D --> A\n    A -->|完| E[反转res返回]",
    "complexity": {"time":"O(n²)","timeCn":"每次insert最坏O(n)，共n次","space":"O(n)","spaceCn":"有序列表"},
    "solution": {
      "python": "import bisect\nclass Solution:\n    def countSmaller(self, nums):\n        sorted_list = []\n        res = []\n        for n in reversed(nums):\n            pos = bisect.bisect_left(sorted_list, n)\n            res.append(pos)\n            sorted_list.insert(pos, n)\n        return res[::-1]",
      "java": "class Solution {\n    public List<Integer> countSmaller(int[] nums) {\n        List<Integer> sorted = new ArrayList<>(), res = new ArrayList<>();\n        for (int i = nums.length-1; i >= 0; i--) {\n            int l=0,r=sorted.size();\n            while(l<r){int m=(l+r)/2;if(sorted.get(m)<nums[i])l=m+1;else r=m;}\n            res.add(0,l);\n            sorted.add(l,nums[i]);\n        }\n        return res;\n    }\n}",
      "javascript": "var countSmaller = function(nums) {\n    const sorted=[], res=[];\n    for(let i=nums.length-1;i>=0;i--){\n        let l=0,r=sorted.length;\n        while(l<r){const m=(l+r)>>1;if(sorted[m]<nums[i])l=m+1;else r=m;}\n        res.unshift(l);\n        sorted.splice(l,0,nums[i]);\n    }\n    return res;\n};"
    }
  },
  {
    "id": 371,
    "title": "Sum of Two Integers",
    "titleCn": "两整数之和",
    "slug": "sum-of-two-integers",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Microsoft"],
    "frequency": 78,
    "tags": ["位运算","数学"],
    "category": "位运算",
    "simpleExplanation": "不用 + 和 - 实现两数相加。位运算思路：a XOR b 得到各位相加（不进位），a AND b 左移1位得到进位，重复直到进位为0。",
    "keyInsight": "💡 a^b=无进位和，(a&b)<<1=进位，重复直到进位为0",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"1+2=3，用位运算","visual":"a=1(001), b=2(010)\n1^2=011=3, 1&2=000 进位=0\n→ 直接返回3 ✅\n\na=3(011), b=5(101)\n3^5=110=6, 3&5=001 进位=010\n6^2=100=4, 6&2=010&... 继续"},
      {"step":2,"title":"🔄 循环直到无进位","desc":"Python需处理负数（32位掩码）","visual":"# Python版（需处理负数）\nMASK=0xFFFFFFFF\nwhile b:\n  carry=(a&b&MASK)<<1\n  a=(a^b)&MASK\n  b=carry&MASK\n# 转回有符号\nreturn a if a<0x80000000 else ~(a^MASK)"}
    ],
    "flowchart": "flowchart TD\n    A[a,b输入] --> B{b!=0?}\n    B -->|是| C[carry=-a AND b-<<1]\n    C --> D[a=a XOR b]\n    D --> E[b=carry]\n    E --> B\n    B -->|否| F[返回 a]",
    "complexity": {"time":"O(1)","timeCn":"最多32次循环（32位整数）","space":"O(1)","spaceCn":"只用几个变量"},
    "solution": {
      "python": "class Solution:\n    def getSum(self, a: int, b: int) -> int:\n        MASK = 0xFFFFFFFF\n        while b:\n            carry = ((a & b) & MASK) << 1\n            a = (a ^ b) & MASK\n            b = carry & MASK\n        return a if a < 0x80000000 else ~(a ^ MASK)",
      "java": "class Solution {\n    public int getSum(int a, int b) {\n        while (b != 0) {\n            int carry = (a & b) << 1;\n            a = a ^ b;\n            b = carry;\n        }\n        return a;\n    }\n}",
      "javascript": "var getSum = function(a, b) {\n    while (b !== 0) {\n        const carry = (a & b) << 1;\n        a = a ^ b;\n        b = carry;\n    }\n    return a;\n};"
    }
  },
  {
    "id": 383,
    "title": "Ransom Note",
    "titleCn": "赎金信",
    "slug": "ransom-note",
    "difficulty": "Easy",
    "companies": ["Amazon","Google","Facebook"],
    "frequency": 75,
    "tags": ["哈希表","字符串","计数"],
    "category": "哈希表",
    "simpleExplanation": "判断能否用杂志里的字母拼出赎金信。用哈希表统计杂志每个字母的数量，然后逐一对照赎金信里的字母，若某个字母不够用就返回 False。",
    "keyInsight": "💡 统计杂志字母频率，赎金信每用一个字母就减一，不够则False",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"ransomNote=\"aa\", magazine=\"aab\" → True","visual":"magazine计数: {a:2, b:1}\nransomNote: a(用1,剩1) a(用1,剩0) → True ✅"},
      {"step":2,"title":"🔑 Counter相减","desc":"用Python Counter直接做差集检测","visual":"from collections import Counter\nmag=Counter(magazine)\nfor c in ransomNote:\n  mag[c]-=1\n  if mag[c]<0: return False\nreturn True"}
    ],
    "flowchart": "flowchart TD\n    A[统计magazine字母频率] --> B[遍历ransomNote每个字母c]\n    B --> C[freq-c -= 1]\n    C --> D{freq-c < 0?}\n    D -->|是| E[返回 False]\n    D -->|否| B\n    B -->|完| F[返回 True]",
    "complexity": {"time":"O(m+n)","timeCn":"m为ransomNote长，n为magazine长","space":"O(1)","spaceCn":"只有26个字母计数"},
    "solution": {
      "python": "from collections import Counter\nclass Solution:\n    def canConstruct(self, ransomNote: str, magazine: str) -> bool:\n        freq = Counter(magazine)\n        for c in ransomNote:\n            freq[c] -= 1\n            if freq[c] < 0:\n                return False\n        return True",
      "java": "class Solution {\n    public boolean canConstruct(String ransomNote, String magazine) {\n        int[] freq = new int[26];\n        for (char c : magazine.toCharArray()) freq[c-'a']++;\n        for (char c : ransomNote.toCharArray())\n            if (--freq[c-'a'] < 0) return false;\n        return true;\n    }\n}",
      "javascript": "var canConstruct = function(ransomNote, magazine) {\n    const freq = new Array(26).fill(0);\n    for (const c of magazine) freq[c.charCodeAt(0)-97]++;\n    for (const c of ransomNote)\n        if (--freq[c.charCodeAt(0)-97] < 0) return false;\n    return true;\n};"
    }
  },
  {
    "id": 409,
    "title": "Longest Palindrome",
    "titleCn": "最长回文串",
    "slug": "longest-palindrome",
    "difficulty": "Easy",
    "companies": ["Google","Amazon","Facebook"],
    "frequency": 74,
    "tags": ["贪心","哈希表","字符串"],
    "category": "哈希表",
    "simpleExplanation": "给一堆字符，用这些字符能构造的最长回文串有多长。贪心：每个出现偶数次的字母可以全用；奇数次的字母只能用偶数部分(count-1)；最后若有任意一个奇数次字母，可以放正中间，长度+1。",
    "keyInsight": "💡 偶数次字母全用，奇数次用count//2×2，若有奇数次字母就+1放中间",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"\"abccccdd\" → 7","visual":"a:1, b:1, c:4, d:2\n偶数: c用4, d用2 → 6\n奇数: a用0, b用0\n有奇数次字母? 有(a或b)→+1=7\n结果: dccaccd 类似 ✅"},
      {"step":2,"title":"🔑 奇偶统计","desc":"统计各字母频率，按奇偶分类","visual":"ctr=Counter(s)\nres=0, odd_exists=False\nfor cnt in ctr.values():\n  res+=cnt//2*2\n  if cnt%2==1: odd_exists=True\nreturn res+1 if odd_exists else res"}
    ],
    "flowchart": "flowchart TD\n    A[统计各字母频率] --> B[res=0, odd=False]\n    B --> C[遍历每个频率cnt]\n    C --> D[res+=cnt//2×2]\n    D --> E{cnt是奇数?}\n    E -->|是| F[odd=True]\n    E -->|否| C\n    F --> C\n    C -->|完| G{odd?}\n    G -->|是| H[返回 res+1]\n    G -->|否| I[返回 res]",
    "complexity": {"time":"O(n)","timeCn":"统计字符频率","space":"O(1)","spaceCn":"最多26个字母"},
    "solution": {
      "python": "from collections import Counter\nclass Solution:\n    def longestPalindrome(self, s: str) -> int:\n        res, odd = 0, False\n        for cnt in Counter(s).values():\n            res += cnt // 2 * 2\n            if cnt % 2 == 1:\n                odd = True\n        return res + 1 if odd else res",
      "java": "class Solution {\n    public int longestPalindrome(String s) {\n        int[] freq = new int[128];\n        for (char c : s.toCharArray()) freq[c]++;\n        int res = 0; boolean odd = false;\n        for (int cnt : freq) {\n            res += cnt/2*2;\n            if (cnt%2==1) odd = true;\n        }\n        return odd ? res+1 : res;\n    }\n}",
      "javascript": "var longestPalindrome = function(s) {\n    const freq = {};\n    for (const c of s) freq[c]=(freq[c]||0)+1;\n    let res=0, odd=false;\n    for (const cnt of Object.values(freq)) {\n        res+=Math.floor(cnt/2)*2;\n        if(cnt%2===1) odd=true;\n    }\n    return odd ? res+1 : res;\n};"
    }
  },
  {
    "id": 424,
    "title": "Longest Repeating Character Replacement",
    "titleCn": "替换后的最长重复字符",
    "slug": "longest-repeating-character-replacement",
    "difficulty": "Medium",
    "companies": ["Amazon","Google","Facebook","Bloomberg"],
    "frequency": 83,
    "tags": ["哈希表","字符串","滑动窗口"],
    "category": "滑动窗口",
    "simpleExplanation": "字符串中最多替换 k 个字符，能得到的最长重复字符子串有多长。滑动窗口：维护窗口内最频繁字符的计数，若 窗口长度 - 最频繁字符数 > k，则收缩窗口。",
    "keyInsight": "💡 滑动窗口：window_size - max_count <= k，不满足则左移窗口",
    "steps": [
      {"step":1,"title":"🎯 示例","desc":"s=\"AABABBA\", k=1 → 4","visual":"窗口AABA: maxCount=3(A), 4-3=1<=k=1 ✅\n窗口ABAB: maxCount=2(A或B), 4-2=2>k=1❌ 收缩\n最终最长=4"},
      {"step":2,"title":"🔄 窗口逻辑","desc":"maxCount只增不减（关键优化：即使收缩窗口也不减maxCount）","visual":"l=0, maxCount=0, freq={}\nfor r in range(n):\n  freq[s[r]]+=1\n  maxCount=max(maxCount,freq[s[r]])\n  if r-l+1-maxCount>k:\n    freq[s[l]]-=1; l+=1\n return n-l"}
    ],
    "flowchart": "flowchart TD\n    A[l=0, maxCount=0] --> B[r右扩, freq-s-r++]\n    B --> C[maxCount=max-maxCount,freq-s-r]\n    C --> D{r-l+1-maxCount>k?}\n    D -->|是| E[freq-s-l--, l++]\n    D -->|否| B\n    E --> B\n    B -->|完| F[返回 n-l]",
    "complexity": {"time":"O(n)","timeCn":"左右指针各走一遍","space":"O(1)","spaceCn":"26字母计数"},
    "solution": {
      "python": "class Solution:\n    def characterReplacement(self, s: str, k: int) -> int:\n        freq = {}\n        l = max_count = 0\n        for r, c in enumerate(s):\n            freq[c] = freq.get(c, 0) + 1\n            max_count = max(max_count, freq[c])\n            if r - l + 1 - max_count > k:\n                freq[s[l]] -= 1\n                l += 1\n        return len(s) - l",
      "java": "class Solution {\n    public int characterReplacement(String s, int k) {\n        int[] freq = new int[26];\n        int l=0, maxCount=0;\n        for (int r=0; r<s.length(); r++) {\n            freq[s.charAt(r)-'A']++;\n            maxCount=Math.max(maxCount,freq[s.charAt(r)-'A']);\n            if (r-l+1-maxCount>k) { freq[s.charAt(l)-'A']--; l++; }\n        }\n        return s.length()-l;\n    }\n}",
      "javascript": "var characterReplacement = function(s, k) {\n    const freq=new Array(26).fill(0);\n    let l=0, maxCount=0;\n    for(let r=0;r<s.length;r++){\n        freq[s.charCodeAt(r)-65]++;\n        maxCount=Math.max(maxCount,freq[s.charCodeAt(r)-65]);\n        if(r-l+1-maxCount>k){freq[s.charCodeAt(l)-65]--;l++;}\n    }\n    return s.length-l;\n};"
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

    problems.sort(key=lambda x: x["id"])

    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(problems, f, ensure_ascii=False, indent=2)

    print(f"\n✅ 批次6完成！新增 {added} 道，当前总计 {len(problems)} 道")
    print(f"题目已按ID排序")

if __name__ == "__main__":
    main()
