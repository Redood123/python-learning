# 课题组基础科研训练作业

本仓库记录 Python 算法练习和 Food-11 食物图片分类实验，按阶段归档代码、测试结果和 AI 交互记录。[课题组任务说明](https://github.com/STAIR-BUPT/Basic-Research-Training)

| 阶段 | 完成内容 | 查看作业 |
| --- | --- | --- |
| 第一阶段 · Python 基础 | 20 道力扣中等题，每题附 Python 解法、本地用例结果和 AI 对话 | [查看 20 道题及测试记录](stage-01-python/README.md) |
| 第二阶段 · 深度学习基础 | 复现李宏毅 HW03，训练 CNN 识别 11 类食物，并比较随机左右翻转的效果 | [原作业讲义（PDF）](stage-02-food11/course-materials/HW03.pdf) · [项目说明与复现命令](stage-02-food11/README.md) · [实验报告](stage-02-food11/results.md) · [AI 对话](https://chatgpt.com/share/6b1e9203-9a50-83e8-bb8f-085b793cc9cb) |

## 第二阶段 · Food-11 实验结果

两组模型都在 9,866 张图片上训练 8 轮，再用同一批 3,430 张验证图片选择最佳权重。基础模型认对 1,628 张（47.46%），加入随机左右翻转后认对 1,684 张（49.10%）。最终模型为 3,347 张测试图片生成了分类预测。

[查看预测正误示例](stage-02-food11/results/validation-examples.jpg) · [逐类验证结果](stage-02-food11/results/validation.json) · [测试集预测 CSV](stage-02-food11/results/test_predictions.csv) · [模型权重](stage-02-food11/results/best.pt)
