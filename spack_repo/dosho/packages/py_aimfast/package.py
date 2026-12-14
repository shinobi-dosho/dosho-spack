# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAimfast(PythonPackage):
    """Measure the quality of radio astronomy images."""

    homepage = "https://github.com/Athanaseus/aimfast"
    pypi = "aimfast/aimfast-1.4.0.tar.gz"

    license("GPL-3.0-only")

    version("1.4.0", sha256="1c2cb3824307dbbaf0217c4c81fa1a7eb6716ed7937b5a617218d38febdc2849")

    variant("svg", default=False, description="Save plots as SVG")

    depends_on("py-hatchling", type="build")

    # The package also lists jsonschema, mock and numpydoc, which it does not
    # import. It limits numpy to 2.2 for PyBDSF, which is not included here.
    with default_args(type=("build", "run")):
        depends_on("python@3.10:3.13")
        depends_on("py-astlib")
        # The package asks for `astro-tigger`, which is the Tigger GUI. It only
        # uses the `Tigger` module, and that is in this one.
        depends_on("py-astro-tigger-lsm")
        depends_on("py-astropy")
        depends_on("py-astroquery")
        depends_on("py-bokeh")
        depends_on("py-numpy")
        depends_on("py-pyyaml")
        depends_on("py-regions")
        depends_on("py-scikit-learn")
        depends_on("py-scipy")
        with when("+svg"):
            depends_on("py-matplotlib")
            depends_on("py-selenium")
