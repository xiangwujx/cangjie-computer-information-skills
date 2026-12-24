# 安德鲁·塔嫩鲍姆、马尔滕·范·斯蒂恩《分布式系统：原理与范式》 · Skill 索引

- 源稿：`安德鲁·塔嫩鲍姆、马尔滕·范·斯蒂恩《分布式系统：原理与范式》FY.md`
- 卡片数：8

| # | Skill | 名称 | 何时用 |
|---|---|---|---|
| 1 | `cangjie-partial-failure` | 部分失败是常态，不是意外 | 单机上坏就是全坏，分布式里坏一部分。 |
| 2 | `cangjie-dead-slow-broken` | 死、慢、路断：三者分不清 | 所有超时、重试、幂等，都是对这句不确定的应对。 |
| 3 | `cangjie-logical-clock-causal` | 无全局时钟，只能谈因果序 | 先后靠消息，不靠各自的表。 |
| 4 | `cangjie-idempotent-retry` | 幂等：重试的前提 | 同一请求做两次，结果与做一次相同。 |
| 5 | `cangjie-quorum-replication` | 复制与法定数：多数说了才算 | 写要过半数，读也要过半数，才不打架。 |
| 6 | `cangjie-consistency-tradeoff` | 一致性、可用性、延迟、可扩展：四者拉扯 | 四者不可同时全取，须点名牺牲哪一个。 |
| 7 | `cangjie-transparency-limit` | 透明性有限：别假装是一台机器 | 追求「看起来像一台」会掩盖真实代价。 |
| 8 | `cangjie-delivered-vs-agreed` | 送到与算数：网络与分布式的分界 | 一个问能不能送到，一个问双方看到的是不是同一件事。 |
