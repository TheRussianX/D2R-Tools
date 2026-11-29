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

generate_Noesis_scene_D2R_torso_lod0.py  

tool_custom_batch_process.py
