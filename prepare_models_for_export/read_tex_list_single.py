import json
import os
import shutil
import pathlib

absolute_path_to_workfolder = 'D:\\Games\\D2R\\Work\\data\\'
currentPath = str(pathlib.Path().resolve())
print(currentPath)
jfile = open("torso_lod0.tex_list", 'r')
data = jfile.readlines()
for line in data:
    tex_rel_path = str(line).strip().replace('/','\\')
    source_tex_path = os.path.abspath(absolute_path_to_workfolder + tex_rel_path)
    tex_name = os.path.split(source_tex_path)[1]
    destination_tex_path = currentPath+'\\textures\\'+tex_name
    print(destination_tex_path)
    if (source_tex_path == destination_tex_path):
        print("Won't copy the file to itself")
    else:
        if (os.path.isfile(source_tex_path) == True) :
            os.makedirs(os.path.dirname(destination_tex_path), exist_ok=True)
            shutil.copyfile(source_tex_path, destination_tex_path)
            print('Texture copied')
        else:
            print('Missing texture '+source_tex_path+'\n')
    #print(source_tex_path)
    #print(destination_tex_path)

        
jfile.close()
