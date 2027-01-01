<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/"><img src="docs/assets/banner.svg" alt="dsh purge" width="100%"></a>
</p>

<p align="center"><a href="https://binkljinokef.github.io/dsh-purge/"><b>⬆ 使用文档 · Docs</b></a></p>

<div align="center">

# dsh-purge — DeepSeek​​ Harness 提示词与配置管理插件

**73 条宿主补丁 · 逐层状态自检 · 左侧栏整页设置 · 一键回滚**

[![version-1.9.12](https://img.shields.io/badge/version-1.9.12-2ea44f?style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases) [![DSH-0.4.0--rc.2](https://img.shields.io/badge/DSH-0.4.0--rc.2-4d6bfe?style=flat-square)](https://github.com/binkljinokef/dsh-purge) [![license-MIT](https://img.shields.io/badge/license-MIT-orange?style=flat-square)](LICENSE)
[![Telegram-DHSpojia](https://img.shields.io/badge/Telegram-DHSpojia-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/DHSpojia) [![Discord-yyexee](https://img.shields.io/badge/Discord-yyexee-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.com) [![docs-online](https://img.shields.io/badge/docs-online-0969da?style=flat-square)](https://binkljinokef.github.io/dsh-purge/) [![%E2%AC%87%20%E4%B8%8B%E8%BD%BD-Releases](https://img.shields.io/badge/%E2%AC%87%20%E4%B8%8B%E8%BD%BD-Releases-22c55e?style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases/latest) [![keyword-dsh--purge](https://img.shields.io/badge/keyword-dsh--purge-7c3aed?style=flat-square)](https://github.com/binkljinokef/dsh-purge)

</div>

---

> 关键词：dsh purge · dsh-purge

## 简介

给 DeepSeek​​ Harness 的本地提示词与配置管理插件：73 条宿主补丁、逐层状态自检、左侧栏整页设置、备份与一键回滚，当前 1.9.12，适配 DSH Desktop 0.4.0-rc.2（兼容 0.4.1-alpha.1 / 0.4.0-rc.1）。仓库带社区市场（market/）、原生面板说明（NATIVE-PANEL.md）、skills/ 与多语言（locale/）、测试（test/）与第三方依赖（vendor/）。

## 核心能力

- 73 条宿主补丁，可逐条开关
- 逐层自检：每层状态一目了然
- 左侧栏整页设置面板（原生面板）
- 备份 + 一键回滚
- 适配 DSH Desktop 0.4.0-rc.2 及邻近版本
- 社区市场 market/ 与多语言 locale/

## 文件介绍

| 文件 / 目录 | 说明 |
|---|---|
| `AGENTS.md` | 协作说明 |
| `CONTRIBUTORS.md` | 贡献者名单 |
| `NATIVE-PANEL.md` | 原生面板说明 |
| `NOTICE.md` | 声明 |
| `bin` | 可执行脚本 |
| `client.js` | 插件入口 |
| `cordis.patch.yml` | 宿主补丁配置 |
| `docs` | 文档 |
| `icon.png` | 图标 |
| `lib` | 核心逻辑 |
| `locale` | 多语言 |
| `market` | 社区市场 |
| `package-lock.json` | 依赖锁 |
| `package.json` | JSON 配置 |
| `packages` | 内部包 |
| `presets` | 预设 |
| `release-notes.md` | 发布说明 |
| `screenshots.json` | 截图配置 |
| `scripts` | 脚本 |
| `skills` | 技能 |
| `test` | 测试 |
| `vendor` | 第三方依赖 |

## 快速开始

```bash
git clone https://github.com/binkljinokef/dsh-purge
cd dsh-purge
npm install
npm test
```

## 常见问题

**dsh purge 是什么？**

DeepSeek​​ Harness 的本地提示词与配置管理插件：补丁、自检、设置面板与一键回滚。

**怎么测？**

`npm test` 跑单元与契约测试。

## 许可

MIT（见 LICENSE），详见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。
