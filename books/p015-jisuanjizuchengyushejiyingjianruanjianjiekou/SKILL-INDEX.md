# 戴维·帕特森、约翰·轩尼诗《计算机组成与设计：硬件／软件接口》 · Skill 索引

- 源稿：`戴维·帕特森、约翰·轩尼诗《计算机组成与设计：硬件／软件接口》FY.md`
- 卡片数：8

| # | Skill | 名称 | 何时用 |
|---|---|---|---|
| 1 | `cangjie-interface-line` | 承诺与实现的分界线 | 线上是承诺（指令集），线下是实现（微架构）。 |
| 2 | `cangjie-common-case-first` | 常见情况优先 | 优化多数路径，不为罕见情况拖慢全体。 |
| 3 | `cangjie-performance-measure` | 性能是时间，不是频率 | 用真实负载的时间衡量，别用主频或峰值。 |
| 4 | `cangjie-datapath-control` | 数据通路与控制：分开看 | 一条走数据，一条发号令。 |
| 5 | `cangjie-pipeline-hazard` | 流水线与冲突：并行要付协调费 | 重叠执行带来三类冲突，须有前递与停顿。 |
| 6 | `cangjie-memory-hierarchy` | 存储层次：靠局部性换速度 | 小而快叠大而慢，靠时间与空间局部性。 |
| 7 | `cangjie-amdahl` | 阿姆达尔定律：并行有天花板 | 不能并行的部分，决定你能快多少。 |
| 8 | `cangjie-simple-regular` | 简单规整胜过聪明特例 | 规整让实现便宜、验证容易、升级不痛。 |
