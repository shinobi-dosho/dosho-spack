# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyvo(PythonPackage):
    """Use the services of the Virtual Observatory."""

    homepage = "https://pyvo.readthedocs.io/"
    pypi = "pyvo/pyvo-1.10.0.tar.gz"

    license("BSD-3-Clause")

    version("1.10.0", sha256="6b70048d114b8dc827588e571ba84bebb6e7eb6d5b9121a17cb307ad2fe9081e")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-astropy@5:")
        depends_on("py-requests")
