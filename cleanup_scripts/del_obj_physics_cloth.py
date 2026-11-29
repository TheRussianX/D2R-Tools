import os
import pathlib

# delete nrm.texture to prevent overwriting when batch convert textures after moving PNG by mistake
root_dir = pathlib.Path('d:/Download/D2R_dump/_clean/')
for file in root_dir.rglob('*.obj'):
    print(file)
    os.remove(file)
for file in root_dir.rglob('*.physics'):
    print(file)
    os.remove(file)
for file in root_dir.rglob('*.cloth'):
    print(file)
    os.remove(file)