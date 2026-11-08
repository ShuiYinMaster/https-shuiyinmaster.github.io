---
title: "TxTools 项目介绍"
date: 2026-11-08
summary: "面向 Siemens Tecnomatix Process Simulate 的工程插件集"
---
## 为日常工程流程准备的工具

TxTools 基于 `Tecnomatix.Engineering` SDK，围绕机器人焊接仿真与离线编程提供 23 个模块。单项工具可以独立使用；TxAgent 和工程配方用于组合查询、批量操作与交付步骤。

![TxTools 功能地图](/images/feature-map.svg)

## 从任务选择入口

| 任务 | 工具入口 |
|---|---|
| 生成进出枪点、过渡点与焊接路径 | [AutoPath](/plugins/autopathplanner/) |
| 检查可达性、限位与静态干涉 | [RobotReachabilityChecker](/plugins/robotreachabilitychecker/) |
| 更新、分配、镜像或归组焊点 | [焊点分配](/plugins/weldspotallocator/) · [焊点归组](/plugins/weldspotgrouper/) |
| 沿曲线建模与生成围栏 | [LineToSolid](/plugins/linetosolid/) · [AutoFance](/plugins/autofance/) |
| CATIA、Excel 与跨环境交付 | [ExportGun](/plugins/exportgun/) · [CrossEnvIO](/plugins/crossenvio/) |
| 查询场景与复用工程操作 | [TxAgent](/plugins/txagent/) · [MCP 桥接](/plugins/mcpbridge/) |

## 环境与使用方式

主插件面向 **PS 2402 / .NET Framework 4.8 / x64**，其他 PS 版本尚未全面验证。主项目使用 C# 8.0，PS 脚本与运行时代码片段保持 C# 7.3 兼容。CATIA、JT 解码器与 AI 模型按所用功能另行配置。

先[安装并注册命令](/guides/getting-started/)，再准备工程对象与参数、执行工具，最后核对日志和结果。自动生成的路径仍需在实际工程中复核。

## AI 与配方

TxAgent 在 PS 进程内查询和操作场景，将验证过的 C# / Python 操作保存为带参数的 Markdown 配方。McpBridge 为外部 MCP 客户端提供到指定 PS 实例的桥接；实际 SDK 调用仍由目标实例封送到宿主 UI 主线程执行。

## 开源与反馈

项目使用 MIT 许可证。查看[项目源码](https://github.com/ShuiYinMaster/PDPS_TxTools)、[提交问题](https://github.com/ShuiYinMaster/PDPS_TxTools/issues)，或阅读[开发笔记](/posts/)。
