import os
import zipfile
import shutil

def create_project_zip():
    project_dir = os.path.dirname(os.path.abspath(__file__))
    zip_name = "ScoreAhead_GTU_Project_Submission.zip"
    
    # Exclude development junk and compiled binaries
    exclude_dirs = {'.git', '__pycache__', '.venv', 'venv', 'env', '.pytest_cache', '.idea', '.vscode'}
    exclude_exts = {'.pyc', '.pyo', '.pyd', '.zip', '.tmp'}
    
    local_zip = os.path.join(project_dir, zip_name)
    parent_zip = os.path.join(os.path.dirname(project_dir), zip_name)
    desktop_dir = os.path.expanduser(r"~\OneDrive\Desktop")
    if not os.path.exists(desktop_dir):
        desktop_dir = os.path.expanduser(r"~\Desktop")
    desktop_zip = os.path.join(desktop_dir, zip_name)
    
    print(f"Packaging ScoreAhead project from {project_dir}...")
    
    with zipfile.ZipFile(local_zip, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
        for root, dirs, files in os.walk(project_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            for file in sorted(files):
                ext = os.path.splitext(file)[1].lower()
                if ext in exclude_exts or file.endswith('.tmp') or file == zip_name:
                    continue
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, project_dir)
                arcname = os.path.join("ScoreAhead", rel_path)
                zipf.write(file_path, arcname)

    # Verification of generated zip
    with zipfile.ZipFile(local_zip, 'r') as zip_test:
        bad_file = zip_test.testzip()
        file_count = len(zip_test.namelist())
        if bad_file:
            print(f"[ERROR] Corrupted file in zip: {bad_file}")
            return
        print(f"[VERIFIED] ZIP integrity 100% sound. Total files archived: {file_count}")

    # Copy to destination locations
    for target in [parent_zip, desktop_zip]:
        try:
            shutil.copy2(local_zip, target)
            print(f"Copied to: {target}")
        except Exception as e:
            print(f"Notice copying to {target}: {e}")

    file_size_mb = os.path.getsize(local_zip) / (1024 * 1024)
    print(f"\n=======================================================")
    print(f" SUCCESS: ScoreAhead Universal Project Zip Created!")
    print(f" Location 1: {local_zip}")
    print(f" Location 2: {parent_zip}")
    print(f" Location 3: {desktop_zip}")
    print(f" Package Size: {file_size_mb:.2f} MB")
    print(f"=======================================================\n")

if __name__ == "__main__":
    create_project_zip()
