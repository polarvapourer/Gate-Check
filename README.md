# Gate check

A small demonstration of what happens when a safety check breaks. It runs a pretend guard in seven states, then looks on disk to see whether a forbidden file was written, with the gate set to fail open and to fail closed.

## Download

Download [Gate-Check.exe](https://github.com/polarvapourer/Gate-Check/releases/download/v1.0.0/Gate-Check.exe) for Windows, or visit the [latest release](https://github.com/polarvapourer/Gate-Check/releases/latest). It does not need Python.

## Run from source

You need Python 3.10 or newer. There is nothing to install and no settings file is needed.

    python main.py
    python -m unittest -v

## Limits

The guard is a stand-in written for this demonstration. No AI agent or real coding tool is tested.

## Background

Inspired by Xiao (2026), "When the Gate Fails", arXiv:2612.16477, a preprint. This is an independent toy and does not reproduce the paper's method or results.

## References

Xiao, X. (2026). When the gate fails: Failure semantics and the limits of pre-tool mediation in AI agents. arXiv. Available at: [When the gate fails: Failure semantics and the limits of pre-tool mediation in AI agents Paper](https://arxiv.org/abs/2612.16477v1).

## License

MIT, see the [LICENSE](https://github.com/polarvapourer/Gate-Check/blob/main/LICENSE).
