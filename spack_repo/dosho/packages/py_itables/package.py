# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyItables(PythonPackage):
    """Python dataframes as interactive tables."""

    homepage = "https://mwouts.github.io/itables/"
    pypi = "itables/itables-2.7.1.tar.gz"

    license("MIT")

    version("2.7.1", sha256="67f375e773ddf748da2ec2250fd21a242aaa63835b4ebe816840be01bcfa98e8")

    depends_on("python@3.9:", type=("build", "run"))
    depends_on("py-hatchling", type="build")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # The recipe of Spack fails here: the build hook makes the JavaScript files
        # with npm, and needs more packages. The archive already has those files.
        env.set("HATCH_BUILD_NO_HOOKS", "1")
