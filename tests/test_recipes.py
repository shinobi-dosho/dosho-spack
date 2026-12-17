"""Solve the tools with Spack, with the configuration that the README gives.

This needs `spack` on PATH, and compilers. It does not build anything.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).parents[1]
PACKAGES = ROOT / "spack_repo/dosho/packages"
README = (ROOT / "README.md").read_text(encoding="utf-8")
TOOLS = re.findall(r"^\| \w+ \| `([\w-]+)` \| ([\w.]+) \|$", README, re.MULTILINE)
RECIPES = sorted(path.parent.name.replace("_", "-") for path in PACKAGES.glob("*/package.py"))

needs_spack = pytest.mark.skipif(shutil.which("spack") is None, reason="Spack is not on PATH")


def _spack(environment: Path, *args: str) -> None:
    variables = {**os.environ, "SPACK_DISABLE_LOCAL_CONFIG": "1"}
    subprocess.run(["spack", "-e", str(environment), *args], env=variables, check=True)


def _with_all_variants(name: str) -> str:
    recipe = (PACKAGES / name.replace("-", "_") / "package.py").read_text(encoding="utf-8")
    return name + "".join(f"+{variant}" for variant in re.findall(r'variant\("(\w+)"', recipe))


@pytest.fixture
def environment(tmp_path):
    """Return a function that makes an environment with the README's configuration."""

    def make(*specs: str) -> Path:
        [block] = re.findall(r"```yaml\n(.*?)```", README, re.DOTALL)
        config = yaml.safe_load(block)
        # Use the recipes of this checkout, and not those on GitHub.
        config["repos"]["dosho"] = str(PACKAGES.parent)
        config |= {"specs": [*specs], "view": False, "concretizer": {"unify": True}}
        # Spack uses the first repository that has a package, so keep their order.
        text = yaml.safe_dump({"spack": config}, sort_keys=False)
        (tmp_path / "spack.yaml").write_text(text, encoding="utf-8")
        return tmp_path

    return make


def test_the_readme_lists_the_tools():
    assert len(TOOLS) == 5
    assert {name for name, _ in TOOLS} < set(RECIPES)


@needs_spack
def test_recipes_pass_the_spack_audit(environment):
    _spack(environment(), "audit", "packages", *RECIPES)


@needs_spack
@pytest.mark.parametrize("features", ["default", "all"])
@pytest.mark.parametrize(("name", "version"), TOOLS)
def test_a_tool_has_a_solution(environment, name, version, features):
    directory = environment(name if features == "default" else _with_all_variants(name))
    # Without --fresh, the result depends on what is installed.
    _spack(directory, "concretize", "--fresh")

    lock = json.loads((directory / "spack.lock").read_text(encoding="utf-8"))
    tool = lock["concrete_specs"][lock["roots"][0]["hash"]]
    assert (tool["name"], tool["version"]) == (name, version)
