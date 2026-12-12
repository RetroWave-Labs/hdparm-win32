#!/usr/bin/env python3
"""Package a combined MinGW and VxD build for Windows."""

import argparse
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]


def dos_text(text):
    # Path.read_text normalizes input line endings on every host.
    return text.replace("\n", "\r\n").encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, help="CMake build directory")
    parser.add_argument("--tag", help="check the Windows release tag against hdparm")
    args = parser.parse_args()
    source = (ROOT / "hdparm.c").read_text()
    match = re.search(r'^#define\s+HDPARM_VERSION\s+"v([0-9]+(?:\.[0-9]+)+)"', source, re.M)
    if not match:
        parser.error("cannot determine HDPARM_VERSION from hdparm.c")
    version = match[1]
    cache = (args.build / "CMakeCache.txt").read_text().splitlines()
    if f"CMAKE_PROJECT_VERSION:STATIC={version}" not in cache:
        parser.error(f"CMake project version differs from hdparm {version}")
    if args.tag and not re.fullmatch(rf"win32-{re.escape(version)}(?:-[a-zA-Z0-9._-]+)?", args.tag):
        parser.error(f"expected tag win32-{version} with an optional revision suffix")

    readme = f"hdparm {version} for Windows (x86)\n\n" + (ROOT / "win32/README.txt").read_text()
    licenses = "\n\n".join(
        title + "\n\n" + (ROOT / path).read_text().rstrip("\n")
        for title, path in (
            ("hdparm by Mark Lord", "LICENSE.TXT"),
            ("Windows port", "win32/LICENSE.txt"),
            ("HDPARM.VXD (GPL-3.0-only)", "win9x/COPYING"),
        )
    )
    data = BytesIO()
    with ZipFile(data, "w", compression=ZIP_DEFLATED) as package:
        package.write(args.build / "hdparm.exe", "hdparm.exe")
        package.write(args.build / "vxd/HDPARM.VXD", "HDPARM.VXD")
        package.writestr("LICENSE.TXT", dos_text(licenses + "\n"))
        package.writestr("README.TXT", dos_text(readme))
    archive = args.build / f"hdparm-win32-{version}.zip"
    archive.write_bytes(data.getvalue())
    print(archive)


if __name__ == "__main__":
    main()
