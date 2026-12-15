# SPDX-License-Identifier: Apache-2.0

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class CasacoreData(Package):
    """Earth orientation, leap seconds, planets and observatories for casacore.

    The version is the date of the Earth orientation and the leap seconds. casacore
    warns in each run if that is more than 180 days ago, so add a new version twice
    a year.
    """

    homepage = "https://casadocs.readthedocs.io/"

    license("LGPL-2.0-or-later")

    # From https://casa.nrao.edu/download/casaconfig/iers/. ASTRON has these files
    # too, but removes them after some weeks.
    # The checksum is of the gzipped file, which Spack gets. The server unpacks it for
    # curl, so this fails if `url_fetch_method` is set to curl.
    version(
        "2026.12.12",
        sha256="01d821d5f8b28eaf9f7d735878a08b9b2805b788205768dfbc48788571fe2de1",
        url="https://casa.nrao.edu/download/casaconfig/iers/NRAO_Measures_20261212-140435.ztar",
        extension="tar.gz",
    )

    # The planets and the observatories, which seldom change. This ready-made
    # python-casacore is the smallest archive that has them.
    resource(
        name="python-casacore",
        sha256="bcfe0225a4a403ec72c0484d670ce573aa5172e192e80de8363f85ab98182bd2",
        url="https://files.pythonhosted.org/packages/15/0c/748fe5d476f091468b52770e1126a6cfb854fb491c397f1169a102243960/python_casacore-3.8.1-cp314-cp314-manylinux_2_28_x86_64.whl",
        extension="zip",
        placement="python-casacore",
    )

    def install(self, spec, prefix):
        other = join_path("python-casacore", "casacore", "data")
        for source, directory, tables in (
            (".", "geodetic", ("IERSeop2000", "IERSeop97", "IERSpredict", "IERSpredict2000")),
            (".", "geodetic", ("IGRF", "TAI_UTC")),
            (other, "geodetic", ("Observatories",)),
            (other, "ephemerides", ("DE200", "DE405", "Lines", "Sources")),
        ):
            for table in tables:
                target = join_path(prefix.share.data, directory, table)
                install_tree(join_path(source, directory, table), target)
