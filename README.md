<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/"><img src="docs/assets/banner.svg" alt="dsh purge" width="100%"></a>
</p>

<p align="center"><a href="https://binkljinokef.github.io/dsh-purge/"><b>⬆ 使用文档 · Docs</b></a></p>

<div align="center">

# dsh-purge — DeepSeek​​ Harness 提示词与配置管理插件

**73 条宿主补丁 · 逐层状态自检 · 左侧栏整页设置 · 一键回滚**

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![keyword](https://img.shields.io/badge/keyword-dsh--purge-7c3aed?style=flat-square)](https://github.com/binkljinokef/dsh-purge)

</div>

---

> 关键词：dsh purge · dsh-purge

## 简介

dsh-purge 是给 DeepSeek​​ Harness 用的**本地提示词与配置管理插件**：73 条宿主补丁、逐层状态自检、左侧栏整页设置面板；带 `bin/`、`lib/`、`presets/`、`packages/` 与 `locale/` 多语言，支持一键回滚。

## 亮点

- 73 条宿主补丁 + 逐层状态自检
- 左侧栏整页设置面板
- presets/ 预设库 · packages/ 包
- 一键回滚 · 多语言 locale/

## 快速开始

```bash
git clone https://github.com/binkljinokef/dsh-purge
cd dsh-purge
npm install
npm test
```

## 目录

| 路径 | 作用 |
|---|---|
| `client.js · lib/` | 插件主体 |
| `bin/` | 可执行入口 |
| `presets/` | 预设 |
| `packages/` | 内部包 |
| `locale/` | 多语言 |

## 常见问题

**dsh purge 是什么？**

DeepSeek​​ Harness 的本地提示词与配置管理插件：补丁、自检、设置面板与一键回滚。

**怎么测？**

`npm test` 跑单元与契约测试。


## 许可

MIT，见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。
