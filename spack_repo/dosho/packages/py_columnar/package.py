# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyColumnar(PythonPackage):
    """Print tables in a terminal."""

    homepage = "https://github.com/MaxTaggart/columnar"
    pypi = "columnar/Columnar-1.4.1.tar.gz"

    license("MIT")

    version("1.4.1", sha256="c3cb57273333b2ff9cfaafc86f09307419330c97faa88dcfe23df05e6fbb9c72")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-toolz")
        depends_on("py-wcwidth")
