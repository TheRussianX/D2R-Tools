This folder contains all the scripts I made to automate the import of meshes and animations  

1_move_PNG_from_model_to_textures.py  
After exporting with Noesis, all exported textures will be in "\[charactername]\" . This script will move the textures, if you exported them as PNG into "\[character name]\textures\" .You have to change the workdir path inside the script to correspond to your own D2R workdir.  

2_copy_Blender_file_to_each_model.py  
To make things easier I saved a blank Blender scene to "d:\\Download\\New_testfile.blend' . This script will copy this blank scene near every D2R model file from workfolder. You have to change the workdir path inside the script to correspond to your own D2R workdir. In every model folder is necessary to have a blank Blender scene to later use "create_batch_import_jobs_for_Blender" script  

Blender_batch_import_FBX.py  
Deprecated. Use "create_batch_import_jobs_for_Blender" instead. This script will batch import all the fbx from the current folder and fix the shaders, adding the ORM and SSS maps, if available, to every material.  

Blender_bone_display_Noesis-like.py  
I don't like the way Blender displays the imported bones, with long axis oriented wrong. This script changes the way the bones are displayed. No scene structure is modified.  

Blender_create_material_from_texture_list.py  
Some models will export without materials. You can still retrieve the textures that model use by "add_all_model_resources" or "read_json" from "Prepare models for export" folder. Once you have all the textures inside "\[model name]\textures\" this script will read all the textures and build the materials with alb, orm, nrm and sss maps. The filenames MUST match : face_alb.png, face_orm.png, face_nrm.png, face_sss.png . All you'll have to do is assign the materials to meshes. To avoid a lot of trial and error check the mesh's UVs and compare to normal textures.  

Blender_create_material_from_texture_list_decal.py  
Same as the previuos, used to build a library of Decals  

Blender_create_material_from_texture_list_terrain.py  
Same as previous, used to build a library of terrain textures  

Blender_create_material_from_texture_list_v3.py  
Improved version of Blender_create_material_from_texture_list.py, with better path management  

Blender_fix_barbarian_rig_rotation-translation_in_anims.py  
The Barbarian has all the animations messed up, with the rig rotated and translated. This script used with Animation Auto Offset add-on ("Relative editing" in Dope Sheet) will fix them. See first page readme  

Blender_fix_D2R_Noesis_shaders.py  
Deprecated. Using now Blender_import_fbx_fix_shader_rel_path_save_hair_fur.py or Blender_import_fbx_fix_shader_rel_path_save_v3.py with create_batch_import_jobs_for_Blender. This script will fix the shaders adding the ORM and SSS maps if available. Has support also for hair and fur - FLOW and HRT maps.
  
Blender_fix_D2R_Noesis_shaders_batch_callable.py 
Deprecated. Using now Blender_import_fbx_fix_shader_rel_path_save_hair_fur.py or Blender_import_fbx_fix_shader_rel_path_save_v3.py with create_batch_import_jobs_for_Blender. This script will fix the shaders adding the ORM and SSS maps if available. Has support also for hair and fur - FLOW and HRT maps.
  
Blender_fix_rig_translation_in_anims.py
Some animations may have the rig translated (example Skeleton on Z axis). This script used with Animation Auto Offset add-on ("Relative editing" in Dope Sheet) will fix this. See first page readme  
  
Blender_fix_shader_rel_path_v2.py  
Deprecated.  This script will fix the shaders adding the ORM and SSS maps if available and make texture paths relative. NO support for hair and fur.  


Blender_import_anims_rename_save.py  
This script will import all fbx files from folder "\[model name]\anims\", rename all contained actions using animations list created by Noesis fmt_GR2reader136.py when animations were exported, and save them as "anims.blend" scene, ready to have its actions appended to main model file.
  
Blender_import_fbx_fix_shader_rel_path_save_hair_fur.py  
This script will import all fbx from current folder, fix the shaders adding the ORM and SSS maps if available. Has support also for hair and fur - FLOW and HRT maps. Make texture paths relative and save the scene.  
Use it with "create_batch_import_jobs_for_Blender" script  
  
Blender_import_fbx_fix_shader_rel_path_save_v3.py  
This script will import all fbx from current folder, fix the shaders adding the ORM and SSS maps if available. NO support for hair and fur, but better path management. Make texture paths relative and save the scene.  
Use it with "create_batch_import_jobs_for_Blender" script  
  
Blender_make_texture_paths_relative.py  
This will make all texture paths relative --> "//textures\face_alb.png"
  
Blender_remap_duplicate_materials.py  
I don't remeber writing this, I think it will remove duplicate materials  

Blender_rename_actions_from_text_file.py  
This will read the text file containing animations list exported by Noesis "fmt_GR2reader136.py" and will rename the actions inside the scene accordingly. Depending on how you exported the animations, the list may have duplicate entries or even 6x the same entry. See animation export recommendations on using the character's skeleton renamed as skel.model.  
Blender_rename_actions_from_text_file_experimental_FBX.py  
  
Blender_rename_busted_materials_before_append.py  
Sometimes I had to append materials from a good Blender file to one with busted material with the same name. To prevent the good material to receive a .001 suffix this script will rename the materials from current scene with suffix .001

blender_unasset.py  
I had to use a Blender plugin (Material Helper) that marked all my materials as assets in some scene. This script will unmark them.

create_batch_import_anims_for Blender.py  
This script will create a batch file that for every model in your folder tree will call Blender to load the blank scene planted with "2_copy_Blender_file_to_each_model.py" and to run the script "Blender_import_anims_rename_save.py" . By running the resulting batch file you'll get all animation fbx imported in one anims.blend scene, one for each model in your folder tree.

create_batch_import_jobs_for Blender_by_fbx.py  
This script will create a batch file that for every fbx in your folder tree will call Blender to load the blank scene planted with "2_copy_Blender_file_to_each_model.py" and to run the script "Blender_import_fbx_fix_shader_rel_path_save_v3.py" . By running the resulting batch file you'll get all fbx imported in one [model name].blend scene, one for each fbx in your folder tree.  

create_batch_import_jobs_for Blender_by_model.py  
This script will create a batch file that for every model in your folder tree will call Blender to load the blank scene planted with "2_copy_Blender_file_to_each_model.py" and to run the script "Blender_import_fbx_fix_shader_rel_path_save_v3.py" . By running the resulting batch file you'll get all fbx imported in one [model name].blend scene, one for each model in your folder tree.  
