from setuptools import find_packages, setup
from typing import List
from pathlib import Path

def get_requirements(req_path:str)->List[str]:
    '''
    Fnction to return the list of requirements.
    '''
    path = Path(req_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parent / path
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith(("#", "-e "))]

setup(
    name="mlproject",
    version="0.0.1",
    author="Apratim",
    author_email='apratim.bajpai@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt")
)