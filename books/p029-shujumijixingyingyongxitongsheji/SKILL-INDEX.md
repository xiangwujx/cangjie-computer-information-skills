# 马丁·克莱普曼《数据密集型应用系统设计》 · Skill 索引

- 源稿：`马丁·克莱普曼《数据密集型应用系统设计》SY.md`
- 卡片数：8

| # | Skill | 名称 | 何时用 |
|---|---|---|---|
| 1 | `cangjie-three-dimensions-rum` | 可靠、可扩展、可维护：三把尺 | 系统好坏，先按这三面各打一次分。 |
| 2 | `cangjie-log-vs-page` | 存储引擎：追加日志还是原地改页 | 写快读慢，或读快写慢，路不同。 |
| 3 | `cangjie-replication-partition` | 复制与分区：两个正交维度 | 一份数据放多处，与一份数据切多片，是两件事。 |
| 4 | `cangjie-clocks-not-truth` | 时钟不是真相 | 机器上的时间会漂、会跳、会说谎。 |
| 5 | `cangjie-consensus` | 共识：没有全序就靠协议 | 多节点要对同一序列达成一致，必须付通信代价。 |
| 6 | `cangjie-batch-stream-unify` | 批与流：同一件事的两种时间尺度 | 批是有界的流，流是无界的批。 |
| 7 | `cangjie-derivative-data` | 衍生数据：从记录到派生 | 原始事件是真相，其余都是可重建的派生。 |
| 8 | `cangjie-unbundling` | 解绑：数据库不再是一个整体 | 把存储、查询、索引拆开，各取所长。 |
