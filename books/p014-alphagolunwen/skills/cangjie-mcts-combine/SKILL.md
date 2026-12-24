---
name: cangjie-mcts-combine
description: |
  当组合学习与搜索时使用：三步——用策略网络给先验引导展开、用价值网络给叶子估值、按访问计数把两者合成选点、最后不只靠单一网络直接决策；判据是「先验引导一句＋估值替叶一句＋戒单网直决一句」。不适用于单步决策任务。英文触发：search folds priors and values.
source_book: 戴密斯·哈萨比斯等《AlphaGo论文》
source_chapter: 六、搜索
tags: [alphago, concept, mcts, cangjie]
related_skills: [cangjie-two-dimensions-reduction, cangjie-combination-not-single]
---

# 搜索把两个网络接起来

## R — 原著锚点 / 转述

解析稿据表1与结构说明指出：结构含 APV-MCTS（异步策略价值蒙特卡洛树搜索）；术语含 PUCT、先验 P、走子策略、混合 λ；MCTS 把两个网络接起来（表1、结构说明、阅读方法）。

— 以上为解析稿对应章节的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

网络给方向，搜索给分量。

## A1 — 原著中的应用

解析稿明列 APV-MCTS 与混合机制（表1）。

## A2 — 触发场景

做决策系统；做搜索设计；做课程讲义；做论文写作。

## E — 可执行步骤

1. 先验引导
2. 估值替叶
3. 合成选点
4. 判一句：先验与估值如何加权

**预期产出**：先验引导＋估值替代＋单网警戒。

**判停条件**：当为单步决策时停止树搜索，按直接评估。

## B — 边界

★搜索会纠网络的错★。

### 使用纪律

- R 段已标锚点。
- 须给先验。
- 须给估值。

## 相关 Skills

- `cangjie-two-dimensions-reduction`
- `cangjie-combination-not-single`

## 审计信息

- **V1 来源定位**：解析稿 六、搜索；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、编号步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著论证、解析稿评价与当代工程迁移应用。
- **底本**：戴密斯·哈萨比斯等《AlphaGo论文》（解析稿：戴密斯·哈萨比斯等《AlphaGo论文》SY.md）
- **蒸馏日期**：2026-12-24
