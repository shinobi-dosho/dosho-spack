# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQuartical(PythonPackage):
    """Fast and flexible calibration for radio interferometers."""

    homepage = "https://quartical.readthedocs.io/"
    git = "https://github.com/ratt-ru/QuartiCal.git"

    license("MIT")

    # From the `v0.2.8-dev` branch. Releases 0.2.6 and 0.2.7 crash if there are
    # two or more terms and two or more directions (QuartiCal#435). Replace it
    # with 0.2.8 when that is released.
    version("0.2.7.20261130", commit="47bcf2ccec2ee0883994be36384e1abecd1b3070")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:3.13")
        depends_on("py-astro-tigger-lsm@1.8.0")
        depends_on("py-bokeh@2.4.2:3.6")
        depends_on("py-codex-africanus@0.4.1:0.4.4 +astropy+casacore+dask+scipy")
        depends_on("py-colorama@0.4.6")
        depends_on("py-columnar@1.4.1")
        # Newer versions of dask do not work with dask-ms. Without dataframes, it
        # does not need to build Arrow.
        depends_on("py-dask@2023.5.0:2024.10.0 +array+diagnostics+distributed~dataframe")
        depends_on("py-dask-ms@0.2.23:0.2.32 +xarray+zarr")
        depends_on("py-distributed@2023.5.0:2024.10.0")
        depends_on("py-loguru@0.7.0:0.7.3")
        depends_on("py-matplotlib@3.5.1:3.10.9")
        depends_on("py-omegaconf@2.3.0:2.3.1")
        depends_on("py-requests@2.31.0:2.34.2")
        depends_on("py-ruamel-yaml@0.17.26:0.19.1")
        depends_on("py-s3fs@2023.1.0:")  # for dask-ms, which has no variant for it
        depends_on("py-stimela@2.1.4:")
