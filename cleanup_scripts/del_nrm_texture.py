import os
import pathlib

# delete nrm.texture to prevent overwriting when batch convert textures after moving PNG by mistake
root_dir = pathlib.Path('d:/Download/D2R_dump/')
for file in root_dir.rglob('*.texture'):
    if str(file).endswith(('_nrm.texture')):
        print(file)
        os.remove(file)
