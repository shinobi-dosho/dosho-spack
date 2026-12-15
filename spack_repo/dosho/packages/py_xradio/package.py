# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyXradio(PythonPackage):
    """Read and write radio astronomy data as xarray datasets."""

    homepage = "https://xradio.readthedocs.io/"
    pypi = "xradio/xradio-1.2.5.tar.gz"

    license("BSD-3-Clause")

    # Versions from 1.3 use arcae instead of casacore.
    version("1.2.5", sha256="b4e11ef4f2b879faeee7531f11cf93848bfefd0b30135d63354aaeb01a982e17")

    variant("casacore", default=True, description="Convert MSv2 to MSv4")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:3.13")
        depends_on("py-astropy")
        depends_on("py-numcodecs@0.16:")
        depends_on("py-psutil")
        depends_on("py-pyarrow")
        # xradio sets no limit, but older versions cannot import a current fsspec.
        depends_on("py-s3fs@2023.1:")
        depends_on("py-scipy")
        depends_on("py-toolviper@0.1.3:")
        depends_on("py-xarray")
        depends_on("py-zarr@3")
        depends_on("py-casacore@3.6.1:", when="+casacore")
