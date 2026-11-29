fmt_D2R_texture11.py  
This is Jayn's script updated by Gemini AI to export normal maps correctly (blue) instead of yellow. If you get some ORM or ALB textures black, that's because of a completely black Alpha channel. Inside Blender just set "Alpha" to "None" for that texture.

fmt_GR2reader135.py  
Can't remember the difference to v1.36

fmt_GR2reader136.py 
Changelog
a) Automatically loads the skeleton and animation file if the folder structure and naming is respected :
[characterName]\torso_lod0.model
[characterName]\skeleton[characterName].skeleton
[characterName]\animation\combined.animations
b) Prompt to ask user the track number for the animations - inform user what is the total number of tracks
c) Option to specifiy argument "-animtrack x" where x is integer smaller than total number of tracks, useful for Noesis batch processing.
d) Automatically creates a text file with the total number of animation tracks - after the user specify a track number (the prompt will tell you the max number of tracks).
e) Automatically creates a list of loaded animations names the way they were stored in combined.animations ; the list will continuously append new loaded animations until you delete the file.
f) Automatically creates a list of textures for the loaded model. Can be used with "read_tex_list.py" to isolate a model with all its textures, even if they come from different folders. No more missing textures on export.

generate_Noesis_scene_D2R_skel.py  
To export let's say 180 animation, you won't want to load and export each manually. This script will ask you how many animation tracks you want to export and it will generate a Noesis scene file for each animation (the scene will pass the parameter -animtrack to Noesis), using as mesh the character's skeleton file renamed as skel.model. After that just batch export NOESIS files to fbx. This will prevent the duplicate or multiplicate entries for a single animation inside animations list txt.

anims_generate_Noesis_scene_D2R_skel_by_numtracksTXT.py
Does the same as the previous, but it won't ask you how many animation tracks must write, it will search for "n_numtracks.txt" file produced by Noesis exporter when first loading a model with one of its animations. Easier than inputting yourself the number of animation tracks

generate_Noesis_scene_D2R_torso_lod0.py  
Reserved method for cases where between the rigged model and animation there's some scaling that produces wrong deformations. In this case it's safer to export the whole model+skeleton+animtrack 0 first, and over this rig to append the rest of actions / animations exported using skel.model method.

tool_custom_batch_process.py
It was annoying that Noesis didn't allow to change default batch export path so I tried a custom approach guided by Gemini AI.
