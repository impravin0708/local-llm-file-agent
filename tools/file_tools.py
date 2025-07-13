import os
import shutil
from pathlib import Path

SAFE_ROOT = os.path.expanduser("~")

BLOCKED_PATHS = ["/etc", "/bin", "/System", "/Library", "/usr"]

def is_safe_path(path: str) -> bool:
    abs_path = os.path.abspath(path)
    if not abs_path.startswith(SAFE_ROOT):
        return False
    for blocked in BLOCKED_PATHS:
        if abs_path.startswith(blocked):
            return False
    return True

def change_directory(path: str):
    new_path = os.path.abspath(path)
    if os.path.isdir(new_path) and is_safe_path(new_path):
        os.chdir(new_path)
        return f"Changed directory to {new_path}"
    return f"Invalid or unsafe directory: {path}"

def list_files(path: str = "."):
    full_path = os.path.abspath(path)
    if not is_safe_path(full_path):
        return f"Access denied to path: {path}"
    try:
        return os.listdir(full_path)
    except Exception as e:
        return f"Error listing files: {e}"

def rename_file(old: str, new: str):
    old_path = os.path.abspath(old)
    new_path = os.path.abspath(new)
    if not (is_safe_path(old_path) and is_safe_path(new_path)):
        return "Access denied"
    try:
        os.rename(old_path, new_path)
        return f"Renamed {old} to {new}"
    except Exception as e:
        return f"Error renaming file: {e}"

def move_file(src: str, dst: str):
    src_path = os.path.abspath(src)
    dst_path = os.path.abspath(dst)
    if not (is_safe_path(src_path) and is_safe_path(dst_path)):
        return "Access denied"
    try:
        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        shutil.move(src_path, dst_path)
        return f"Moved {src} to {dst}"
    except Exception as e:
        return f"Error moving file: {e}"
def get_current_directory():
    current_dir = os.getcwd()
    if is_safe_path(current_dir):
        return current_dir
    return "Access denied"

def create_directory(path: str):
    full_path = os.path.abspath(path)
    if not is_safe_path(full_path):
        return "Access denied"
    try:
        os.makedirs(full_path, exist_ok=True)
        return f"Created directory {full_path}"
    except Exception as e:
        return f"Error creating directory: {e}"