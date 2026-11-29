import os
import pathlib

# complete cleanup after check
root_dir = pathlib.Path('d:/Download/D2R_dump/_clean/')
for file in root_dir.rglob('*.*'):
    if str(file).endswith(('.model', '.texture', '.blend1', 'New_testfile.blend', '.tex_list', 'blender_assets.cats.txt', '.txt', '.noesis', '.skeleton', '.animations', 'nrm$nrm.png', '.physics')):
        print(file)
        os.remove(file)
