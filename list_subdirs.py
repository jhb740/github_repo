#!/usr/bin/env python3
"""
Python script to list all subdirectories in /home/jhb

This script scans the /home/jhb directory and displays all subdirectories,
including their full paths and basic information.
"""

import os
import sys
from pathlib import Path


def list_subdirectories(base_path="/home/jhb"):
    """
    List all subdirectories in the specified base path.
    
    Args:
        base_path (str): The directory to scan for subdirectories
        
    Returns:
        list: List of subdirectory paths
    """
    try:
        base_dir = Path(base_path)
        
        # Check if the base directory exists
        if not base_dir.exists():
            print(f"Error: Directory '{base_path}' does not exist.")
            return []
        
        if not base_dir.is_dir():
            print(f"Error: '{base_path}' is not a directory.")
            return []
        
        # Get all subdirectories
        subdirs = []
        
        print(f"Scanning directory: {base_path}")
        print("=" * 50)
        
        for item in base_dir.iterdir():
            if item.is_dir():
                subdirs.append(item)
                
        # Sort subdirectories by name
        subdirs.sort(key=lambda x: x.name.lower())
        
        return subdirs
        
    except PermissionError:
        print(f"Error: Permission denied accessing '{base_path}'")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []


def display_subdirectories(subdirs):
    """
    Display subdirectories in a formatted way.
    
    Args:
        subdirs (list): List of Path objects representing subdirectories
    """
    if not subdirs:
        print("No subdirectories found.")
        return
    
    print(f"Found {len(subdirs)} subdirectories:")
    print("-" * 50)
    
    for i, subdir in enumerate(subdirs, 1):
        try:
            # Get basic info about the directory
            stat_info = subdir.stat()
            size_info = ""
            
            # Try to count items in directory (if accessible)
            try:
                item_count = len(list(subdir.iterdir()))
                size_info = f" ({item_count} items)"
            except PermissionError:
                size_info = " (access denied)"
            except Exception:
                size_info = " (unknown)"
            
            print(f"{i:2d}. {subdir.name}{size_info}")
            print(f"    Full path: {subdir.absolute()}")
            
        except Exception as e:
            print(f"{i:2d}. {subdir.name} (error: {e})")


def main():
    """Main function to execute the directory listing."""
    base_path = "/home/jhb"
    
    # Allow command line argument to override base path
    if len(sys.argv) > 1:
        base_path = sys.argv[1]
    
    print(f"🔍 Listing subdirectories in: {base_path}")
    print()
    
    subdirs = list_subdirectories(base_path)
    display_subdirectories(subdirs)
    
    print()
    print("✨ Scan complete!")


if __name__ == "__main__":
    main()
