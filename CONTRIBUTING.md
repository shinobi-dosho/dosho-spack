# Contributing to dosho-spack

Thanks for your interest in contributing! This repository has Spack recipes for the
tools in [dosho](https://github.com/shinobi-dosho/dosho). Most useful right now are
reports from systems where you use them.

Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Scope and philosophy

Our core philosophy: **avoid unnecessary complexity like the plague**.

A recipe belongs here if Dosho has the tool, or the tool needs it, and Spack has no
recipe for it that works. Everything else is out of scope, however
useful.

See **[`AGENTS.md`](AGENTS.md)** for the rules for recipes, and for what is left out on
purpose. Read it before changing anything structural.

## Ways to contribute

- **Report bugs** via [issues](https://github.com/shinobi-dosho/dosho-spack/issues). Say
  which tool, which system and compiler, and give the configuration of your Spack.
  Security issues go to [`SECURITY.md`](SECURITY.md), never to a public issue.
- **Update a tool**, or fix its recipe.
- **Add a tool** — open an issue to discuss it first.

## Development setup

The project uses [uv](https://docs.astral.sh/uv/) for the tools that check the recipes:

```bash
git clone https://github.com/shinobi-dosho/dosho-spack.git
cd dosho-spack
uv sync --group dev
uv run ruff check .

# enable the repo's pre-commit hook (once per clone)
git config core.hooksPath .githooks
```

Git will not let a repository turn on an executable hook by itself, which is why the
last step is manual; skip it and you simply get no hook. It runs `ruff` on staged
Python files, and checks that `uv.lock` matches `pyproject.toml`.
`git commit --no-verify` bypasses it.

## Testing

### Solve all tools

With Spack 1.2 on your `PATH`, and compilers for C, C++ and Fortran:

```bash
uv run pytest -v
```

The tests use the configuration in the README. They check that Spack finds a solution
with the right version of each tool, with its default features and with all of them.
Without Spack they are skipped.

### Build and run the tool

CI doesn't build anything, and Spack doesn't check that a Python package has all it
needs. If you change a recipe, build each tool that uses it, and run it on real data.
Say in the pull request what you ran, and what came out.

Solve with `spack concretize --fresh`. Otherwise Spack prefers what you have installed,
and the users of the recipe can get other versions than you tested.

## Code style

- **Lint must be clean**: `uv run ruff check .` and `uv run ruff format --check .`
  should report no errors. `pyproject.toml` states all rules.
- Match the other recipes.

## Pull requests

1. Branch off `main` and keep PRs **small and focused** — one logical change per
   PR is much easier to review.
2. Build and run the tools that you changed, as above.
3. Push and open a PR against `main`. Reference any related issue
   (e.g. "Closes #12").
4. **CI must be green.** The `Lint` and `Recipes` jobs are the merge gate.

### Commit messages

Write clear, descriptive commit messages explaining *why* a change is made. No
formal convention (Conventional Commits, sign-off/DCO, or CLA) is required.

Provenance for an assistant-assisted commit goes in a commit trailer and never
in the PR description — see [*Attribution*](https://github.com/shinobi-dosho/.github/blob/main/AGENTS.md#attribution-commit-trailers-yes-pr-trailers-no).

## Versioning and releases

The project follows [Semantic Versioning](https://semver.org/). **Contributors
don't cut releases** — that's a maintainer task. The maintainer changes the version in
`pyproject.toml`, `uv.lock` and `CITATION.cff`, and publishes a GitHub Release. Nothing
is uploaded: Spack can use the tag of the release.

## License

By contributing, you agree that your contributions are licensed under the
project's [Apache License 2.0](LICENSE).

You are responsible for ensuring that you have the right to submit your
contribution under this licence, including any necessary employer or
third-party permissions. Do not submit confidential, proprietary, or
otherwise restricted material that you are not authorised to release.
The project's open-source terms apply irrespective of contributors'
employment or institutional affiliations. See [NOTICE](NOTICE).
