from pathlib import Path
import shutil
import sys
sys.path.append(str(Path.cwd()))

"""
$ python311 scripts/extract_icons_from_kubernetes_community.py
"""

# Define paths
svg_path = Path('resources/community/icons/svg')
target_path = Path.cwd() / 'kubernetes'

# Check if target directory exists, create if not
target_path.mkdir(parents=True, exist_ok=True)

# Find and copy SVG files
for svg_file in svg_path.rglob("*.svg"):
    destination = target_path / svg_file.name
    shutil.copy(svg_file, destination)
    print(f"Copied {svg_file} to {destination}")
