# Comparing structured data options

A practical guide to describing, checking and exchanging structured data: JSON Schema, Pydantic, dataclasses, Zod, serde, Go structs, R packages, SQL, research metadata, and structured outputs from LLMs. It is written for researchers, data scientists, data engineers and software engineers.

The guide is a [Quarto](https://quarto.org) website. Start at [`index.qmd`](index.qmd), or preview it locally:

```bash
quarto preview
```

Code samples live in [`examples`](examples) and are included in the pages from there. To rerun them all and rebuild the comparison table:

```bash
./examples/run_all.sh
```

Pushing to `main` publishes the site through GitHub Pages. This needs **Settings → Pages → Source** set to **GitHub Actions** once.
