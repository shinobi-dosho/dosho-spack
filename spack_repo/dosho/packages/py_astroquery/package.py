# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAstroquery(PythonPackage):
    """Query astronomical web services and databases."""

    homepage = "https://astroquery.readthedocs.io/"
    pypi = "astroquery/astroquery-0.4.12.tar.gz"

    license("BSD-3-Clause")

    version("0.4.12", sha256="dd222dda7a200cd1851914b917236181c3ceffabb8fed9f7be6462396594bcde")

    depends_on("py-setuptools@70.1:", type="build")
    depends_on("py-setuptools-scm", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-astropy@5:")
        depends_on("py-beautifulsoup4@4.10:")
        depends_on("py-html5lib@0.999:")
        depends_on("py-keyring@23:")
        depends_on("py-numpy@1.22:")
        depends_on("py-pyvo@1.5:")
        depends_on("py-requests@2.26:")
