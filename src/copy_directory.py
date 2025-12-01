import os
import shutil

def copy_directory(source, target):
    shutil.rmtree(os.path.abspath(target))
    os.mkdir(os.path.abspath(target))
    copy_directory_recurse(source, target)

def copy_directory_recurse(source, target):
    contents = os.listdir(source)
    for item in contents:
        rel_source = f"{source}/{item}"
        rel_target = f"{target}/{item}"
        abs_source = os.path.abspath(rel_source)
        abs_target = os.path.abspath(rel_target)
        if os.path.isfile(abs_source):
            shutil.copy(abs_source, abs_target)
        elif os.path.isdir(abs_source):
            os.mkdir(os.path.abspath(rel_target))
            copy_directory(rel_source, rel_target)