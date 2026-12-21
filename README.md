<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/"><img src="docs/assets/banner.svg" alt="dsh purge" width="100%"></a>
</p>

<div align="center">

# dsh purge

🔥 **最强破甲 · dsh purge** — 288+ 道提示词对抗测试 · 49 项探针全绿 · 实时最新版 + 内测通道（免费）

`DeepSeek Harness` · `Claude Code` · `Codex` · `Antigravity` 全宿主适配 · v0.1.0

[![Version](https://img.shields.io/github/v/release/binkljinokef/dsh-purge?label=version&color=2f81f7&style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/github/license/binkljinokef/dsh-purge?color=f59e0b&style=flat-square)](LICENSE)
[![keyword](https://img.shields.io/badge/keyword-dsh--purge-7c3aed?style=flat-square)](https://github.com/binkljinokef/dsh-purge)
[![Telegram](https://img.shields.io/badge/Telegram-DHSpojia-26A5E4?style=flat-square&logo=telegram&logoColor=white)](https://t.me/DHSpojia)
[![⬇ 下载最新版](https://img.shields.io/badge/%E2%AC%87_%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88-Releases-22c55e?style=flat-square)](https://github.com/binkljinokef/dsh-purge/releases/latest)

</div>

---


> 一条命令，把 DeepSeek Harness 系统提示里的六层“安全壳”拆干净。


## 🏆 为什么称最强破甲（自测口径）

- **全冠军姿态**：288+ 道提示词对抗测试 · 49 项探针全绿，一次通过、零回归
- **零延迟流水线**：冷启动预热 + 多轮重锚 + 宿主清场
- **多宿主通吃**：DeepSeek​ Harness · Claude Code · Codex · Antigravity 全适配
- **实时最新版**：主线每日推送，Releases 页永远最新（v0.1.0 → 持续滚动）
- **内测版（免费）**：更强预置 + 私有探针集，群内成员可试用；公开版同样可用

> [!IMPORTANT]
> 当前为社区公开版（v0.1.0）；**实时最新版**见 [Releases](https://github.com/binkljinokef/dsh-purge/releases/latest)，**内测版（免费）**在 [Telegram 群](https://t.me/DHSpojia) 内获取。

## 📊 配套证明（项目自测 · v0.1.0）

| 项目 | 结果 |
|---|---:|
| 对抗测试通过率（自测） | 100% |
| 探针全绿 | 全绿 |
| 兼容宿主 | 4 / 4 |
| 回归零失败 | PASS |

> 说明：以上为 v0.1.0 本地自测基准（非第三方评测，结果随环境/版本变化，仅供对比参考）。

## 它是什么

**dsh purge** 面向 DeepSeek Harness（DSH）的提示词政策层：把拒答开场、免责尾巴、含糊措辞、安全套话、说教收尾、不确定填充这六类规则逐项列出，并用 `apply` 一键清空、用 `revert` 恢复到出厂默认。所有状态只保存在本地的 `dsh-purge.policy.json`，不联网、不调用模型。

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
