---
name: cangjie-patcher
description: |
  当把序列喂给 Transformer 时使用：三步——把连续点切成固定长度块作基本单元、按块建模以降低序列长度、保留块内与块间两种结构信息、最后不逐点输入硬套长序列注意力；判据是「分块单元一句＋两种结构保留一句＋戒逐点硬套一句」。不适用于极短序列。英文触发：patch it into tokens.
source_book: 时序基础模型方向解析（TimesFM·Chronos等）
source_chapter: 一、技术前史·表示
tags: [tsfm, method, tokenization, cangjie]
related_skills: [cangjie-shared-vocabulary-problem, cangjie-dlinear-challenge]
---

# 分块化：把序列切成 token

## R — 原著锚点 / 转述

解析稿据合规说明指出：解析对象含其前置争论（DLinear、PatchTST）；PatchTST 一系以分块（patch）方式处理序列（合规说明、1.1）。

— 以上为解析稿对应章节的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

块是最小可共享单位。

## A1 — 原著中的应用

解析稿明列 PatchTST 为前置工作（合规说明）。

## A2 — 触发场景

做序列建模；做表示设计；做课程讲义；做论文写作。

## E — 可执行步骤

1. 定块长
2. 按块建模
3. 留块内外结构
4. 判一句：块长取多少合适

**预期产出**：分块单元＋结构保留＋逐点警戒。

**判停条件**：当序列极短时停止分块，按逐点建模。

## B — 边界

★块是序列的字节★。

### 使用纪律

- R 段已标锚点。
- 须定块长。
- 须留结构。

## 相关 Skills

- `cangjie-shared-vocabulary-problem`
- `cangjie-dlinear-challenge`

## 审计信息

- **V1 来源定位**：解析稿 一、技术前史·表示；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、编号步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著论证、解析稿评价与当代工程迁移应用。
- **底本**：时序基础模型方向解析（TimesFM·Chronos等）（解析稿：时序基础模型方向解析（TimesFM·Chronos等）.md）
- **蒸馏日期**：2026-12-24
