# Rebuild the README replays

The two animations use real inputs, with a custom display and editorial pacing. They do not show the native interface or measure latency.

- **Practice** replays the [first skill trial](../../evals/first-turn.json) and its two follow-ups from the [English transcript](../../README.md). The first response is trimmed to the exercise. Chinese prompts and coaching are translations. The first question stays in English.
- **Audit** runs [demo.py](../../demo.py) in both languages, extracts the reported lecture gaps, ZIP paths and presentation timing from standard output, and typesets them with a short caption for each stage.

Use Node.js 18.3+, Python 3.9+ on the `python` command, FFmpeg with PNG and GIF support, and fonts for English and Simplified Chinese. The published files used Arial, Consolas and Windows CJK fallback fonts. Other fonts can change line widths. The renderer is the only extra build dependency.

From the repository root, in PowerShell, install it in the ignored scratch directory and run the script. This overwrites the four generated GIFs under `docs/`. To rebuild just the two audit replays, pass `--audit-only` to the renderer.

```powershell
npm install --prefix .work/art-check --no-save --ignore-scripts --package-lock=false @resvg/resvg-js@2.6.2
$env:NODE_PATH = (Resolve-Path -LiteralPath '.work/art-check/node_modules').Path
node tools/replays/render.cjs
```

For the alternative text and the same examples in plain text, see the [English guide](../../README.md) or [中文说明](../../README.zh-CN.md).
