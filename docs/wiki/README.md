# MbesBeacon 完整使用说明（Wiki）

> 这里是 **完整文档**，覆盖 MbesBeacon 的全部功能与边界情况。
> 软件内置的「⑩ 使用帮助」只保留常用功能的速查说明，详细内容请看本目录。
>
> **在线版本**：<https://github.com/dixinkala/MbesBeacon-Minecraft-Bedrock-Server/wiki>
> 本目录是 Wiki 的**源文件**：改这里，然后用 `python tools/sync_wiki.py` 发布
> （页面名与文件名一致，`README.md` 对应 `Home`；脚本会自动转换链接并生成侧边栏）。

**English documentation: [English](English.md)**

## 目录

| 章节 | 内容 |
|---|---|
| [01 安装与更新](01-install-update.md) | 系统要求、Windows/Linux 平台差异、首次向导、版本选择、完整性校验、服务器更新、软件更新、删除服务器 |
| [02 服务器配置](02-config.md) | `server.properties` 常用项、高级模式、校验规则、配置历史回滚、多实例并行 |
| [03 控制台与命令](03-console-commands.md) | 启停、实时日志、搜索/导出、命令补全与历史、危险命令、常用指令 |
| [04 玩家与权限](04-players-permissions.md) | 在线玩家、权限级别、踢出/封禁/解封、白名单、黑名单、IP 封禁 |
| [05 世界管理](05-worlds.md) | 世界列表、切换、重命名/复制/删除、存档导入导出 |
| [06 备份与恢复](06-backups.md) | 手动/自动备份、恢复与回滚、保留策略、备份位置与命名 |
| [07 包管理](07-packs.md) | 资源包/行为包、启用/禁用、导入（含覆盖）、删除、体积限制、LeviLamina 加载器与 mods |
| [08 监控与计划任务](08-monitor-scheduler.md) | 性能指标、审计日志、定时重启/备份/公告、补执行机制 |
| [09 联机与网络](09-network.md) | 局域网联机、远程管理、公网联机（UPnP / 内置 playit、frp）、端口与防火墙 |
| [10 托盘、主题与多语言](10-tray-ui-i18n.md) | 系统托盘、实例切换器、10 套主题、快捷键、中英切换 |
| [11 安全与数据目录](11-security-data.md) | 认证与校验机制、签名策略、数据存放位置、备份迁移、日志位置 |
| [12 常见问题](12-faq.md) | 启动、联机、配置、更新、多服务器、常见报错 |

## 与软件内置帮助的关系

- **内置帮助**（界面「⑩ 使用帮助」）：常用功能的速查，几屏内看得完
- **本 Wiki**：完整说明，包含参数含义、边界条件、失败处理与排错

## 其他文档

- [README](../README.md) · [README_EN](../README_EN.md)
- [安全政策](../SECURITY.md) · [贡献指南](../CONTRIBUTING.md) · [行为准则](../CODE_OF_CONDUCT.md)
- [许可证](../LICENSE)（MIT）

## 适用范围

- Windows 10/11（主目标平台）
- Ubuntu 20.04+（服务端管理可用；托盘在无桌面环境时自动降级）
- 服务端版本：Minecraft Bedrock Dedicated Server 任意版本
