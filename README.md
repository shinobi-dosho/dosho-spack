# dosho-spack

[Spack](https://spack.io) recipes for the radio astronomy tools in
[dosho](https://github.com/shinobi-dosho/dosho). Use them to install the tools on
systems where they cannot run in containers, such as many clusters.

| Tool | Package | Version |
|---|---|---|
| QuartiCal | `py-quartical` | 0.2.7.20261130 |
| breizorro | `py-breizorro` | 0.2.0 |
| MSUtils | `py-msutils` | 3.1.0 |
| aimfast | `py-aimfast` | 1.4.0 |
| WSClean | `wsclean` | 3.6 |

The other packages here are what these tools need, if Spack does not have it, or has only
a version that is too old or does not work. An example is python-casacore
(`py-casacore`).

## Use

You need Spack 1.2 or newer. Add this to `repos.yaml` in your Spack configuration:

```yaml
repos:
  dosho:
    git: https://github.com/shinobi-dosho/dosho-spack.git
  builtin:
    tag: v2026.10.1
```

Then run `spack repo update`. If you used Spack before, it otherwise keeps the old version
of `builtin`, and some tools have no solution.

`builtin` is Spack's own repository, at the release that these recipes are tested with.
Keep `dosho` before it: Spack takes a package from the first repository that has it. If
you also use a repository of your site, put it first to prefer its packages.

Then make one environment for each tool:

```bash
spack env create --dir quartical
spack -e ./quartical add py-quartical
spack -e ./quartical install
```

The tools do not fit together in one environment: QuartiCal needs dask 2024 and MSUtils
needs dask 2026, for example. `dosho spack build` makes the environments for you.

Activate the environment before you use a tool, as some need the variables that this
sets. WSClean does not start without them:

```bash
spack env activate ./quartical
```

Some features are optional. `spack info py-breizorro` shows them, and for example
`py-breizorro+catalog+gui` turns them on.

### Measures data

casacore needs tables with the orientation of the Earth and the leap seconds. The recipes
install them (`casacore-data`), and the version is their date. If they are more than 180
days old, casacore warns in each run. Until there is a newer version here, you can unpack
[ASTRON's latest tables](https://iers.astron.nl/WSRT_Measures.ztar) yourself, and put
their location in `~/.casarc`:

```
measures.directory: /path/to/tables
```

### GCC 15 and newer

Spack's recipe for casacore does not build with these compilers. Add this to
`packages.yaml` in your Spack configuration:

```
packages:
  casacore:
    require: cflags=-std=gnu17
```

## What is different from the original packages

- **QuartiCal** comes from a commit of its `v0.2.8-dev` branch. Releases 0.2.6 and
  0.2.7 crash if a solve has two or more terms and two or more directions
  ([QuartiCal#435](https://github.com/ratt-ru/QuartiCal/issues/435)). This changes to
  0.2.8 when that is released.
- **Tigger** comes without MeqTrees, and without the `tigger-convert` command, which
  needs MeqTrees. Nothing else here uses either.
- **aimfast** comes without the source finders PyBDSF and Aegean, which have no recipes
  yet.
- **WSClean** comes with EveryBeam and IDG. IDG uses only the CPU. The LOBES beams of
  LOFAR are left out, as they are 12 GB. `wsclean ^everybeam+lwa` adds the beam of
  OVRO-LWA.

Each recipe says why it leaves something out.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to change a recipe and test it.

## Academic attribution

Please acknowledge this project and its contributors when using the work
in research, and cite the associated publications and software release
where applicable. This is a scholarly request, not an additional licence
condition.
Citation information can be found in [CITATION.cff](CITATION.cff).

## License

Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE). The tools have their
own licenses, which each recipe states.
