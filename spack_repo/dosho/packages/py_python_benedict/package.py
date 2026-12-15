# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonBenedict(PythonPackage):
    """A dictionary with keys that are paths."""

    homepage = "https://github.com/fabiocaccamo/python-benedict"
    pypi = "python-benedict/python_benedict-0.34.1.tar.gz"

    license("MIT")

    version("0.34.1", sha256="0a81784c826c8983c485bb647ed5e6c8fad139c3921ea1844b21e41da0ff0dc0")

    depends_on("py-setuptools", type="build")

    # It reads and writes files only with more packages, which Stimela does not need.
    with default_args(type=("build", "run")):
        depends_on("py-python-fsutil@0.9.3:0")
        depends_on("py-python-slugify@7:8")
        depends_on("py-requests@2.26:2")
