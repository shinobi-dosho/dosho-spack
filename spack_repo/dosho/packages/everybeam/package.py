# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Everybeam(CMakePackage):
    """Beam models of radio telescopes, such as MeerKAT, SKA, LOFAR and the VLA."""

    homepage = "https://everybeam.readthedocs.io/"
    git = "https://git.astron.nl/RD/EveryBeam.git"

    license("GPL-3.0-or-later")

    # WSClean 3.6 does not allow 0.8 or later.
    version("0.7.4", commit="1ee7cb5fd59d22015408dc0fcd50ccdfe36390be", submodules=True)

    variant("lwa", default=False, description="Include the beam of OVRO-LWA")

    # CMake would download these.
    libraries = {
        "ska_sdp_func": "a8be062f2f2f2bd83fb04cbbb9a7fe63ed5fbe2f",  # 1.2.2
        "xtensor": "ae52796961d03e7a3d754d72713be5098ce467b9",
        "xtensor-blas": "66ab0fa7cd53d0b914f89d4d451576a9240ea457",  # 0.20.0
        "xtensor-fftw": "e6be85a376624da10629b6525c81759e02020308",
        "xtl": "d11fb6b5f4c417025124ed2c62175284846a1914",
    }
    for library, commit in libraries.items():
        if library == "ska_sdp_func":
            source = "https://gitlab.com/ska-telescope/sdp/ska-sdp-func.git"
        else:
            source = f"https://github.com/xtensor-stack/{library}.git"
        resource(name=library, git=source, commit=commit, placement=library)

    # The LOBES beams of LOFAR are left out. They are 12 GB, in files that change
    # without a version.
    resource(
        name="lwa",
        when="+lwa",
        url="https://users.astron.nl/dijkema/software/ci_data/EveryBeam/LWA_OVRO.h5",
        sha256="c480f34f13155eee68d0d29b9a9681990bff0563dbfc951e5dcfcf527e886219",
        expand=False,
        placement="lwa",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.15:", type="build")

    # WSClean does not use the Python package, so that is not included.
    depends_on("boost+date_time")
    depends_on("casacore@3.6:")
    depends_on("cfitsio")
    depends_on("fftw@3 precision=float")
    depends_on("hdf5+cxx")
    depends_on("openblas")

    def patch(self):
        # CMake does this after its own download. It makes the library a part of
        # EveryBeam.
        filter_file(
            "add_library(${PROJECT_NAME} $",
            "add_library(${PROJECT_NAME} OBJECT $",
            "ska_sdp_func/CMakeLists.txt",
            string=True,
        )

    def cmake_args(self):
        args = [
            self.define("BLA_VENDOR", "OpenBLAS"),
            # Without this, it looks for its data in an active conda environment.
            self.define("EVERYBEAM_DATADIR", self.prefix.share.everybeam),
            self.define("GIT_SUBMODULE", False),  # Spack has fetched them
            self.define("PORTABLE", True),  # Spack adds the flags for the target
            self.define("WGET_EXECUTABLE", "wget"),  # required, but not used
        ]
        for library in self.libraries:
            source = join_path(self.stage.source_path, library)
            args.append(self.define(f"FETCHCONTENT_SOURCE_DIR_{library.upper()}", source))
        return args

    @run_after("install", when="+lwa")
    def install_lwa(self):
        install_tree("lwa", self.prefix.share.everybeam.lwa)
