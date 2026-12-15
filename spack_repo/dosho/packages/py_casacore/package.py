# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCasacore(PythonPackage):
    """Python bindings for casacore, with its tables of measures data."""

    homepage = "https://casacore.github.io/python-casacore/"
    pypi = "python-casacore/python_casacore-3.8.1.tar.gz"

    license("LGPL-3.0-or-later")

    version("3.8.1", sha256="757763cbf5bcb8e98b6809308de107bcb9b41982779b17f163ef20ca0ec18322")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    with default_args(type="build"):
        depends_on("casacore-data")
        depends_on("cmake@3.15:")
        depends_on("ninja")
        depends_on("py-scikit-build-core@0.8:")
        depends_on("py-setuptools-scm")

    depends_on("boost+python")
    depends_on("casacore+python")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-numpy")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # The package puts this directory next to its code, and uses it unless the
        # user sets AIPSPATH.
        env.set("CASACORE_DATA", self.spec["casacore-data"].prefix.share.data)

    def config_settings(self, spec, prefix):
        return {"cmake.define.CMAKE_INSTALL_RPATH_USE_LINK_PATH": "ON"}
