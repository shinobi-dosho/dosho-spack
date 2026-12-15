# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCacheout(PythonPackage):
    """A caching library for Python."""

    homepage = "https://cacheout.readthedocs.io/"
    pypi = "cacheout/cacheout-0.17.0.tar.gz"

    license("MIT")

    version("0.17.0", sha256="38e6ead5828e718e8451029fe9b6c0c6f9ca351cf321c73f8e06b60e4af27ad1")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
