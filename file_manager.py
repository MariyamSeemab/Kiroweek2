# File manager module - File operations and organization
import os
import re
import shutil
from pathlib import Path


def sanitize_filename(filename: str) -> str:
    """
    Remove unsafe characters from filename to make it filesystem-safe.
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename with unsafe characters removed
    """
    # Remove or replace unsafe characters: / \ : * ? " < > |
    unsafe_chars = r'[/\\:*?"<>|]'
    sanitized = re.sub(unsafe_chars, '_', filename)
    
    # Remove leading/trailing spaces and dots
    sanitized = sanitized.strip('. ')
    
    # Ensure filename is not empty
    if not sanitized:
        sanitized = 'unnamed_file'
    
    return sanitized


def generate_new_filename(original_name: str, subject: str) -> str:
    """
    Generate a descriptive filename with subject prefix.
    
    Args:
        original_name: Original filename
        subject: Detected subject category
        
    Returns:
        New filename in format: Subject_originalname.ext
    """
    # Split filename and extension
    name_parts = os.path.splitext(original_name)
    base_name = name_parts[0]
    extension = name_parts[1]
    
    # Sanitize the base name
    safe_base = sanitize_filename(base_name)
    
    # Create new filename with subject prefix
    new_filename = f"{subject}_{safe_base}{extension}"
    
    return new_filename



def create_subject_folder(subject: str, base_path: str = 'sorted_files') -> str:
    """
    Create a folder for the given subject if it doesn't exist.
    Idempotent - safe to call multiple times.
    
    Args:
        subject: Subject name (Math, Science, History, IoT, English, Uncategorized)
        base_path: Base directory for organized files
        
    Returns:
        Full path to the subject folder
    """
    # Create base path if it doesn't exist
    Path(base_path).mkdir(parents=True, exist_ok=True)
    
    # Create subject folder
    subject_folder = os.path.join(base_path, subject)
    Path(subject_folder).mkdir(parents=True, exist_ok=True)
    
    return subject_folder



def move_file(source_path: str, destination_folder: str, new_filename: str) -> str:
    """
    Move file from source to destination folder with new filename.
    
    Args:
        source_path: Current file path
        destination_folder: Target folder path
        new_filename: New filename for the file
        
    Returns:
        Final path of the moved file
    """
    destination_path = os.path.join(destination_folder, new_filename)
    
    # Handle duplicate filenames by adding a counter
    counter = 1
    base_dest = destination_path
    while os.path.exists(destination_path):
        name_parts = os.path.splitext(base_dest)
        destination_path = f"{name_parts[0]}_{counter}{name_parts[1]}"
        counter += 1
    
    # Move the file
    shutil.move(source_path, destination_path)
    
    return destination_path


def cleanup_temp_file(file_path: str) -> None:
    """
    Remove file from temporary storage.
    
    Args:
        file_path: Path to the temporary file
    """
    if os.path.exists(file_path):
        os.remove(file_path)
