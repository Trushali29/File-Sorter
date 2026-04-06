from pathlib import Path
from extensions_mapping import extensions_mappings as ext_map
import shutil
import datetime, json

# base path  - add your folder path in which this file sorting will work  
downloads = Path('C://Users//trush//Downloads')

def files_script(base_path):
    for file in base_path.iterdir():

        # check if it's exists
        if file.is_file():
            file_ext = file.suffix.lower().lstrip('.')
            if file_ext in ext_map:
                print(f'\n\n Moving {file.name} --> {ext_map[file_ext]}')
                move_files(file,base_path, ext_map[file_ext])

            else:
                print(f'{file_ext} does not exists in extension mapping...')
            
def move_files(file_path, base_path, target_folder):
    target_path = Path(base_path / target_folder)
    Path.mkdir(target_path, parents=True, exist_ok=True) 
    try:
        shutil.move(file_path, target_path)
    except Exception as ex:
        print(ex)
    else:
        print('Operation Successful')
        log(file_path.name, target_folder)

def log(filename, target_folder):
    message = {
        "filename":filename,
        "target folder":target_folder,
        "moved timestamp": datetime.datetime.now().isoformat()
    }
    with open('logs.json','a') as file:
        file.write(json.dumps(message) + "\n")
    

files_script(downloads)