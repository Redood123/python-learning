# 课题组基础科研训练作业

本仓库记录 Python 算法练习和 Food-11 食物图片分类实验，按阶段归档代码、测试结果和 AI 交互记录。[课题组任务说明](https://github.com/STAIR-BUPT/Basic-Research-Training)

| 阶段 | 完成内容 | 查看作业 |
| --- | --- | --- |
| 第一阶段 · Python 基础 | 20 道力扣中等题，每题附 Python 解法、本地用例结果和 AI 对话 | [逐题索引](#python-practice) |
| 第二阶段 · 深度学习基础 | 复现李宏毅 HW03，训练 CNN 识别 11 类食物，并比较随机左右翻转的效果 | [项目说明与复现命令](stage-02-food11/README.md) · [实验报告](stage-02-food11/results.md) · [AI 对话](https://chatgpt.com/share/6b1e8bbb-08a0-83e8-abc0-735d994667f6) |

## 第二阶段 · Food-11 实验结果

两组模型都在 9,866 张图片上训练 8 轮，再用同一批 3,430 张验证图片选择最佳权重。基础模型认对 1,628 张（47.46%），加入随机左右翻转后认对 1,684 张（49.10%）。最终模型为 3,347 张测试图片生成了分类预测。

[查看预测正误示例](stage-02-food11/results/validation-examples.jpg) · [逐类验证结果](stage-02-food11/results/validation.json) · [测试集预测 CSV](stage-02-food11/results/test_predictions.csv) · [模型权重](stage-02-food11/results/best.pt)

<a id="python-practice"></a>

## 第一阶段 · Python 基础

[课程任务](https://github.com/STAIR-BUPT/Basic-Research-Training) · 20 道中等题。测试列记录本地用例通过数，力扣官方评测状态未核验。

| 序号 | 题目 | Python 解答 | 力扣 | 豆包对话 | 本地测试 |
|---:|---|---|---|---|---|
| 01 | [两数相加](problem-01/) | [代码](problem-01/solution.py) | [原题](https://leetcode.cn/problems/add-two-numbers/description/) | [对话](https://www.doubao.com/thread/x2OjSU5OZbiu3264h) | [3/3](problem-01/测试结果.md) |
| 02 | [无重复字符的最长子串](problem-02/) | [代码](problem-02/solution.py) | [原题](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | [对话](https://www.doubao.com/thread/xAgpIzCcciqZ4Z113) | [3/3](problem-02/测试结果.md) |
| 03 | [最长回文子串](problem-03/) | [代码](problem-03/solution.py) | [原题](https://leetcode.cn/problems/longest-palindromic-substring/) | [对话](https://www.doubao.com/thread/xQH8pRQPRtaXko1vI) | [3/3](problem-03/测试结果.md) |
| 04 | [Z 字形变换](problem-04/) | [代码](problem-04/solution.py) | [原题](https://leetcode.cn/problems/zigzag-conversion/) | [对话](https://www.doubao.com/thread/xlG0ujk92GjUyOVxQ) | [3/3](problem-04/测试结果.md) |
| 05 | [整数反转](problem-05/) | [代码](problem-05/solution.py) | [原题](https://leetcode.cn/problems/reverse-integer/) | [对话](https://www.doubao.com/thread/xz2Vq60lDyS4LwFEV) | [4/4](problem-05/测试结果.md) |
| 06 | [字符串转换整数 (atoi)](problem-06/) | [代码](problem-06/solution.py) | [原题](https://leetcode.cn/problems/string-to-integer-atoi/) | [对话](https://www.doubao.com/thread/xEx2eW5R89CxbgW5r) | [4/4](problem-06/测试结果.md) |
| 07 | [盛最多水的容器](problem-07/) | [代码](problem-07/solution.py) | [原题](https://leetcode.cn/problems/container-with-most-water/) | [对话](https://www.doubao.com/thread/x1CBl1xRt0gyIxl6g) | [3/3](problem-07/测试结果.md) |
| 08 | [整数转罗马数字](problem-08/) | [代码](problem-08/solution.py) | [原题](https://leetcode.cn/problems/integer-to-roman/) | [对话](https://www.doubao.com/thread/xAJIlv6zub5FUnXYQ) | [3/3](problem-08/测试结果.md) |
| 09 | [三数之和](problem-09/) | [代码](problem-09/solution.py) | [原题](https://leetcode.cn/problems/3sum/) | [对话](https://www.doubao.com/thread/xBxtevlz79rYw7RnL) | [3/3](problem-09/测试结果.md) |
| 10 | [最接近的三数之和](problem-10/) | [代码](problem-10/solution.py) | [原题](https://leetcode.cn/problems/3sum-closest/) | [对话](https://www.doubao.com/thread/xkUBiVsOUCppyykvp) | [3/3](problem-10/测试结果.md) |
| 11 | [电话号码的字母组合](problem-11/) | [代码](problem-11/solution.py) | [原题](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | [对话](https://www.doubao.com/thread/xINKqOqi4ChMqpRnT) | [3/3](problem-11/测试结果.md) |
| 12 | [四数之和](problem-12/) | [代码](problem-12/solution.py) | [原题](https://leetcode.cn/problems/4sum/) | [对话](https://www.doubao.com/thread/xrYtHsMydSQ8Dl98r) | [3/3](problem-12/测试结果.md) |
| 13 | [删除链表的倒数第 N 个结点](problem-13/) | [代码](problem-13/solution.py) | [原题](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | [对话](https://www.doubao.com/thread/xlA5uko3WUymep62s) | [3/3](problem-13/测试结果.md) |
| 14 | [括号生成](problem-14/) | [代码](problem-14/solution.py) | [原题](https://leetcode.cn/problems/generate-parentheses/) | [对话](https://www.doubao.com/thread/xUDWtYl128jyYO5Vk) | [3/3](problem-14/测试结果.md) |
| 15 | [两两交换链表中的节点](problem-15/) | [代码](problem-15/solution.py) | [原题](https://leetcode.cn/problems/swap-nodes-in-pairs/) | [对话](https://www.doubao.com/thread/xIWQ5bn07BvXJpBfO) | [3/3](problem-15/测试结果.md) |
| 16 | [两数相除](problem-16/) | [代码](problem-16/solution.py) | [原题](https://leetcode.cn/problems/divide-two-integers/) | [对话](https://www.doubao.com/thread/xCZxmrJ95DRjneIs7) | [4/4](problem-16/测试结果.md) |
| 17 | [下一个排列](problem-17/) | [代码](problem-17/solution.py) | [原题](https://leetcode.cn/problems/next-permutation/) | [对话](https://www.doubao.com/thread/xIQTBA130z4PF1MBv) | [3/3](problem-17/测试结果.md) |
| 18 | [搜索旋转排序数组](problem-18/) | [代码](problem-18/solution.py) | [原题](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | [对话](https://www.doubao.com/thread/xJcDMqbNQgEL6aukD) | [3/3](problem-18/测试结果.md) |
| 19 | [在排序数组中查找元素的第一个和最后一个位置](problem-19/) | [代码](problem-19/solution.py) | [原题](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | [对话](https://www.doubao.com/thread/xXZrayWA2rlnrLMRW) | [3/3](problem-19/测试结果.md) |
| 20 | [有效的数独](problem-20/) | [代码](problem-20/solution.py) | [原题](https://leetcode.cn/problems/valid-sudoku/) | [对话](https://www.doubao.com/thread/xyrtd4aP4JyjLegTy) | [4/4](problem-20/测试结果.md) |
