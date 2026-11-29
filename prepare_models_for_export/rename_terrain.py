import os
import shutil
import glob

abs_destination_folder = 'd:\Download\D2R_dump\_clean'
fbx_list = glob.glob (abs_destination_folder+'\\**\\terrain_lod0.fbx', recursive=True)
for fbx_path in fbx_list:
    last_folder_name = os.path.dirname(fbx_path).split('\\')[-1]
    filename = last_folder_name+'.fbx'
    upper_folders = os.path.dirname(fbx_path).split('\\')[0:-1]
    new_partial_path=''
    for folder in upper_folders:
        new_partial_path = new_partial_path+folder+'\\'
    partial_asm_path = new_partial_path.replace(abs_destination_folder,'')
    print(partial_asm_path)
    destination_fbx_path = abs_destination_folder+'\\_moved'+partial_asm_path+filename
    print(destination_fbx_path)
    if os.path.isfile(fbx_path) == True :
        os.makedirs(os.path.dirname(destination_fbx_path), exist_ok=True)
        shutil.copyfile(fbx_path, destination_fbx_path)
        print('Terrain copied')
    else:
        print('Missing terrain')

json_list = glob.glob (abs_destination_folder+'\\**\\*.json', recursive=True)
for json_path in json_list:
    jsource_folder = os.path.dirname(json_path)
    jfilename = os.path.basename(json_path)
    partial_jfolder = jsource_folder.replace(abs_destination_folder,'')
    destination_json_path = abs_destination_folder+'\\_moved'+partial_jfolder+'\\'+jfilename
    print(destination_json_path)

    if os.path.isfile(json_path) == True :
        os.makedirs(os.path.dirname(destination_json_path), exist_ok=True)
        shutil.copyfile(json_path, destination_json_path)
        print('Json copied')
    else:
        print('Missing Json')
