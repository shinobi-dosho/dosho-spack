# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRargPythonPatterns(PythonPackage):
    """Design patterns for Python, for use with dask and xarray."""

    homepage = "https://github.com/ratt-ru/rarg-python-patterns"
    pypi = "rarg-python-patterns/rarg_python_patterns-0.0.5.tar.gz"

    license("BSD-3-Clause")

    version("0.0.5", sha256="3b488b547969a8527cfe1b740759ed3cf1c2aa3c9a716f8526360f3914b0fc94")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-hatchling", type="build")

    def patch(self):
        # The package uses uv_build, which needs Rust. It has only Python code, so
        # hatchling installs the same files.
        filter_file(r"^requires = .*", 'requires = ["hatchling"]', "pyproject.toml")
        filter_file(r"^build-backend = .*", 'build-backend = "hatchling.build"', "pyproject.toml")
