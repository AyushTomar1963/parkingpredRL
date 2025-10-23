"""
Setup script for RL Experiments package
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rl-experiments",
    version="0.1.0",
    author="Ayush",
    description="Reinforcement Learning algorithms implementation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/RL-experiments",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.10",
    install_requires=[
        "gymnasium[classic-control]>=0.29.1",
        "numpy<2.0",
        "tensorflow>=2.20.0",
        "opencv-python>=4.12.0",
        "matplotlib>=3.7.0",
    ],
)
