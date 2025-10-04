from setuptools import setup, find_packages

setup(
    name="mypackage",
    version="0.1",
    packages=find_packages(exclude=["tests*"]),
    license="MIT",
    description="An example package",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    install_requires=['numpy'],
    url="https://github.com/E-Macharia/mypackage",
    author="Evans Macharia",
    author_email="machariaevans636@gmail.com"
)
