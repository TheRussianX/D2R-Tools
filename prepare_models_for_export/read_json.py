import json
import os
import shutil
import glob

#abs_path_to_D2R_res_folder = 'd://Games//D2R//Work//data//'
abs_path_to_D2R_res_folder_ = 'd:\Games\D2R\Work\data'
destination_partial_path = 'd:\Download\D2R_dump'
json_folder_path = 'd:\\Download\\D2R_dump\\json\\'
json_list = glob.glob (json_folder_path+'*.json')
for json_path in json_list:
    jname = os.path.split(json_path)[1].split('.')[0]
    jfile = open(json_path, 'r')
    data = json.loads(jfile.read())

    if 'skeletons' not in data['dependencies']:
        rigged = False
    else:
        if len(data['dependencies']['skeletons']) == 0:
            rigged = False
        else:
            for skeleton in data['dependencies']['skeletons']:
                if "path" in skeleton:
                    skeleton_path = skeleton['path']
                    skeleton_path = skeleton_path.replace('/','\\')
                    source_skeleton_path = os.path.join(abs_path_to_D2R_res_folder_,skeleton_path)
                    #print(source_skeleton_path)
                    if os.path.isfile(source_skeleton_path) == True :
                        rigged = True
                    else:
                        rigged = False
                else:
                    rigged = False
    print(rigged)

    if 'models' not in data['dependencies']:
        mesh = False
    else:
        mesh = True

    if 'textures' not in data['dependencies']:
        tex = False
    else:
        tex = True

    if mesh != False:
       # if "path" in data['dependencies']['models'][0]:
        #    base_path = os.path.split(data['dependencies']['models'][0]['path'])[0].replace('/', '//')
         #   if '//model' in base_path:
          #          base_path = base_path.replace('//model','')
       # print(base_path)
        counter = 0
        for model in data['dependencies']['models']:
            if "path" in model:
                model_path = model['path']
                model_path = model_path.replace('/','\\')
                source_model_path = os.path.join(abs_path_to_D2R_res_folder_, model_path)
                print(source_model_path)
                model_name = os.path.split(model_path)[1]
                model_name_noext = model_name.split('.')[0]

                if rigged == True:
                    destination_model_path = os.path.join(destination_partial_path,'rigged', jname, model_name_noext+'_lod0.model')
                else:
                    destination_model_path = os.path.join(destination_partial_path,'static', jname, model_name_noext+'_lod0.model')
                print(destination_model_path)

            #prevent overwriting of models with the same name
                if os.path.isfile(destination_model_path):
                    destination_model_path = destination_model_path.replace('.model', '_'+str(counter)+'.model')
                    counter = counter+1
               # print (destination_model_path)
                print(counter)
                source_model_path = source_model_path.replace('.model','_lod0.model')         
                if os.path.isfile(source_model_path) == True :
                    os.makedirs(os.path.dirname(destination_model_path), exist_ok=True)
                    shutil.copyfile(source_model_path, destination_model_path)
                else:
                    print('Missing model '+source_model_path+'\n')
    if rigged != False:
        for skeleton in data['dependencies']['skeletons']:
            if "path" in skeleton:
                skeleton_path = skeleton['path']
                skeleton_path = skeleton_path.replace('/','\\')
                source_skeleton_path = os.path.join(abs_path_to_D2R_res_folder_,skeleton_path)
                print(source_skeleton_path)
                skel_fname = os.path.split(skeleton_path)[1]
                skel_fname_noext = skel_fname.split('.')[0]
                if skel_fname_noext != jname:
                    skel_fname = jname+'.skeleton'
                destination_skeleton_path = os.path.join(destination_partial_path, 'rigged\\'+ jname+ '\\skeleton\\'+jname+'.skeleton')
                print(destination_skeleton_path)
                if os.path.isfile(source_skeleton_path) == True :
                    os.makedirs(os.path.dirname(destination_skeleton_path), exist_ok=True)
                    shutil.copyfile(source_skeleton_path, destination_skeleton_path)
                else:
                    print('Missing skeleton '+source_skeleton_path+'\n')
        if 'animations' in data['dependencies']:
            for animation in data['dependencies']['animations']:
                if "path" in animation:
                    anim_path = animation['path']
                    anim_path = anim_path.replace('/','\\')
                    f_anim_path = os.path.join(abs_path_to_D2R_res_folder_, anim_path)
                    p_anim_path = os.path.split(f_anim_path)[0]
                    source_anim_path = os.path.join(p_anim_path, 'combined.animations')
                    print(source_anim_path)
                    #anim_name = os.path.split(anim_path)[1]
                    destination_anim_path = os.path.join(destination_partial_path,'rigged',jname,'animation','combined.animations')
                    print(destination_anim_path)
                    if os.path.isfile(source_anim_path) == True :
                        os.makedirs(os.path.dirname(destination_anim_path), exist_ok=True)
                        shutil.copyfile(source_anim_path, destination_anim_path)
                    else:
                        print('Missing animations '+source_anim_path+'\n')
                    
    if tex != False:
        for texture in data['dependencies']['textures']:
            if "path" in texture:
                texture_path = texture['path']
                texture_path = texture_path.replace('/','\\')
                source_texture_path = os.path.join(abs_path_to_D2R_res_folder_, texture_path)
                print(source_texture_path)
                tex_fname = os.path.split(texture_path)[1]
                if rigged == True:
                    destination_texture_path = os.path.join(destination_partial_path,'rigged',jname,'textures',tex_fname)
                else:
                    destination_texture_path = os.path.join(destination_partial_path,'static',jname,'textures',tex_fname)
                print (destination_texture_path)
                texture_path = texture_path.replace('/', '//')
                if os.path.isfile(source_texture_path) == True :
                    os.makedirs(os.path.dirname(destination_texture_path), exist_ok=True)
                    shutil.copyfile(source_texture_path, destination_texture_path)
                else:
                    print('Missing texture '+source_texture_path+'\n')
    jfile.close()
    print('--------------------------------------------------------------')
