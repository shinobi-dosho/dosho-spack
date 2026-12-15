# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMsutils(PythonPackage):
    """Inspect, edit and convert Measurement Sets."""

    homepage = "https://github.com/shinobi-dosho/msutils"
    pypi = "msutils/msutils-3.1.0.tar.gz"

    license("Apache-2.0")

    version("3.1.0", sha256="2948a0aee8ea06035054f2146d77a184404094362eac637a92a70445c21578ff")

    variant("average", default=True, description="Average in time and frequency")
    variant("convert", default=True, description="Convert to MSv4")
    variant("exact_native", default=True, description="Restore the original MSv2 exactly")
    variant("msv4", default=True, description="Read MSv4 and QuartiCal gains")
    variant("plots", default=True, description="Plot flag statistics")
    variant("reconstruction", default=True, description="Experimental reconstruction with arcae")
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
        for variant_name in ("exact_native", "reconstruction"):
            depends_on("py-arcae@0.5.4", when=f"+{variant_name}")
        for variant_name in ("exact_native", "msv4"):
            depends_on("py-xarray@2025:", when=f"+{variant_name}")
            depends_on("py-zarr@3.1:", when=f"+{variant_name}")
        with when("+convert"):
            depends_on("py-ipython")  # for toolviper, which does not declare it
            depends_on("py-xradio@1.2: +casacore")
