# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCodexAfricanus(PythonPackage):
    """Radio astronomy algorithms library."""

    homepage = "https://codex-africanus.readthedocs.io/"
    pypi = "codex-africanus/codex_africanus-0.4.4.tar.gz"

    license("BSD-3-Clause")

    version("0.4.4", sha256="a2bb6a4b39a4cbec9acb275b5eb85ef0fa2451f6a65b8928124fcabf8fe2433a")

    variant("astropy", default=True, description="Coordinate transforms with astropy")
    variant("casacore", default=True, description="Use casacore measures")
    variant("dask", default=True, description="Dask versions of the algorithms")
    variant("ducc0", default=False, description="Gridding with ducc0")
    variant("jax", default=False, description="JAX versions of the algorithms")
    variant("scipy", default=True, description="Algorithms that need scipy")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:3")
        depends_on("py-appdirs@1.4.4:")
        depends_on("py-decorator@5.1.1:")
        depends_on("py-numba@0.60:")
        depends_on("py-numpy@2:")
        depends_on("py-astropy@6.1.4:", when="+astropy")
        depends_on("py-casacore@3.6.1:", when="+casacore")
        depends_on("py-dask@2024: +array", when="+dask")
        depends_on("py-ducc0@0.35:", when="+ducc0")
        with when("+jax"):
            depends_on("py-jax@0.4.45:")
            depends_on("py-jaxlib@0.4.45:")
        depends_on("py-scipy@1.14.1:", when="+scipy")
