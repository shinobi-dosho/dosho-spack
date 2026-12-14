# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyStimela(PythonPackage):
    """Workflow framework for radio interferometry (Stimela 2).

    QuartiCal and breizorro use its `scabha` module to read their options.
    """

    homepage = "https://github.com/caracal-pipeline/stimela"
    pypi = "stimela/stimela-2.1.4.tar.gz"

    license("GPL-2.0-only")

    version("2.1.4", sha256="27e72219229d387bf28957638972e32e8011fc71f61d02f71fbbc208c5bf3990")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:3.13")
        depends_on("py-click@8.1.3:8")
        depends_on("py-dill@0.3.6:0.3")
        depends_on("py-munch@2.5.0:2")
        depends_on("py-networkx@3:")
        depends_on("py-omegaconf@2.1:2")
        depends_on("py-psutil@5.9.3:5")
        depends_on("py-pydantic@1.10.2:1")
        depends_on("py-pyparsing@3.0.9:3")
        depends_on("py-python-benedict@0.34.1:0.34")
        depends_on("py-rich@13.7.0:13")
        depends_on("py-typeguard@4.2.1:4")
        depends_on("py-uritools@5")
