#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static."""
from datetime import datetime
from fabric.api import local


def do_pack():
    """Create a timestamped .tgz archive of web_static in versions/.

    Returns the archive path on success, otherwise None.
    """
    now = datetime.now().strftime("%Y%m%d%H%M%S")
    path = "versions/web_static_{}.tgz".format(now)
    try:
        local("mkdir -p versions")
        print("Packing web_static to {}".format(path))
        local("tar -cvzf {} web_static".format(path))
    except Exception:
        return None
    return path
