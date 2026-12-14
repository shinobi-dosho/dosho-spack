# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAstroKittens(PythonPackage):
    """Utility functions that Tigger uses."""

    homepage = "https://github.com/ska-sa/kittens"
    pypi = "astro-kittens/astro-kittens-1.4.6.tar.gz"

    license("GPL-2.0-or-later")

    version("1.4.6", sha256="7dd70eff93dc2a24156d04371b99b3542048d4555172f1eb6d9c9ffe76b48bac")

    # The other modules are for graphical programs, and need PyQt4.
    import_modules = ["Kittens", "Kittens.config", "Kittens.utils"]

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3:")
        depends_on("py-astropy")
