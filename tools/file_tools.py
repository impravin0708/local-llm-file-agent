import os
import shutil
from pathlib import Path
from docx import Document
import ollama


SAFE_ROOT = os.path.expanduser("~")

BLOCKED_PATHS = ["/etc", "/bin", "/System", "/Library", "/usr"]

def is_safe_path(path: str) -> bool:
    abs_path = os.path.abspath(path)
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
def is_safe_path(path: str) -> bool:
    abs_path = os.path.abspath(path)
    if not abs_path.startswith(SAFE_ROOT):
        return False
    return True

def delete_file(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isfile(abs_path) and is_safe_path(abs_path):
        try:
            os.remove(abs_path)
            return f"File '{path}' deleted successfully."
        except Exception as e:
            return f"Error deleting file: {e}"
    return f"Invalid or unsafe file path: {path}"

def delete_directory(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isdir(abs_path) and is_safe_path(abs_path):
        try:
            shutil.rmtree(abs_path)
            return f"Directory '{path}' deleted successfully."
        except Exception as e:
            return f"Error deleting directory: {e}"
    return f"Invalid or unsafe directory path: {path}"

def get_file_content(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isfile(abs_path) and is_safe_path(abs_path):
        try:
            with open(abs_path, 'r') as file:
                return file.read()
        except Exception as e:
            return f"Error reading file: {e}"
    return f"Invalid or unsafe file path: {path}"

def get_directory_content(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isdir(abs_path) and is_safe_path(abs_path):
        try:
            return os.listdir(abs_path)
        except Exception as e:
            return f"Error listing directory content: {e}"
    return f"Invalid or unsafe directory path: {path}"

def get_file_info(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isfile(abs_path) and is_safe_path(abs_path):
        try:
            file_info = os.stat(abs_path)
            return {
                'size': file_info.st_size,
                'created': file_info.st_ctime,
                'modified': file_info.st_mtime
            }
        except Exception as e:
            return f"Error retrieving file info: {e}"
    return f"Invalid or unsafe file path: {path}"

def get_directory_info(path: str):
    abs_path = os.path.abspath(path)
    if os.path.isdir(abs_path) and is_safe_path(abs_path):
        try:
            dir_info = os.stat(abs_path)
            return {
                'size': sum(os.path.getsize(os.path.join(abs_path, f)) for f in os.listdir(abs_path)),
                'created': dir_info.st_ctime,
                'modified': dir_info.st_mtime
            }
        except Exception as e:
            return f"Error retrieving directory info: {e}"
    return f"Invalid or unsafe directory path: {path}"

def create_requested_file(file_name: str, content: str = ""):
    abs_path = os.path.abspath(file_name)
    if not is_safe_path(abs_path):
        return "Access denied"
    try:
        with open(abs_path, 'w') as file:
            file.write(content)
        return f"File '{file_name}' created successfully."
    except Exception as e:
        return f"Error creating file: {e}"
    

