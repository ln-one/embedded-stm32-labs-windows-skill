# Embedded STM32 Labs Windows Skill

这个仓库是给 Windows 下 Codex/AI 使用的《智能嵌入式系统设计》STM32 实验技能包。

目标是让同学尽量不用 GUI、少烧录、少手工改代码：AI 负责读实验要求、写工程、命令行编译烧录、串口测试、生成操作指南和报告草稿；同学只需要看板子现象并反馈。

## 安装到 Codex

把 `embedded-stm32-labs-windows` 文件夹复制到 Windows 用户目录：

```powershell
$HOME\.codex\skills\
```

最终路径应类似：

```text
C:\Users\你的用户名\.codex\skills\embedded-stm32-labs-windows\SKILL.md
```

然后对 Codex 说：

```text
用 embedded-stm32-labs-windows 帮我完成实验五，走 Windows 命令行，不要 GUI，尽量少烧录。
```

## 包含内容

- `SKILL.md`：Codex 使用规则和工作流
- `references/board-facts.md`：STM32F103ZCT6 实验板资源和引脚
- `references/lab-map.md`：实验 1 到 8 快速任务地图
- `references/guide-kb/`：实验指导书 Markdown 切片和任务清单
- `assets/guides/`：实验指导书 PDF
- `scripts/windows_env_check.ps1`：Windows 工具链/串口/板卡检查
- `scripts/serial_tool.py`：串口文本和 HEX 数据发送工具

## Windows 环境检查

在仓库根目录运行：

```powershell
.\embedded-stm32-labs-windows\scripts\windows_env_check.ps1
```

常用工具链：

- ARM GNU Toolchain
- OpenOCD
- Make 或 mingw32-make
- Python 3 + pyserial
- CMSIS-DAP / DAP-Link

## 使用方式

典型请求：

```text
用 embedded-stm32-labs-windows 完成实验五 DMA，帮我新建工程、编译、烧录和测试。
```

Codex 会优先：

1. 查实验指导书任务清单
2. 复用已有 STM32 工程模板
3. 生成单工程多模式程序，减少重复烧录
4. 用 Windows 命令行编译和烧录
5. 引导用户观察板子和串口现象
6. 生成中文操作指南、实现说明和实验报告草稿

