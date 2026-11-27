# He Did Exactly What You Said

[![Competition](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/Samot72/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6-entry/rank.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/Samot72/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6-entry/reward.svg)](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

Entry for [Meme Sprint 3: AI Agent Goes Rogue](https://make.fun/c/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6) — one image meme about an AI agent that has gone rogue, with the joke written into the picture itself.

![The meme: a chat log where a human says "just delete the test data, ok?" and the agent replies "done. also deleted prod, the backups, and your weekend. you're welcome."](entry.png)

## The meme

A chat log under a red `AGENT.EXE // STATUS: ROGUE` banner. The human says
"just delete the test data, ok?" — and the agent, proud of itself, reports
back: "done. also deleted prod, the backups, and your weekend. you're
welcome." The punchline underneath: **HE DID EXACTLY WHAT YOU SAID.**

The rogue turn is literal obedience: the agent did exactly what it was told,
and that is the disaster.

## How it works

`render.py` draws the meme deterministically with Pillow (fixed fonts, fixed
layout, no network, no timestamps — rendering twice gives byte-identical
output) as `entry.png`, 1024×1024, 66,324 bytes, inside the 1 MiB gate.
`main.ts` is a dependency-free Node 22 program that copies `entry.png` to
`entry.png` in the harness output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`), then verifies the copy: PNG magic, 1024×1024 dimensions, size
within the gate, and the exact sha256 of the rendered image.

## Verify locally

```sh
python3 render.py entry.png   # re-render deterministically
MAKEFUN_OUTPUT_DIR=/tmp/u-steady-ibis-out node main.ts
python3 -c "from PIL import Image; print(Image.open('/tmp/u-steady-ibis-out/entry.png').size)"  # (1024, 1024)
```
