# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyArcae(PythonPackage):
    """Read and write casacore tables as Arrow tables, with many threads."""

    homepage = "https://github.com/ratt-ru/arcae"
    git = "https://github.com/ratt-ru/arcae.git"

    license("BSD-3-Clause")

    # The archive on PyPI does not have all files that the build needs.
    version("0.5.4", commit="ff117d4ae4816914a475e2d9997f4502190cecd9")

    variant("applications", default=True, description="Install the arcae command")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    with default_args(type="build"):
        depends_on("cmake@3.26.1:")
        depends_on("ninja")
        depends_on("pkgconfig")
        depends_on("py-cython@3.2:")
        depends_on("py-scikit-build-core")

    depends_on("abseil-cpp")
    depends_on("casacore-arcae@3.8.1")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-numpy@2:")
        with when("+applications"):
            depends_on("py-click")
            depends_on("py-rich")
    depends_on("py-pyarrow@23.0.1", type=("build", "link", "run"))

    def patch(self):
        # Use the libraries of Spack instead of downloading them.
        filter_file("include(SetupVCPKG)", "", "CMakeLists.txt", string=True)

    def config_settings(self, spec, prefix):
        return {"cmake.define.BUILD_TESTING": "OFF"}
