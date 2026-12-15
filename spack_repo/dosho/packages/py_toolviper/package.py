# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyToolviper(PythonPackage):
    """Logging, parameter checks and dask clients for VIPER tools."""

    homepage = "https://github.com/casangi/toolviper"
    pypi = "toolviper/toolviper-0.1.14.tar.gz"

    license("BSD-3-Clause")

    version("0.1.14", sha256="36c2b5ef2d8c2461d90e83fe9c3a821f86a7dd9a7e8595fecc39590c246ba21c")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:3.14")
        depends_on("py-cerberus")
        depends_on("py-dask@2026.3:")
        depends_on("py-dask-jobqueue")
        depends_on("py-distributed@2026.3:")
        depends_on("py-ipython")  # it does not list this
        depends_on("py-itables")
        depends_on("py-numpy")
        depends_on("py-pandas")
        depends_on("py-psutil")
        depends_on("py-requests")
        depends_on("py-responses")
        depends_on("py-rich")
        depends_on("py-tabulate")
        depends_on("py-tqdm")
        depends_on("py-xarray")
