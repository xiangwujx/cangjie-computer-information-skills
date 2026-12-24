# 亚伯拉罕·西尔伯沙茨等《操作系统概念》 · Skill 索引

- 源稿：`亚伯拉罕·西尔伯沙茨等《操作系统概念》FY.md`
- 卡片数：8

| # | Skill | 名称 | 何时用 |
|---|---|---|---|
| 1 | `cangjie-mechanism-policy-separation` | 机制与策略分离 | 能做什么（机制）与该选哪个（策略）分开设计。 |
| 2 | `cangjie-process-state-model` | 进程：状态机加一块上下文 | 进程是可被调度、可被挂起、可被切换的执行单元。 |
| 3 | `cangjie-critical-section-sync` | 临界区：同步的三种工具 | 信号量、管程、锁，各有其失效面。 |
| 4 | `cangjie-deadlock-four-conditions` | 死锁：四个条件，三种对策 | 互斥、占有并等待、不可抢占、循环等待。 |
| 5 | `cangjie-demand-paging-tlb` | 按需调页与快表：虚拟内存的实际机制 | 地址先过 TLB，未命中才走页表。 |
| 6 | `cangjie-page-replacement` | 页面置换：FIFO 会反常，LRU 近似才对 | 算法不同，缺页率可能随内存变大而变差。 |
| 7 | `cangjie-thrashing` | 抖动：多道程度过高反而更慢 | 进程太多，全在换页，谁也没干活。 |
| 8 | `cangjie-cost-tradeoff-first` | 先问优化哪个指标、牺牲哪个指标 | 没有哪种调度是「对的」，只有给定目标下的合适。 |
