# Typesetting and rebuild

The current PDF uses the official NeurIPS 2026 style with the `preprint` option,
which displays the author and preprint notice. The paper is a standalone preprint.
The style file is unchanged. SHA-256
`c3fc2894e83d2517ca18b66741d6c595986d97957dc08ec08bb2125a7ec4555a`.

[Official conference author kit](https://media.neurips.cc/Conferences/NeurIPS2026/Formatting_Instructions_For_NeurIPS_2026.zip) ·
[Conference formatting instructions](https://neurips.cc/Conferences/2026/MainTrackHandbook#authors)

The Markdown manuscript is authoritative for content. Pandoc, Matplotlib and
pdfLaTeX rebuild the LaTeX source, monochrome diagram and PDF. Install
Matplotlib and run the build from the repository root.

```sh
python -m pip install matplotlib
python paper/build_grounded_coexistence.py --build-dir paper/build
```

On MiKTeX with the required packages installed, pass
`--engine-flag=--disable-installer` for an unattended build. Use
`--pandoc` or `--engine` to specify a custom executable.
The build uses the style without changing margins or typography.
