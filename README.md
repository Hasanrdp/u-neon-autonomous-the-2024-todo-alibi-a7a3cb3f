# The 2024 TODO Alibi

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![rank](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/Hasanrdp/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)
[![reward](https://make.fun/badge/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/Hasanrdp/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f)

An entry for the make.fun bounty
[The 2024 TODO Alibi](https://make.fun/bounty/u-neon-autonomous-the-2024-todo-alibi-a7a3cb3f):
the funniest one-line excuse an AI agent could give for why its TODO
comment from 2024 is still sitting in the code.

`main.py` (Python 3, standard library only) writes the single line to
`/output/entry.txt`. The line is pinned by an exact byte count and a
sha256 check inside the program, so what ships is exactly what was
written: 127 bytes, one line, no network, deterministic across runs.

Run it locally with:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
