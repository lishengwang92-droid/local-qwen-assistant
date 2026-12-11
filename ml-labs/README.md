# 机器学习实战工作台
面向环境、水务和能碳的数据分析练习。这里把公开课程整理成学习路线，再用原创、可复跑的合成数据案例验证每个方法。不抄课程 Notebook，不把演示分数当作论文或真实账单结果。

## 跑起来
在仓库根目录执行（已用 Python 3.12 验证）：
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
OMP_NUM_THREADS=1 python -m ml_workbench
OMP_NUM_THREADS=1 python -m unittest discover -s tests -v
```
想交互运行：`python -m pip install -r requirements-notebooks.txt` 后从仓库根目录启动 `python -m jupyterlab`。Notebook 和命令行共用同一份实验代码。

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
- **真实项目接入**：在新分支由原始发布源取数，记录 DOI、许可、时区、单位、范围及排除规则。此仓库不含未发表论文、原始数据、私钥、个人信息或已有项目代码。

[资料与许可](notes/SOURCES.md) · [科研与数据项目验收清单](notes/VALIDATION_CHECKLIST.md)

## 秋招学习路线

[秋招算法学习路线](notes/AUTUMN_RECRUITMENT.md) 把上游的机器学习、统计、时间序列和面试模块接到我们的三项实验。上游按需下载，不影响本项目的安装和测试。
