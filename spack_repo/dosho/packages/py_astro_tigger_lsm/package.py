# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAstroTiggerLsm(PythonPackage):
    """Read and write Tigger sky models.

    This leaves out MeqTrees. The package lists `meqtrees-cattery`, but only
    the `tigger-convert` command and `Tigger.SiameseInterface` use it, so that
    command is not installed.
    """

    homepage = "https://github.com/ska-sa/tigger-lsm"
    pypi = "astro-tigger-lsm/astro_tigger_lsm-1.8.0.tar.gz"

    license("GPL-2.0-or-later")

    version("1.8.0", sha256="967871917b939adc0f644bb46044fa95f380aa8da02ab475b65dd11267b4c061")

    import_modules = [
        "Tigger",
        "Tigger.Coordinates",
        "Tigger.Models",
        "Tigger.Models.Formats",
        "Tigger.Tools",
    ]

    depends_on("py-poetry-core", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:3")
        depends_on("py-astlib")
        depends_on("py-astro-kittens@1.4.6:1")
        depends_on("py-astropy@5:")
        depends_on("py-casacore")
        depends_on("py-future")
        depends_on("py-numpy")
        depends_on("py-scipy")

    def patch(self):
        filter_file(r"^(tigger-convert|meqtrees-cattery) = .*$", "", "pyproject.toml")
