from pathlib import Path
import zipfile

project_dir = Path(__file__).resolve().parent
zip_path = project_dir.parent / f"{project_dir.name}.zip"

with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
    for path in project_dir.rglob("*"):
        if path == zip_path or ".git" in path.parts or "node_modules" in path.parts or "__pycache__" in path.parts:
            continue
        zf.write(path, arcname=path.relative_to(project_dir.parent))

print(zip_path)
