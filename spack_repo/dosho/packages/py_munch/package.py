# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMunch(PythonPackage):
    """Dictionary whose items are also attributes."""

    homepage = "https://github.com/Infinidat/munch"
    pypi = "munch/munch-2.5.0.tar.gz"

    license("MIT")

    # Stimela does not allow 3 or later.
    version("2.5.0", sha256="2d735f6f24d4dba3417fa448cae40c6e896ec1fdab6cdb5e6510999758a4dbd2")

    depends_on("py-pbr@3:", type="build")
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.8:")
        depends_on("py-six")

    def patch(self):
        # It reads its own version with pkg_resources, which setuptools 82 removed.
        filter_file(
            "^import pkg_resources$",
            "from importlib.metadata import version",
            "munch/__init__.py",
        )
        filter_file(
            "pkg_resources.get_distribution('munch').version",
            "version('munch')",
            "munch/__init__.py",
            string=True,
        )
