# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDucc0(PythonPackage):
    """Fourier and spherical harmonic transforms, and gridding for interferometers."""

    homepage = "https://gitlab.mpcdf.mpg.de/mtr/ducc"
    pypi = "ducc0/ducc0-0.42.0.tar.gz"

    license("GPL-2.0-or-later")

    version("0.42.0", sha256="4e11c59b53a43355b053aebb2a62ee16eebeed026575f7d216cf09d437ce52ef")

    depends_on("cxx", type="build")

    with default_args(type="build"):
        depends_on("cmake@3.30.3:")
        depends_on("ninja")
        depends_on("py-nanobind@2.12:2")
        depends_on("py-pybind11@2.13.6:")
        depends_on("py-scikit-build-core@1.0")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("py-numpy@1.17:")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Without this it uses `-march=native`, and not the target of Spack.
        env.set("DUCC0_OPTIMIZATION", "portable-strip")
