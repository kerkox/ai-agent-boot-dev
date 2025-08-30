import os 

def is_outside_path_os(target_path, base_path):
    target_path = os.path.abspath(target_path)
    base_path = os.path.abspath(base_path)
    norm_target = os.path.normpath(target_path)
    norm_base = os.path.normpath(base_path)

    return not norm_target.startswith(norm_base + os.sep) and norm_target != norm_base
