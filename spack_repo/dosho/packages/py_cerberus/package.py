# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCerberus(PythonPackage):
    """Check and normalize Python dictionaries against a schema."""

    homepage = "https://docs.python-cerberus.org/"
    pypi = "cerberus/cerberus-1.3.8.tar.gz"

    license("ISC")

    # The 1.3.4 in Spack imports pkg_resources, which setuptools 82 removed.
    version("1.3.8", sha256="579554887ffd189226774b87570f4a76db75cf0efcbaffcacd5e98b8ee877f61")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.8:", type=("build", "run"))
