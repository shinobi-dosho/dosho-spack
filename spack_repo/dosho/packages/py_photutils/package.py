# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPhotutils(PythonPackage):
    """Find and measure astronomical sources."""

    homepage = "https://photutils.readthedocs.io/"
    pypi = "photutils/photutils-2.3.0.tar.gz"

    license("BSD-3-Clause")

    version("2.3.0", sha256="947527f77794469f960d51e6fd7add2fd531b16f2369d4541b1441eb81b3d9f7")

    depends_on("c", type="build")

    with default_args(type="build"):
        depends_on("py-cython@3.1:3")
        depends_on("py-extension-helpers@1.3:1")
        depends_on("py-numpy@2:")
        depends_on("py-setuptools@77:")
        depends_on("py-setuptools-scm@8:")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-astropy@5.3:")
        depends_on("py-numpy@1.25:")
        depends_on("py-scipy@1.11.1:")
