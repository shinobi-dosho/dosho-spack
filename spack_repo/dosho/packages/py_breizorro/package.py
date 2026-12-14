# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBreizorro(PythonPackage):
    """Create and edit masks for radio astronomy images."""

    homepage = "https://github.com/ratt-ru/breizorro"
    pypi = "breizorro/breizorro-0.2.0.tar.gz"

    license("GPL-3.0-only")

    version("0.2.0", sha256="f5c86eaa52517e2cd2c77a216fcca3c52f813fcea269e6614c03635bc936707c")

    variant("catalog", default=False, description="Make source catalogues")
    variant("gui", default=False, description="Edit masks in a browser")

    depends_on("py-poetry-core", type="build")
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:3.12")
        depends_on("py-astropy")
        depends_on("py-numpy")
        depends_on("py-omegaconf")
        depends_on("py-regions@0.8:")
        depends_on("py-scipy@1.13.1:")
        depends_on("py-stimela@2.0.2:")
        with when("+catalog"):
            depends_on("py-photutils")
            depends_on("py-scikit-image")
        with when("+gui"):
            depends_on("py-bokeh")
