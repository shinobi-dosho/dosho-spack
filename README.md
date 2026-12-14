# dosho-spack

[Spack](https://spack.io) recipes for radio astronomy tools in
[dosho](https://github.com/shinobi-dosho/dosho) that do not have one elsewhere.
Use them on systems where the tools cannot run in containers.

| Tool | Package | Version |
|---|---|---|
| QuartiCal | `py-quartical` | 0.2.7.20261130 |
| breizorro | `py-breizorro` | 0.2.0 |
| MSUtils | `py-msutils` | 3.1.0 |
| aimfast | `py-aimfast` | 1.4.0 |

The other packages here are dependencies of these four.

WSClean and casacore are not here: they are in
[ska-sdp-spack](https://gitlab.com/ska-telescope/sdp/ska-sdp-spack), which these
recipes need.

## Use

You need Spack 1.2 or newer. Add these repositories to the Spack configuration of
your site:

```yaml
repos:
  dosho:
    git: https://github.com/shinobi-dosho/dosho-spack.git
  ska-sdp-spack: /path/to/ska-sdp-spack
  builtin:
    tag: v2026.10.0
packages:
  all:
    require: target=x86_64_v3
  python:
    require: "@3.11"
```

Make one environment for each tool. They do not fit together in one: QuartiCal
needs dask 2024 and MSUtils needs Zarr 3, for example. `dosho spack build` does
this for you.

### Use packages that the SKA cluster already has

Most of what these tools need is in the ska-sdp-spack environment already. Add its
build cache, and tell Spack to use the packages in its lock file:

```yaml
mirrors:
  ska:
    url: oci://registry.gitlab.com/ska-telescope/sdp/ska-sdp-spack/spack-buildcache
    signed: false
concretizer:
  compiler_mixing: false
  reuse:
    roots: true
    from:
    - type: local
    - type: environment
      path: /path/to/ska-sdp-spack/env/aws/rhel9
```

This is for RHEL 9 with its own GCC 11.5, where it is tested. The packages in the
cache are not signed, so anyone who can write to it can change what you run.

## What is different from the original packages

- **QuartiCal** comes from a commit of its `v0.2.8-dev` branch. Releases 0.2.6 and
  0.2.7 crash if a solve has two or more terms and two or more directions
  ([QuartiCal#435](https://github.com/ratt-ru/QuartiCal/issues/435)). This changes to
  0.2.8 when that is released.
- **Tigger** comes without MeqTrees, and without the `tigger-convert` command, which
  needs MeqTrees. Nothing else here uses either.
- **aimfast** comes without the source finders PyBDSF and Aegean.
- **MSUtils** comes without the extras `exact-native` and `reconstruction`. They need
  a version of arcae that ska-sdp-spack does not have.

Each recipe says why it leaves something out.

## Change a recipe

Use the source archive on PyPI, and the checksum that PyPI gives for it. Build the
tool and run it before you commit: Spack does not check that a Python package has
all it needs.

## License

Apache License 2.0. See [LICENSE](LICENSE). The tools have their own licenses, which
each recipe states.
