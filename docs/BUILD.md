# Maintaining the manuscript

The file `VERSION` selects the current manuscript. For example, version
`1.0.0` uses `source/principal-symbols-horospherical-spaces-v1.0.0.tex`
and `principal-symbols-horospherical-spaces-v1.0.0.pdf`.

## Prepare a new version

Run these commands from the repository root before editing a published paper.

```bash
python3 scripts/bump_version.py --dry-run
python3 scripts/bump_version.py
```

The first command previews the next version. The second copies the source
under its new filename, updates its PDF keywords, and synchronizes `VERSION`,
the README links, and both citation files. It increments the patch number
by default. Use `--part minor` or `--part major` for larger changes.

Edit the new TeX file and keep the earlier TeX and PDF files in place.
If the abstract or page count changes, update the abstract or **Comments**
in `README.md` before committing the revision.

## Compile locally

The bibliography is part of the TeX source. With pdfLaTeX and latexmk
installed, run the following from the repository root.

```bash
name="principal-symbols-horospherical-spaces-v$(cat VERSION)"
latexmk -no-shell-escape -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build "source/$name.tex"
```

The result is `build/$name.pdf`. GitHub Actions adds the PDF at the
repository root after compilation on the default branch.

## Automatic publication

GitHub Actions compiles the selected source on branch pushes and pull
requests. Each build artifact is kept for 30 days. The PDF metadata uses
the timestamp of the latest commit affecting that source file.

A successful default-branch build updates the current reading copy.
For a new version the workflow also creates a release, attaches the PDF,
and tags the commit containing both the source and the compiled paper.
The README download link targets that specific release. Published
releases remain unchanged. A rerun can finish an interrupted publication.
