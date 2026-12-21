<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/">
    <img src="docs/assets/banner.svg" alt="dsh purge" width="840">
  </a>
</p>

<a href="https://binkljinokef.github.io/dsh-purge/">⬆️ Open the dsh purge website</a>

<h1 align="center">dsh purge</h1>

<p align="center"><em>dsh purge — inspect, purge and restore DeepSeek​ Harness policy-layer rules, inspired by CallMeGuLab/dsh-purge-safe (Apache-2.0).</em></p>

---

> 一条命令，把 DeepSeek Harness 系统提示里的六层“安全壳”拆干净。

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
