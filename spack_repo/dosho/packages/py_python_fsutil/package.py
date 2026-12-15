# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonFsutil(PythonPackage):
    """Functions for files and directories."""

    homepage = "https://github.com/fabiocaccamo/python-fsutil"
    pypi = "python-fsutil/python_fsutil-0.16.1.tar.gz"

    license("MIT")

    version("0.16.1", sha256="4cc78b9a1e64011cb4fdaeba531e457e649a6a9a560424e841426e47f3a153ad")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
