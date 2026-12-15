# dosho-spack -- design conventions

Read this before changing anything structural. This repository has Spack recipes
for tools in [dosho](https://github.com/shinobi-dosho/dosho), for systems where
they cannot run in containers. The mistake it exists to make impossible: a tool
that installs without an error, and then does not run.

Organisation-wide conventions live in
[`shinobi-dosho/.github`](https://github.com/shinobi-dosho/.github/blob/main/AGENTS.md) --
this file states what is specific to `dosho-spack` and wins where the two disagree.

## Core rule

Avoid unnecessary complexity like the plague.

A recipe states what a tool needs to build and run. If a recipe needs more than
that, such as a patch, a comment in it says why.

## Scope

Not here, and where it belongs instead:

- **A recipe that Spack already has**, such as casacore. Use that one, unless it is too
  old for a tool here, or does not work. If it does not work, a comment says why.
- **MeqTrees, and the Tigger GUI.** No tool here needs them, although some list them
  as dependencies. Leave them out of the recipe.
- **Which version of a tool Dosho uses**, and how to run it: `images.yaml` and
  `dosho spack` in dosho.
- **The configuration of a site**, such as its compiler, target or build cache: the
  deployment that uses these recipes.
- **CubiCal, DDFacet, killMS, ragavi, RFInder, CASA and the old simms.** CubiCal is
  archived, and the old simms deprecated. DDFacet and killMS belong in a container.
  ragavi and RFInder have to support newer packages first. CASA has no source that
  Spack can build.

## Layout

```
spack-repo-index.yaml    # tells Spack where the recipes are, if it clones this
spack_repo/dosho/
  repo.yaml              # the namespace, and the version of Spack's package API
  packages/<name>/package.py
tests/test_recipes.py    # solves each tool with the configuration in the README
```

The path has to be `spack_repo/<namespace>`, and directories use underscores:
`py_quartical` is the package `py-quartical`.

The tests read the README: the table of tools, and the configuration. Change the table
when you change the version of a tool.

## Recipes

- **They need only Spack's own packages and each other**, so that they work at any site.
- **They are complete.** Each optional feature of a tool is a variant. Leave one out only
  if it cannot work, and say why.
- **Fix the source.** Use the archive on PyPI and the checksum that PyPI gives for it.
  For code that has no release, use a full commit hash and the version
  `<last release>.<date of the commit>`. Never use a branch.
- **Check each dependency in the source.** Python packages often list what they do
  not import, or import what they do not list. If a recipe differs from the
  package's own list, a comment says so.
- **Build the tool and run it** on real data before you commit. CI solves the
  recipes, but doesn't build them. See `CONTRIBUTING.md`.
- **Take the license from the source**, not from memory.
- **Temporary data goes in `.work-cache/`**, which git ignores. Clean up afterwards.

## What is left out of the starter-pack

This repository follows the
[starter-pack](https://github.com/shinobi-dosho/starter-pack). It has no Python
package, so these parts are left out on purpose:

- `src/`, the command line and `publish.yml`: nothing goes to PyPI. Spack clones
  this repository.
- `docs/` and Read the Docs: there is no API to document. The README is the
  documentation.
- `pip-audit`: there are no runtime dependencies in `uv.lock`, only the tools that
  check the recipes.
- The tests on three versions of Python: Spack chooses the Python of each tool.

## Attribution

Commits made with an assistant's help end with `Assisted-by: <LLM> <MODEL>`, e.g.
`Assisted-by: Claude Opus 5`. It replaces any default `Co-authored-by:` trailer for
the assistant. Pull request descriptions carry no trailer, badge or "Generated with"
line. The organisation's `AGENTS.md` explains why.

## Reviewing changes: check the tree, not just the diff

A claim that something "doesn't exist" or "is unused" should be verified against the
actual tree, and here also against the tree of Spack, whose recipes these ones use.
