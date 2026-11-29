import os
import pathlib

# delete multiple exports of the same trexture (from objects with multiple meshes)
root_dir = pathlib.Path('d:/Download/D2R_dump/')
for file in root_dir.rglob('*.png'):
    if '_mdl' in str(file):
        print(file)
        os.remove(file)
