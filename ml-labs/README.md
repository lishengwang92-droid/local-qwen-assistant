# 机器学习实战工作台
面向环境、水务和能碳的数据分析练习。这里把公开课程整理成学习路线，再用原创、可复跑的合成数据案例验证每个方法。不抄课程 Notebook，不把演示分数当作论文或真实账单结果。

## 跑起来
**先试一个不需要安装依赖的实验**（在 Git 仓库根目录执行）：

```bash
python3 ml-labs/foundations_labs.py all
```

要运行完整 ML 实验和测试，从 Git 仓库根目录进入 `ml-labs`（已用 Python 3.12 验证）：
```bash
cd ml-labs
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
OMP_NUM_THREADS=1 python -m ml_workbench
OMP_NUM_THREADS=1 python -m unittest discover -s tests -v
```
想交互运行：`python -m pip install -r requirements-notebooks.txt` 后仍在 `ml-labs` 目录启动 `python -m jupyterlab`。Notebook 和命令行共用同一份实验代码。

## 三个原创案例

| 顺序 | 案例 | 必做的对照 | 学到什么 |
| --- | --- | --- | --- |
| 01 | 不平衡二分类 | 先验概率 vs 逻辑回归；验证集选阈值 | imputation、Pipeline、AP、precision/recall，测试集只用一次 |
| 02 | 新站点的回归 | 固定模型，比较随机拆行与按站留出；训练中位数对照 | 分组泄漏、站点等权与记录等权 |
| 03 | 月电量约束下的逐时负荷和光伏自用 | 同一月电量、天气、光伏和电价，比简单模板和提升树 | 时间留出、可解释基线、物理约束、最终决策指标 |

已验输出见 [notes/verified_run.txt](notes/verified_run.txt)。演示里，随机森林按行抽样时误差较低，但按站点留出后站点等权误差超过训练中位数；提升树的小时负荷 MAE 较低，却没有给出最准确的光伏自用率或模拟节省。这两个反例都是合成演示，不是对真实流域或建筑的经验结论。

## 学习路线与练习
- **第 1 步**：先跑 01，解释为什么 AP 的朴素基线等于测试集阳性比例。只在验证集改阈值并说明实际漏报、误报代价。
- **第 2 步**：跑 02，把 split 和评分单位写在模型表前。练习：加入区域字段后按整区域留出，不得让同站进入训练与测试。
- **第 3 步**：跑 03，先检查逐月能量守恒和光伏自用的物理上限，再报告自用率及账单节省误差。只用月账单做回顾性重建，不能宣传为事前预测。
- **真实项目接入**：在独立的非公开工作目录处理，不放到这个公开仓库的任何分支。另行记录数据来源、许可、时区、单位和排除规则；公开课程只保留合成数据和公开材料的引用。

[资料与许可](notes/SOURCES.md) · [科研与数据项目验收清单](notes/VALIDATION_CHECKLIST.md)

## 原创中文教材

从[六课路线](course/COURSE.md)开始：数据与统计、回归、分类阈值、跨站点验证、负荷与光伏、项目复盘。每课有自己编写的虚构案例和练习，与上面的实验配套。新增 SQL、空间验证、概率校准、时序、能碳数据、文档检索等十二节进阶课，以及[六个可运行实验](ADVANCED_LABS.md)。外部课程仅列于资料地图，不是本仓库的内容或运行依赖。

[八节专题](course/COURSE.md#专题从模型原理到可靠发布)包括优化、神经网络、卷积、注意力、推荐、异常检测、推理时延和发布检查；配套[五个纯 Python 实验](FOUNDATIONS_LABS.md)。
