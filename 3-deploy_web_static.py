#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to the web servers."""
from fabric.api import env

do_pack = __import__('1-pack_web_static').do_pack
do_deploy = __import__('2-do_deploy_web_static').do_deploy

env.hosts = ['3.95.188.166', '3.82.109.212']
env.user = 'ubuntu'


def deploy():
    """Pack web_static and deploy the new archive to the web servers.

    Returns False if packing fails, otherwise the result of do_deploy.
    """
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
