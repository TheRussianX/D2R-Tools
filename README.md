Check the subfolders for the scripts. Folder names are self-explanatory.   
All relevant scripts for shaders and import assume that you exported the textures as PNG.  

Sometimes a .model file will include 2 or more meshes instead of one, so to export the character without missing components I use the following parameters:  
a.Noesis GR2 plugin settings:  
ANIMATION_MODE = 2 (only the animations from the model file, which are none)  
SKELETON_LOAD = 1  
MERGE_SCENE = 1 (to merge all meshes in the same scene)  

b.Noesis batch export:  
Input extension: model  
Output extension: fbx  
Additional parameters -fbxtexext .png -scale 80 -fbxmultitake  
Output path $inpath$\\$inname$.$outext$  
Recursive  

Warning! This method sometimes merge 2 different LODs (level of detail) of the same mesh, both present in the same LOD0.model file, if the internal name of the LODs is the same (without numbers). If all your mesh names start with a number (example 0001_) you're good. If there are some meshes without the number prefix those might be 2 fused LODs. I noticed this problem with CorruptedRogue outfit, Skeleton Outfit, Pantherwoman outfit.  

I used scale 80 to have in Blender models between 1.65m-1.9m (humans) and 4m high (monsters). Always keep at least the Normal maps exported along model, because they will also have the blue channel (that is missing if you only convert the textures with the old D2R_texture plugin).  

To batch export the animations:  
If possible, use as mesh the [character].skeleton file renamed as skel.model . "anims_copy_skeleton_to_model.py" will do this automatically for all models in its target folder.  
After that there's "anims_generate_Noesis_scene_D2R_skel_by_numtracksTXT.py" that automatically creates a set of NOESIS scene files for each model, by reading the "n tracks.txt" from each model file folder, after its first load with animations.  
From this point all you have to do in Noesis is batch export NOESIS (scene) to FBX. Do not scale animations in Noesis! Blender script "Blender_import_anims_rename_save.py" will do it automatically.  

Noesis GR2 plugin settings:  
ANIMATION_MODE = 1 (paired file)  
SKELETON_LOAD = 0  
MERGE_SCENE = 0  

d.Noesis batch export:  
input: noesis  
output: fbx  
output path: $inpath$\\$inname$.$outext$  
Recursive  

Some characters have a scale difference between the rigged model (model+skeleton) and animations, and when you apply animations converted with skel.model method you'll get abnormal deformations, especially at fingers (Natalya and Zombie have wrong rigging, not scaling issue). In that case just export model+skeleton+animation track 0  and then append the animations extracted with skel.model method.  
a.Generate for one animation track a Noesis scene file using the Python script  
b.Put the Noesis scene file in the same folder as the "torso_lod0.model"/"torso_lit_lod0.model"/"torso_stp_lod0.model" is  

Some models, as regurgitator1, bloodgolem, minionspawner, swarm, etc have too many meshes and Noesis will crash when attempting to load mesh + skeleton + animation for each mesh. The workaround is to copy the skeleton file from its folder to the character's main folder, rename it as skel.model and use generate_Noesis_scene_D2R_skel.py to generate a Noesis scene for each animation. This will include only the skeleton and animation, no mesh and no crash. You have to change fmt_GR2Reader.py options to ANIMATION_MODE = 1 and SKELETON_LOAD = 0 .  

When you import the FBX with animations in Blender always set scale to 80. I always load all the animations in the same Blender scene and rename the actions using the exported animation name list and Blender script.  
If you only convert texture files to PNG using Noesis it will break the Normal maps (missing blue channel), except for the updated texture plugin (courtesy of Gemini AI). When exporting model and texture at the same time the Normal maps will be fine, but there will be no ORM and SSS maps. Make sure you also have ORM and SSS maps converted inside subfolder "textures".  

Noesis will export FBX with materials containing only diffuse map, alpha map and normal map. To fix the shaders in Blender use "Blender_fix_D2R_Noesis_shaders.py". This Blender script will add SubsurfaceScattering and OcclusionRoughnessMetalness maps to material, but only if the ORM and SSS texture files are present in subfolder "textures" relative to the Blender scene file, and only if they are named like the corresponding albedo texture (example: navi_head_alb.png, navi_head_orm.png, navi_head_sss.png).  

Now Blender can automatically import all the models, each in its own scene by the following pipeline:  
1. Batch export your models to fbx in the target folder (Noesis), using the above mentioned parameters  
2. Move the resulting converted texture files inside subfolder '\textures' --> see script 1_move_PNG_from_model_to_textures.py  
3. Convert the still unconverted ORM and SSS texture to PNG  
4. Add a blank blender scene near every exported model --> see script 2_copy_Blender_file_to_each_model.py
5. Run script "create_batch_import_jobs_for Blender_by_model.py" if you still have model files among with fbx; if you cleaned the model files use "create_batch_import_jobs_for Blender_by_fbx.py" . Remember to edit those scripts and put your own paths to Blender, path to target folder with the models in it, path to "Blender_import_fbx_fix_shader_rel_path_save_v3.py".  
6. Run the resulting "blender_import_jobs.bat" file and wait for Blender to finish  
7. Check the newly made Blender scenes with the imported models and fixed shaders  
8. For animations import is also "create_batch_import_anims_for Blender.py"

Change log for Noesis GR2 plugin for version 136:  
a) Automatically loads the skeleton and animation file if the folder structure and naming is respected :  
\[characterName]\torso_lod0.model  
\[characterName]\skeleton\[characterName].skeleton  
\[characterName]\animation\combined.animations  
b) Prompt to ask user the track number for the animations - inform user what is the total number of tracks  
c) Option to specifiy argument "-animtrack x" where x is integer smaller than total number of tracks, useful for Noesis batch processing.  
d) Automatically creates a text file with the total number of animation tracks - after the user specify a track number (the prompt will tell you the max number of tracks).  
e) Automatically creates a list of loaded animations names the way they were stored in combined.animations ; the list will continuously append new loaded animations until you delete the file.  
f) Automatically creates a list of textures for the loaded model. Can be used with "read_tex_list.py" or "add_all_model_resources.py" to isolate a model with all its textures, even if they come from different folders. No more missing textures on export.

Added a new version of D2R texture plugin. Now the plugin reconstruct the Blue channel for Normal Maps. Credits go to Google AI.    

The Barbarian player character has broken animations due to incorrect armature rotation and translation, and the Blender script will fix the animations if you have installed and active Animation Auto Offset add-on ("Relative editing" in Dope Sheet) and all the keyframes are selected. Just run the script with all the armatures holding animations in the same Blender file and this will fix it, so you can apply the resulting Blender action to the Barbarian player character.
