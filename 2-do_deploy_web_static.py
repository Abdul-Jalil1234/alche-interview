#!/usr/bin/python3
"""Fabric script that distributes an archive to the web servers."""
from os.path import exists
from fabric.api import env, put, run, settings

env.hosts = ['3.95.188.166', '3.82.109.212']
env.user = 'ubuntu'


def do_deploy(archive_path):
    """Deploy the archive at archive_path to every web server.

    Returns True if all operations succeeded, otherwise False.
    """
    if not archive_path or not exists(archive_path):
        return False

    name = archive_path.split('/')[-1]
    base = name.split('.')[0]
    release = "/data/web_static/releases/{}".format(base)

    commands = [
        "mkdir -p {}/".format(release),
        "tar -xzf /tmp/{} -C {}/".format(name, release),
        "rm /tmp/{}".format(name),
        "mv {0}/web_static/* {0}/".format(release),
        "rm -rf {}/web_static".format(release),
        "rm -rf /data/web_static/current",
        "ln -s {}/ /data/web_static/current".format(release),
    ]

    try:
        with settings(warn_only=True):
            if put(archive_path, "/tmp/{}".format(name)).failed:
                return False
            for cmd in commands:
                if run(cmd).failed:
                    return False
    except Exception:
        return False
    print("New version deployed!")
    return True
