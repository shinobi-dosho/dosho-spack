# Security Policy

## Supported versions

Security fixes are applied to `main` only, which is what Spack uses unless you
choose a tag or a commit.

| Version | Supported |
| ------- | --------- |
| `main`  | :white_check_mark: |
| older   | :x: |

## Reporting a vulnerability

**Please do not report security issues in public GitHub issues.**

Report vulnerabilities privately by email to **sphemakh@gmail.com** (or via
GitHub's [private vulnerability reporting][ghsa] on this repository, if
enabled). Include enough detail to reproduce: the recipe and commit, the
configuration of your Spack, and the impact you observed.

We aim to acknowledge reports within a reasonable time, work with you on a fix,
and credit you in the release notes if you'd like.

A vulnerability in a tool itself belongs with the authors of that tool. Tell us as
well if a recipe here has to move to a fixed version.

[ghsa]: https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability

## Security posture

- **Recipes are code.** Spack runs each `package.py` with the rights of the user,
  also when it only chooses versions. Who can merge here can therefore run code on
  the systems that use this repository. Use a commit that you have reviewed if that
  matters to you.
- **Sources are fixed.** Each recipe has the SHA-256 checksum of its source archive,
  or a full commit hash. A source that changes later does not install.
- **There is no build cache.** Spack builds these packages from source, unless your site
  has a cache of its own.

## Dependency discipline

Spack chooses the dependencies of a tool. Nothing here checks them for known
vulnerabilities. `uv.lock` has only the tools that check the recipes, which are never
installed with a tool.
