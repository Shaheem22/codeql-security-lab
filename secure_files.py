import os

SAFE_DIR = os.path.expanduser('~/codeql-lab/safe_files/')

def read_file():
    filename = input('Enter filename: ')
    safe_name = os.path.basename(filename)          # strips  ../../
    full_path = os.path.join(SAFE_DIR, safe_name)   # builds safe path
    try:
        with open(full_path, 'r') as f:
            print(f.read())
    except FileNotFoundError:
        print('File not found or access denied.')
