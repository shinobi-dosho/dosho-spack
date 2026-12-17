# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Wsclean(CMakePackage):
    """Fast imager for radio interferometers, with chgcentre to change a phase centre."""

    homepage = "https://wsclean.readthedocs.io/"
    git = "https://gitlab.com/aroffringa/wsclean.git"

    license("GPL-3.0-only")

    version("3.6", commit="5fdad9bf23c25c62924a87bd65d9717ac230dd2b", submodules=True)

    variant("mpi", default=False, description="Install wsclean-mp, to use many nodes")

    # CMake would download these.
    libraries = {
        "xtensor": "ae52796961d03e7a3d754d72713be5098ce467b9",
        "xtl": "d11fb6b5f4c417025124ed2c62175284846a1914",
    }
    for library, commit in libraries.items():
        resource(
            name=library,
            git=f"https://github.com/xtensor-stack/{library}.git",
            commit=commit,
            placement=library,
        )

    # GCC 15 does not build WSClean without this. Newer versions of ducc0 have it.
    patch("ducc0.patch")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.13:", type="build")

    # It needs the `system` library of Boost, which 1.89 removed.
    depends_on("boost@:1.88 +date_time+filesystem+program_options+system")
    depends_on("casacore@3.6:")
    depends_on("cfitsio")
    depends_on("everybeam@0.7")
    depends_on("fftw@3 ~mpi precision=double,float")  # wsclean-mp does not need it
    depends_on("gsl")
    # It uses solutions and beams of facets in more than one thread.
    depends_on("hdf5+cxx+threadsafe~mpi")
    depends_on("idg@1.2")
    depends_on("mpi", when="+mpi")
    # It does not start with another kind of OpenBLAS, or without the variable below.
    depends_on("openblas threads=pthreads")
    depends_on("python@3", type=("build", "link", "run"))

    depends_on("casacore-data", type="run")
    depends_on("py-numpy", type="run")  # for -python-deconvolution

    def patch(self):
        # Radler, a part of WSClean, has its own CMake run, which needs these too.
        filter_file(
            "-DPORTABLE=${PORTABLE}",
            "-DPORTABLE=${PORTABLE}"
            " -DFETCHCONTENT_SOURCE_DIR_XTENSOR=${FETCHCONTENT_SOURCE_DIR_XTENSOR}"
            " -DFETCHCONTENT_SOURCE_DIR_XTL=${FETCHCONTENT_SOURCE_DIR_XTL}",
            "CMakeLists.txt",
            string=True,
        )

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            # Some headers use this one, but do not include it.
            flags.append("-include cstdint")
        return (flags, None, None)

    def cmake_args(self):
        args = [
            self.define("BLA_VENDOR", "OpenBLAS"),
            # Otherwise it uses any MPI that it finds.
            self.define("CMAKE_DISABLE_FIND_PACKAGE_MPI", self.spec.satisfies("~mpi")),
            self.define("GIT_SUBMODULE", False),  # Spack has fetched them
            self.define("PORTABLE", True),  # Spack adds the flags for the target
        ]
        for library in self.libraries:
            source = join_path(self.stage.source_path, library)
            args.append(self.define(f"FETCHCONTENT_SOURCE_DIR_{library.upper()}", source))
        return args

    @run_after("install")
    def use_casacore_data(self):
        # casacore reads this file after the user's own ~/.casarc.
        data = self.spec["casacore-data"].prefix.share.data
        mkdirp(self.prefix.share.wsclean)
        with open(join_path(self.prefix.share.wsclean, ".aipsrc"), "w", encoding="utf-8") as file:
            file.write(f"measures.directory: {data}\n")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("AIPSPATH", self.prefix.share.wsclean)
        env.set("OPENBLAS_NUM_THREADS", "1")
