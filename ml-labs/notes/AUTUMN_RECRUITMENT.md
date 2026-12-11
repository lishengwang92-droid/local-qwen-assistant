# 秋招算法学习路线

[Autumn-Recruit Algo Notes（上游仓库）](https://github.com/Akun-python/autumn-recruitment) 由 Akun-python 和贡献者维护。本仓库把它固定为独立的 Git 子模块，当前版本是 [`0481b672011c`](https://github.com/Akun-python/autumn-recruitment/commit/0481b672011c8dc7a09317ad19fdb36fddc80853)。上游 [MIT 许可证和版权归属](https://github.com/Akun-python/autumn-recruitment/blob/0481b672011c8dc7a09317ad19fdb36fddc80853/LICENSE) 不变。子模块默认不下载，不影响我们自己的实验运行。

从 Local ML Workbench **仓库根目录**按需下载：

```bash
git submodule update --init --depth 1 ml-labs/references/autumn-recruitment
```

## 优先顺序

| 上游阅读 | 回到我们的练习做什么 |
| --- | --- |
| [机器学习](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/02-%E6%9C%BA%E5%99%A8%E5%AD%A6%E4%B9%A0)、[统计学](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/23-%E7%BB%9F%E8%AE%A1%E5%AD%A6) | 做 [01 不平衡二分类](../notebooks/01_classification.ipynb)。用精确率和召回率解释为什么在验证集选阈值，不能用测试集挑阈值。 |
| [数学基础](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/00-%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80)、[机器学习](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/02-%E6%9C%BA%E5%99%A8%E5%AD%A6%E4%B9%A0) | 做 [02 跨站点回归](../notebooks/02_station_holdout.ipynb)。解释随机拆行和留测站为什么可能给出不同结论，并同时报告样本与测站等权误差。 |
| [时间序列](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/11-%E6%97%B6%E9%97%B4%E5%BA%8F%E5%88%97)、[数据分析](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/18-%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90) | 做 [03 负荷与光伏自用](../notebooks/03_pv_load.ipynb)。先核对时间切分、月电量守恒和自用上限，再比电费节省误差。 |
| [八股与工程](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/05-%E5%85%AB%E8%82%A1%E4%B8%8E%E5%B7%A5%E7%A8%8B)、[面试复盘](https://github.com/Akun-python/autumn-recruitment/tree/0481b672011c8dc7a09317ad19fdb36fddc80853/06-%E9%9D%A2%E8%AF%95%E5%A4%8D%E7%9B%98) | 把一个实验讲成 90 秒：问题、基线、验证、结论和局限。只写自己实际跑过的结果。 |

上游课程用于阅读和练习。它不加入本项目的安装依赖和自动测试；运行第三方 Notebook 前先读它的环境要求。
