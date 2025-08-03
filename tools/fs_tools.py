import os
import shutil
import time

def list_files(directory=".", ext=None, name_contains=None, modified_within_days=None):
    try:
        now = time.time()
        result = []

        for fname in os.listdir(directory):
            fpath = os.path.join(directory, fname)
            if not os.path.isfile(fpath):
                continue

            # Extension filter
            if ext and not fname.endswith(ext):
                continue

            # Name substring filter
            if name_contains and name_contains.lower() not in fname.lower():
                continue

            # Modified time filter
            if modified_within_days is not None:
                modified_time = os.path.getmtime(fpath)
                if now - modified_time > (modified_within_days * 86400):  # days to seconds
                    continue

            result.append(fname)

        return result

    except Exception as e:
        return f"❌ Failed to list files: {e}"

def move_file(src, dst):
    try:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.move(src, dst)
        return f"✅ Moved {src} to {dst}"
    except Exception as e:
        return f"❌ Failed to move file: {e}"
