# 戴密斯·哈萨比斯等《AlphaGo论文》 · Skill 索引

- 源稿：`戴密斯·哈萨比斯等《AlphaGo论文》SY.md`
- 卡片数：8

| # | Skill | 名称 | 何时用 |
|---|---|---|---|
| 1 | `cangjie-combination-not-single` | 贡献是组合，不是单点 | 每个组件都不新，接起来才新。 |
| 2 | `cangjie-two-dimensions-reduction` | 两条降维：缩宽度、缩深度 | 策略网络砍掉不可能的分支，价值网络砍掉太深的搜索。 |
| 3 | `cangjie-sl-then-rl` | 先模仿，再求胜 | 监督学人类怎么走，强化学怎么赢。 |
| 4 | `cangjie-self-play` | 自我对弈：把数据生产变成闭环 | 自己跟自己下，数据不必等人喂。 |
| 5 | `cangjie-mcts-combine` | 搜索把两个网络接起来 | 网络给先验与估值，搜索把两者折进树里。 |
| 6 | `cangjie-ablation` | 消融：每个组件值多少 | 拿掉一个，看掉多少分。 |
| 7 | `cangjie-six-pages-not-full` | 六页不等于全文 | 正文六页，实现细节全在 Methods 与 Extended Data。 |
| 8 | `cangjie-generality-overreach` | 专用成绩不等于通用智能 | 赢一盘棋，不证明通用推理。 |
