---
title: "快速开始：安装与注册"
date: 2026-11-08
summary: "从环境准备到第一个插件命令"
---
## 环境准备

需要 Process Simulate 2402、本机 PS SDK、.NET Framework 4.8 与 Visual Studio / MSBuild。插件实际输出为 x64；CATIA、JT 解码器、WebView2 和 Python 按使用的功能准备。其他 PS 版本尚未全面验证。

## 构建与部署




1. 克隆仓库，打开解决方案或主项目，并还原 `packages.config` 中的 NuGet 依赖。

   ```powershell
   git clone https://github.com/ShuiYinMaster/PDPS_TxTools.git
   cd PDPS_TxTools
   ```

2. 将 `ProcessSimulateDllDir` 配置为本机 PS 的 `eMPower` SDK 目录，检查 CATIA COM 引用及 JT 解码器依赖。
3. 使用 `Release / AnyCPU` 构建。**AnyCPU 是配置名称，主插件实际目标为 x64。** 当前工程默认直接输出到 G 盘安装目录，建议先构建到独立目录。

   在 VS Developer PowerShell 中运行，按本机路径修改 `$psSdk`：

   ```powershell
   $psSdk = 'G:\Program Files\Tecnomatix_2402\eMPower'
   $buildOut = Join-Path (Get-Location) 'artifacts\release'
   MSBuild.exe TxTools.csproj /t:Build /p:Configuration=Release "/p:ProcessSimulateDllDir=$psSdk" "/p:OutputPath=$buildOut/" "/p:OutDir=$buildOut/"
   ```

4. 将主 DLL、依赖及资源部署到 `<Tecnomatix 安装目录>\eMPower\DotNetCommands\TxTools\`。保留构建生成的相对目录结构。
5. 运行 `eMPower\CommandReg.exe`，Assembly 选择 `TxTools.dll`，勾选需要的 `TxButtonCommand` 类和 **Process Simulate** 产品，选择或创建注册 XML，然后点击 **Register**。
6. 启动或重启 PS，通过 **Customize** 把已注册命令加入工具栏。

卸载命令时，在 CommandReg 中选择同一注册 XML，点击 **Unregister**。完整构建回归入口见 [配方与启动验证说明](https://github.com/ShuiYinMaster/PDPS_TxTools/blob/main/Agent/maintenance/recipe-controls-tests/README.md)。


## 第一次使用

1. 在 PS 中打开目标工程，选择当前任务所需对象。
2. 打开已注册的插件，阅读对应[插件文档](/plugins/)中的前置条件和参数说明。
3. 从小范围对象开始执行，检查日志、失败明细和输出。
4. 核对结果后保存工程；撤销与恢复方式见[专门说明](/guides/undo-safety/)。

## 常见问题

| 现象 | 优先检查 |
|---|---|
| 工具栏没有命令 | DLL 目录、CommandReg 的产品 / 类 / XML，注册后重启 PS |
| 构建缺少 SDK 或 COM | 本机 ProcessSimulateDllDir、CATIA 类型库与 JT 解码器 |
| TxAgent 界面不可用 | WebView2 运行时和完整资源目录 |
| 路径规划跳过操作 | 是否已准备干涉集、操作是否绑定机器人 |
