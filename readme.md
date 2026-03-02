## First things first:

When using external dependencies (Libraries installed with PIP), it is best to use a python virtual environment (venv)
to create isolated environments and avoid conflicts between projects.

## What is pip?

- "Prefered Installation Program" - package manager for python.
- Downloads and adds to your program, third party libraries from PyPI - Python Package Index

## why use venv?

- When using Pip you don"t want to create version conflicts in your system - so you install dependencies at the projec tlevel.
- Venv is essentially a project level copy of python

### Setting up venv

- in the terminal type 'python -m venv venv' - or 'python - m venv my_venv_folder'
  - this creates a folder named venv containing the isolated environment
- now we have the resources for a virtual environment but we have not activated it yet (so nay installs would still be global)
- Activate the environment with (in windows) 'vanv/Scripts/activate'
- When you are done working in your virtual environment, you can exit it with 'deactivate'

#### Freezing requirements

- You should gitignore your 'venv' folder, but you want to keep track of what needs installed for your program (whatever you pip installed)
  - To do this you use a requirement .txt file. you can create it (while the venv is going) with 'pip freeze > requirements.txt'
    - This will create a 'requirements.txt' file.

#### Installing requirements.txt

- If you pull your project down from github or other source control, you will need to create the virtual environment (you should od this), then you can install all dependencies with 'pip install -r requirements.txt'

## PyQT5 - What is it?

- PyQT5 is a popular python library for creating Graphical User Interfaces (GUIs) - pronounced "Gooey"

### Install PyQT5

- 'pip install PyQT5'
- Make sure you are in your virtual environment

### Freeze the requirements.txt

- 'pip freeze > requirements.txt'
