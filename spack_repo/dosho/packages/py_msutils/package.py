# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMsutils(PythonPackage):
    """Inspect, edit and convert Measurement Sets."""

    homepage = "https://github.com/shinobi-dosho/msutils"
    pypi = "msutils/msutils-3.1.0.tar.gz"

    license("Apache-2.0")

    version("3.1.0", sha256="2948a0aee8ea06035054f2146d77a184404094362eac637a92a70445c21578ff")

    # The extras `exact-native` and `reconstruction` are left out. They need
    # arcae 0.5.4 exactly, and ska-sdp-spack has 0.5.5 and newer.
    variant("average", default=True, description="Average in time and frequency")
    variant("convert", default=True, description="Convert to MSv4")
    variant("msv4", default=True, description="Read MSv4 and QuartiCal gains")
    variant("plots", default=True, description="Plot flag statistics")
    variant("xarray_ms", default=True, description="Read an MSv2 as MSv4")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-casacore")
        depends_on("py-click@8:")
        depends_on("py-numpy")
        depends_on("py-codex-africanus@0.4:", when="+average")
        depends_on("py-matplotlib", when="+plots")
        depends_on("py-xarray-ms@0.5:", when="+xarray_ms")
        with when("+msv4"):
            depends_on("py-xarray@2025:")
            depends_on("py-zarr@3.1:")
        with when("+convert"):
            depends_on("py-ipython")  # for toolviper, which does not declare it
            depends_on("py-xradio@1.2: +casacore")
