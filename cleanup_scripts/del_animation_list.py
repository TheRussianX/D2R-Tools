import os
import pathlib

# delete nrm.texture to prevent overwriting when batch convert textures after moving PNG by mistake
root_dir = pathlib.Path('d:/Download/D2R_dump/')
for file in root_dir.rglob('*.txt'):
    if str(file).endswith(('animations_list.txt')):
        print(file)
        os.remove(file)
