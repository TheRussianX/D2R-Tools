#This script reads all "tex_list" files made by modified GR2Reader, looks for skeleton and animations and puts them in an ordered folder structure
import json
import os
import shutil
import glob

abs_path_to_D2R_res_folder = 'd://Games//D2R//Work//data//'
abs_destination_folder = 'd:\\Download\\D2R_dump'
list_tex_list = glob.glob (abs_destination_folder+'\\**\\*.tex_list', recursive=True)
for tex_list in list_tex_list:
    model_name_noext = os.path.basename(tex_list).split('.')[0]
    last_folder_skel_name = os.path.dirname(tex_list).split('\\')[-1]
    partial_path_for_rigs = os.path.dirname(tex_list).replace((abs_destination_folder+'\\'),'')
    complete_path_for_rigs = os.path.join(abs_destination_folder,'rigged',partial_path_for_rigs)
    complete_path_for_static = os.path.join(abs_destination_folder,'static',partial_path_for_rigs)

    source_skel_path = os.path.join(os.path.dirname(tex_list),'skeleton',last_folder_skel_name+'.skeleton')
    print(source_skel_path)
    if os.path.isfile(source_skel_path) == True :
        hasRig = True
        destination_skel_path = os.path.join(complete_path_for_rigs,'skeleton',last_folder_skel_name+'.skeleton')
        destination_skel_model = os.path.join(complete_path_for_rigs,'skel.model')
        print(destination_skel_path)
        os.makedirs(os.path.dirname(destination_skel_path), exist_ok=True)
        shutil.copyfile(source_skel_path, destination_skel_model)
        shutil.copyfile(source_skel_path, destination_skel_path)
        print('Skeleton copied')
    else:
        print('Missing skeleton, no rig')
        hasRig = False

    source_model_path = tex_list.split('.')[0] + '.model'
    print(source_model_path)
    if hasRig == False:
              destination_model_path = os.path.join(complete_path_for_static,model_name_noext+'.model')
              print(destination_model_path)
              new_tex_path = os.path.join(complete_path_for_static,'textures\\')
             # print(new_tex_path)
    else:
        destination_model_path = os.path.join(complete_path_for_rigs,model_name_noext+'.model')
        print(destination_model_path)
        new_tex_path = os.path.join(complete_path_for_rigs,'textures\\')
        #print(new_tex_path)
        source_anim_path = os.path.join(os.path.dirname(tex_list),'animation','combined.animations')
        if os.path.isfile(source_anim_path) == True :
            destination_anim_path = os.path.join(complete_path_for_rigs,'animation','combined.animations')
            #print(source_anim_path)
            #print(destination_anim_path)
            os.makedirs(os.path.dirname(destination_anim_path), exist_ok=True)
            shutil.copyfile(source_anim_path, destination_anim_path)
            print('Animations copied')
        else:
            print('Missing animations')
        

    #print('--------------------------------------------------------------------------------------')

    if os.path.isfile(source_model_path) == True :
        os.makedirs(os.path.dirname(destination_model_path), exist_ok=True)
        shutil.move(source_model_path, destination_model_path)
        print('Model moved')
    else:
        print('Missing model '+source_model_path+'\n')



    
    jfile = open(tex_list, 'r')
    data = jfile.readlines()
    for line in data:
        tex_rel_path = str(line).strip().replace('/','//')
        source_tex_path = os.path.abspath(abs_path_to_D2R_res_folder + tex_rel_path)
        tex_name = os.path.split(source_tex_path)[1]
        destination_tex_path = (new_tex_path+tex_name).replace('\\','\\\\') 
        
        if os.path.isfile(source_tex_path) == True :
            os.makedirs(os.path.dirname(destination_tex_path), exist_ok=True)
            shutil.copyfile(source_tex_path, destination_tex_path)
            print('Texture copied')
        else:
            print('Missing texture '+source_tex_path+'\n')
        print(source_tex_path)
        print(destination_tex_path)
        
    jfile.close()
