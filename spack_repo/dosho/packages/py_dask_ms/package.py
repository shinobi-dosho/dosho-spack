# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDaskMs(PythonPackage):
    """Read and write Measurement Sets as dask arrays."""

    homepage = "https://dask-ms.readthedocs.io/"
    pypi = "dask-ms/dask_ms-0.2.32.tar.gz"

    license("BSD-3-Clause")

    version("0.2.32", sha256="db26ca2baeb179c4ddda2424cf9ab2f24380df9ce9c39f53afdf1db70dfb6991")

    variant("arrow", default=False, description="Read and write Parquet")
    variant("s3", default=False, description="Use data in S3")
    variant("xarray", default=False, description="Return xarray datasets")
    variant("zarr", default=False, description="Read and write Zarr")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:3.13")
        depends_on("py-appdirs@1.4.4:")
        depends_on("py-cacheout@0.16:")
        depends_on("py-casacore@3.7:")
        depends_on("py-dask@2023.1.1: +array")
        depends_on("py-donfig@0.8:")
        depends_on("py-fsspec@2022.7:")
        depends_on("py-numpy@2:")
        with when("+arrow"):
            depends_on("py-pandas@2.1.2:")
            depends_on("py-pyarrow@14.0.1:")
        depends_on("py-s3fs@2023.1:", when="+s3")
        depends_on("py-xarray@2023.1:", when="+xarray")
        with when("+zarr"):
            depends_on("py-numcodecs@:0.15")
            depends_on("py-zarr@2.12:2")
