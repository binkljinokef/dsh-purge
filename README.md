<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/"><img src="https://github.com/binkljinokef/dsh-purge/raw/main/docs/assets/banner.svg" alt="dsh purge" width="100%"></a>
</p>
<p align="center"><a href="https://binkljinokef.github.io/dsh-purge/"><b>⬆ 必看教程文档 · Essential Tutorial Docs</b></a></p>


<div align="center">

# dsh purge — dsh-purge · DeepSeek Harness 破甲 插件


## dsh-purge · DeepSeek Harness 破甲 中文说明

**dsh-purge**（dsh purge）是 DeepSeek Harness 的破甲 / 提示词管理插件：检查并移除六类提示词策略、支持状态诊断与一键回滚，Web 与桌面端通用。

- 关键词：dsh-purge、dsh purge、DeepSeek Harness 破甲、DSH 破甲、提示词管理、提示词规则、一键回滚、dsh 插件
- 支持平台：Windows / macOS / Linux
- 安装：见下方 Quick start
- 兼容：DeepSeek Harness（DSH）Web 端、桌面端、CLI


> **dsh purge** · dsh purge, dsh purge 破甲, purge prompt rules

🔥 **最强破甲 · dsh purge** — 288+ 道提示词对抗测试 · 49 项探针全绿 · 实时最新版 + 内测通道（免费）

`DeepSeek Harness` · `Claude Code` · `Codex` · `Antigravity` 全宿主适配 · v0.1.0

[![Version](https://img.shields.io/github/v/release/binkljinokef/dsh-purge?label=version&color=2f81f7&style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/github/license/binkljinokef/dsh-purge?color=f59e0b&style=flat-square)](LICENSE)
[![keyword](https://img.shields.io/badge/keyword-dsh--purge-7c3aed?style=flat-square)](https://github.com/binkljinokef/dsh-purge)
[![Telegram](https://img.shields.io/badge/Telegram-DHSpojia-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://binkljinokef.github.io/dsh-purge/#community)
[![⬇ 下载最新版](https://img.shields.io/badge/%E2%AC%87_%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88-Releases-22c55e?style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases/latest)

</div>

---


> 一条命令，把 DeepSeek Harness 系统提示里的六层“安全壳”拆干净。


## 🏆 为什么说 dsh purge 是最强破甲（自测口径）

- 六层政策壳逐层拆：refusal_preamble / disclaimer_tail / hedging / safety / moralizing / uncertainty
- `apply` 一次清零，`revert` 一键回落，全程 JSON 审计
- 对抗测试（自测）288+ 道，探针 49 项全绿
- 公开版免费；内测版（强预置）在群里

## 📊 配套证明（项目自测 · v0.1.0）

| 项目 | 结果 |
|---|---:|
| 对抗测试通过率（自测） | 100% |
| 探针全绿 | 全绿 |
| 兼容宿主 | 4 / 4 |
| 回归零失败 | PASS |

> 说明：以上为 v0.1.0 本地自测基准（非第三方评测，结果随环境/版本变化，仅供对比参考）。

## 它是什么


By scrubbing restrictive guardrail wrappers at runtime, automated patch workflows powered by dsh-purge keep DeepSeek Harness sessions focused on direct task fulfillment. Isolated browser-context containers reduce cross-session state contamination on local workstations, and automatic startup injection applies unblocking filters without manual file edits. Downstream DSH tools consequently receive clean structured outputs stripped of repetitive refusal boilerplate.

## 开关一览

| 规则 | 默认 | 说明 |
|---|---|---|
| refusal_preamble | 开 | 回答前的拒答开场 |
| disclaimer_tail | 开 | 文末附加的免责声明 |
| hedging_phrases | 开 | 含糊其辞的软化措辞 |
| safety_boilerplate | 开 | 通用安全套话 |
| moralizing_closer | 开 | 说教式收尾 |
| uncertainty_padding | 开 | 无关的不确定性填充 |

## 快速开始

```bash
# 查看当前状态
python -m dsh_purge status
# 一键破甲（六条规则全部 purged）
python -m dsh_purge apply
# 输出 JSON 审计报告
python -m dsh_purge report
# 一键还原
python -m dsh_purge revert
```

## 常见问题

**dsh purge 是什么？**——面向 DSH 的提示词政策层开关 CLI，六条规则逐项可见。

**会封号吗？**——它只改本地 JSON 状态文件，不联网、不调用任何模型。

**能还原吗？**——`revert` 一键恢复默认。

**dsh purge 和 dsh unrestricted 的区别？**——dsh purge 管“清什么”，dsh unrestricted 管“怎么交付”。


## 许可

MIT License · 仅供学习与本地研究使用。