import os
import pathlib
import shutil
import glob

list_models = glob.glob ('d:\\Download\\Reexport\\**\\*.model', recursive=True)
for model in list_models:
    model_path = os.path.dirname(model)
    png_model_list = glob.glob (model_path+'\\*.png', recursive=False)
    for png_model in png_model_list:
        png_name = os.path.basename(png_model)
        png_textures = os.path.join(model_path,'textures',png_name)
        if os.path.isfile(png_model) == True :
            os.makedirs(os.path.dirname(png_textures), exist_ok=True)
            shutil.move(png_model, png_textures)
            print('Texture moved')
        else:
            print('Missing texture '+png_model+'\n')
