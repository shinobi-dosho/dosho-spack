# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class CasacoreArcae(CMakePackage):
    """The casacore that arcae has inside it. Use `casacore` for anything else.

    arcae needs changes to casacore, so that many threads can read a table. Its
    own build downloads and builds casacore like this: static, and with hidden
    symbols, so that python-casacore can be in the same process.
    """

    homepage = "https://github.com/ratt-ru/arcae"
    url = "https://github.com/casacore/casacore/archive/refs/tags/v3.8.1.tar.gz"

    license("LGPL-2.0-or-later")

    version("3.8.1", sha256="c8e0f9dfd52fc17c27c91548c222bed0a5874b75989fcaf002f83826db83b446")

    patch(
        "https://raw.githubusercontent.com/ratt-ru/arcae/0.5.4/vcpkg/overlay-ports/casacore/001-casacore-cmake.patch",
        sha256="06e4ca9bea80ea5763444386e6ff5f9149603020075187dc7945952785fbb62e",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    depends_on("bison@3:", type="build")
    depends_on("flex", type="build")

    depends_on("blas")
    depends_on("cfitsio")
    depends_on("gsl")
    depends_on("lapack")
    depends_on("libdeflate")
    depends_on("wcslib+cfitsio")
    depends_on("zlib-api")

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            flags += ["-fvisibility-inlines-hidden", "-fno-gnu-unique"]
        return (flags, None, None)

    def cmake_args(self):
        return [
            self.define("BUILD_FFTW3", False),
            self.define("BUILD_PYTHON3", False),
            self.define("BUILD_TESTING", False),
            self.define("CMAKE_CXX_STANDARD", 20),
            self.define("CMAKE_CXX_VISIBILITY_PRESET", "hidden"),
            self.define("CMAKE_C_VISIBILITY_PRESET", "hidden"),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
            self.define("ENABLE_SHARED", False),
            self.define("PORTABLE", True),  # Spack adds the flags for the target
            self.define("USE_PCH", False),
            self.define("USE_READLINE", False),
        ]
