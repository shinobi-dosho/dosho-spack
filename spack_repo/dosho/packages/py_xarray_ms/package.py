# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyXarrayMs(PythonPackage):
    """Read a Measurement Set v2 as an xarray tree of Measurement Set v4."""

    homepage = "https://xarray-ms.readthedocs.io/"
    pypi = "xarray-ms/xarray_ms-0.5.9.tar.gz"

    license("BSD-3-Clause")

    version("0.5.9", sha256="a8bbedcf55a1bf723a3f896a1584d8658e57d2233e9f5aa7e0bad445848699e8")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-arcae@0.5.4:0.5")
        depends_on("py-rarg-python-patterns@0.0.3:")
        depends_on("py-typing-extensions@4.12.2:")
        depends_on("py-xarray@2025:")
