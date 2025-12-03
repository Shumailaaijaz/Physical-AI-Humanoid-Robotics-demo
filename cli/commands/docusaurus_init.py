import os
import subprocess

def init_docusaurus_project(project_name: str, parent_dir: str = "."):
    project_path = os.path.join(parent_dir, project_name)
    if os.path.exists(project_path):
        print(f"Error: Directory {project_path} already exists. Aborting Docusaurus initialization.")
        return

    print(f"Initializing Docusaurus project in {project_path}...")
    try:
        # Docusaurus init command requires npx
        command = ["npx", "--yes", "create-docusaurus@latest", project_name, "classic"]
        print(f"Executing command: {' '.join(command)}")
        result = subprocess.run(
            command,
            cwd=parent_dir, # Run npx in the parent directory so it creates project_name inside it
            check=True,
            capture_output=True, # Capture stdout and stderr
            text=True # Decode stdout/stderr as text
        )
        print(f"npx stdout:\n{result.stdout}")
        print(f"npx stderr:\n{result.stderr}")
        print(f"Docusaurus project '{project_name}' initialized successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error initializing Docusaurus project: {e}")
    except FileNotFoundError:
        print("Error: npx command not found. Please ensure Node.js and npm/npx are installed and in your PATH.")

