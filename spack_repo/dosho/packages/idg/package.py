# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Idg(CMakePackage):
    """Image Domain Gridding: a gridder that corrects for beams and other effects.

    The recipe in Spack builds for the CPU of the machine that it runs on, so the
    result can fail on other nodes. It also downloads code during the build.
    """

    homepage = "https://idg.readthedocs.io/"
    git = "https://git.astron.nl/RD/idg.git"

    license("GPL-3.0-or-later")

    version("1.2.0", commit="ccf8951283c12547326800adae99440c70177449", submodules=True)

    # CMake would download these. A typing error makes it use the latest xsimd, so
    # this is the version that it should use.
    libraries = {
        "xsimd": "1577b02d549cca52aa5e943c16f2600950480289",  # 8.1.0
        "xtensor": "214d812aa43e5f897c5c0db6ef83c38a2bdc81a2",  # 0.24.2
        "xtl": "e697c91e2a3ac571d120d2b093fb3b250d060a7d",  # 0.7.4
    }
    for library, commit in libraries.items():
        resource(
            name=library,
            git=f"https://github.com/xtensor-stack/{library}.git",
            commit=commit,
            placement=library,
        )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.11:3", type="build")  # xtl does not work with CMake 4

    # It can use CUDA too, but this recipe was not tested with that.
    depends_on("fftw@3 precision=float")
    depends_on("openblas")

    def cmake_args(self):
        args = [
            self.define("BLA_VENDOR", "OpenBLAS"),
            self.define("GIT_SUBMODULE", False),  # Spack has fetched them
            self.define("PORTABLE", True),  # Spack adds the flags for the target
        ]
        for library in self.libraries:
            source = join_path(self.stage.source_path, library)
            args.append(self.define(f"FETCHCONTENT_SOURCE_DIR_{library.upper()}", source))
        return args
