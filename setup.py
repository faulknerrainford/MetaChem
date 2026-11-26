import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="MetaChem",
    version="0.0.1",
    author="Penn Rainford",
    author_email="penn.rainford@york.ac.uk",
    description="The implemented MetaChem framework",
    long_description= long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/faulknerrainford/MetaChem",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
