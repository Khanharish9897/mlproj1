from setuptools import setup, find_packages
from typing import List

def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path, "r") as f:
        requirements = f.readlines()
        requirements = [r.strip() for r in requirements]

        if "-e ." in requirements:
            requirements.remove("-e .")

    return requirements


setup(
    name="mlproj1",
    version="1.0.0",
    author="Harish khan",
    packages=find_packages(),   # ✅ THIS is correct
    install_requires=get_requirements("r.txt")  # or requirements.txt
)