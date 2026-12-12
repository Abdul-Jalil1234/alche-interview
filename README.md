# AirBnB clone - Web framework deployment

Deploys the `web_static` content to two Nginx web servers using Fabric 3.

- `0-setup_web_static.sh`: prepares a web server (folders, test page, symlink, Nginx alias for `/hbnb_static`).
- `1-pack_web_static.py`: `do_pack` builds `versions/web_static_<timestamp>.tgz`.
- `2-do_deploy_web_static.py`: `do_deploy` uploads and unpacks an archive on both servers and updates `/data/web_static/current`.
- `3-deploy_web_static.py`: `deploy` packs and deploys in one step.

## Usage

```
sudo ./0-setup_web_static.sh            # on each web server
fab -f 1-pack_web_static.py do_pack
fab -f 2-do_deploy_web_static.py do_deploy:archive_path=versions/<archive>.tgz -i my_ssh_private_key -u ubuntu
fab -f 3-deploy_web_static.py deploy -i my_ssh_private_key -u ubuntu
```
