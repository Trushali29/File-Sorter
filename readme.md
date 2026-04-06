## <center>  File Sorting Program  </center>

A file sorter program in which all the files are moved into their respective folder based on their extension type. 

### The Strategy: Map and Move
The core logic involves identifying a file's extension and matching it to a destination folder.

**Mapping:** Create a dictionary where keys are file extensions (e.g., .pdf, .jpg) and values are the target folder names (e.g., "Documents", "Images").

**Path Management:** Use pathlib.Path instead of old-school os.path. It treats paths as objects, making it much easier to extract extensions or create new directories.

**The Move:** Use shutil.move(). It’s more robust than os.rename() because it handles moves across different disk partitions automatically. 

This progamme manages you file system by automatically sorting all types of files. A set of extensions are mention in the `extensions_mapping.py` file more can be added if any extension type does not exists. 

The `logs.json` file that helps in keeping the record of file modifications.

`file_sorted.py` consists logic which helps in sorting these file. **Pathlib** module has been used creating and modifying directories, moving files by extracting extensions to destinated folder. **Shutil** module is used to moved files.

## Steps to run the project
1. Dowload the project into zip file and extract it.
2. Change the path in the `file_sorter.py` as per your directory in which the sorting will be done.
3. If any extension type is missing `extensions_mapping.py` file can be modified manually.
4. Run the project in command line (windows) - `cd path_to_dst_folder` then do `python file_sorted.py`.
