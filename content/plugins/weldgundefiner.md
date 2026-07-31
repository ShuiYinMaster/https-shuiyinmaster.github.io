---
title: "WeldGunDefiner"
date: 2026-06-21
version: "1.6"
summary: "RPRR 滑块曲柄焊枪定义向导"
repo: "https://github.com/ShuiYinMaster/TxTools"
tags: ["焊枪", "运动学"]
---

复刻 Process Simulate 自带的焊枪定义向导，针对 RPRR 滑块曲柄机构做了专门处理，
把原本要点十几步的流程压成一个窗口。

## 差异

原生向导对滑块曲柄类焊枪的关节耦合关系要手工填，容易填错方向。
这里改成从几何自动推断，只让人确认结果。
