# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAstlib(PythonPackage):
    """Astronomical coordinates, images and plots."""

    homepage = "https://astlib.readthedocs.io/"
    pypi = "astlib/astlib-0.13.3.tar.gz"

    license("LGPL-2.1-or-later")

    version("0.13.3", sha256="408e99ec5cb54279a77c23a6a463299bf3f1502acb8803a70ccaf3dafefefb69")

    depends_on("c", type="build")
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-astropy@6.1:")
        depends_on("py-matplotlib@3.8.4:")
        depends_on("py-numpy@2:")
        depends_on("py-scipy@1.13:")
