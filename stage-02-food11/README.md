# HW03 · Food-11 食物图片分类

本项目复现李宏毅机器学习 2022 春季课程的 HW03。任务是训练一个卷积神经网络，将食物照片分到 11 个类别中。

| 原作业要求 | 本次复现 | 实验结果 |
| --- | --- | --- |
| [李宏毅 HW03 官方讲义（PDF）](course-materials/HW03.pdf) | [模型与复现步骤](#模型) | [实验报告](results.md) · [预测示例](results/validation-examples.jpg) |

讲义来自李宏毅《机器学习》2022 春季课程官方仓库。[官方讲义原件](https://github.com/virginiakm1988/ML2022-Spring/blob/main/HW03/HW03.pdf) · [官方作业 Notebook](https://github.com/virginiakm1988/ML2022-Spring/blob/main/HW03/HW03.ipynb)

## 数据来源

- [Food-11 数据集介绍与类别顺序](https://www.epfl.ch/labs/mmspg/downloads/food-image-datasets/)
- [课程数据包](https://www.dropbox.com/s/6l2vcvxl54b0b6w/food11.zip?dl=1)

## 数据

使用课程发布的 Food-11 数据包。解压后将 `--data` 指向含以下三个子目录的 `food11` 文件夹。

| 目录 | 图片数 | 用途 |
| --- | ---: | --- |
| `training` | 9,866 | 从文件名读取类别编号，计算交叉熵并更新模型参数 |
| `validation` | 3,430 | 根据真实标签计算准确率，选择表现最好的训练轮次 |
| `test` | 3,347 | 为每张无公开标签的图片生成一个类别编号 |

## 模型

三组卷积、归一化、ReLU 和最大池化从 64×64 RGB 图片中提取特征，最后的全连接层输出 11 个类别分数。训练使用交叉熵和 Adam，预测取分数最大的类别。数据加载时在内存中缓存缩放后的像素，后续训练轮次可以复用。

## 复现与结果

本次在 Windows 上使用 Python 3.12.16、PyTorch 2.15.0+cpu 和 torchvision 0.29.2+cpu。
在项目目录运行以下命令。示例设定数据已经解压到 `./data/food11`。

```powershell
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
python train.py --data ./data/food11 --output ./runs/smoke --device cpu --smoke --batch-size 16
python train.py --data ./data/food11 --output ./runs/baseline --device cpu --epochs 8 --image-size 64 --batch-size 64 --threads 6 --seed 42
python train.py --data ./data/food11 --output ./runs/flip --device cpu --epochs 8 --image-size 64 --batch-size 64 --threads 6 --seed 42 --augment
python evaluate.py --data ./data/food11 --checkpoint ./runs/flip/best.pt --output ./runs/evaluation
```

基线最佳验证准确率为 **47.46%**。训练时加入随机左右翻转后，最佳验证准确率为 **49.10%**。测试集共生成 **3,347** 条预测。

- [测试结果和实验分析](results.md)
- [最佳模型权重](results/best.pt)
- [测试集预测](results/test_predictions.csv)

![验证集中预测正确和预测错误的例子](results/validation-examples.jpg)

## AI 辅助记录

使用 ChatGPT Codex 辅助理解数据和模型流程、搭建代码、排查环境并执行实验。[项目 AI 交互对话](https://chatgpt.com/share/6b1e8bbb-08a0-83e8-abc0-735d994667f6)
