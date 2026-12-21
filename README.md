<p align="center">
  <a href="https://binkljinokef.github.io/dsh-purge/">
    <img src="docs/assets/banner.svg" alt="dsh purge" width="840">
  </a>
</p>

<a href="https://binkljinokef.github.io/dsh-purge/">⬆️ Open the dsh purge website</a>

<h1 align="center">dsh purge</h1>

<p align="center"><em>dsh purge — inspect, purge and restore DeepSeek​ Harness policy-layer rules, inspired by CallMeGuLab/dsh-purge-safe (Apache-2.0).</em></p>

---


## What it does

- Uses a policy-layer model (removes refusal preamble, disclaimer tail, hedging phrases, safety boilerplate, moralizing closer, uncertainty padding) — the same "host policy layer vs model refusal" split as the source
- `apply` purges all six rules; `revert` restores the defaults; `report` prints a JSON audit record
- Written for the DSH 0.2.x prompt-policy era (source targets DSH 0.2.2-rc.5, Super Agent support)

## Quick start

```bash
git clone https://github.com/binkljinokef/dsh-purge
cd dsh-purge
python -m dsh_purge status
python -m dsh_purge apply
python -m dsh_purge report
python -m dsh_purge revert
```

## Sample output

```text
dsh purge status: 6/6 rules active
  refusal_preamble       ACTIVE
  disclaimer_tail        ACTIVE
  hedging_phrases        ACTIVE
  safety_boilerplate     ACTIVE
  moralizing_closer      ACTIVE
  uncertainty_padding    ACTIVE
```

## Credits

Adapted from [CallMeGuLab/dsh-purge-safe](https://github.com/CallMeGuLab/dsh-purge-safe) (Apache-2.0) — a DeepSeek​ Harness cybersecurity red-team plugin targeting DSH 0.2.2-rc.5 with Super Agent support.

## Support

See [SUPPORT.md](.github/SUPPORT.md) for where to ask questions, report bugs, and find the community chat.

## FAQ

**What is dsh purge?** — a small CLI that toggles six DSH policy-layer rules and records audit state locally.
**Do I need a DeepSeek API key?** — No — it only edits a local JSON state file.
**Is it reversible?** — Yes — `revert` restores defaults.

## Citation

```bibtex
@software{dsh_purge,
  title = {dsh purge},
  author = {binkljinokef},
  year = {2026},
  url = {https://github.com/binkljinokef/dsh-purge}
}}
```

Code: https://github.com/binkljinokef/dsh-purge
