from setuptools import setup, find_packages
setup(
    name="digital_janitor_abhushan",
    version="0.1",
    packages=find_packages(),
    author="Abhushan",
    description="A CLI tool to organize cluttered directories instantly.",
    # ADD THESE NEW LINES:
    url="https://github.com/Abhushan187/digital-janitor",
    project_urls={
        "Bug Tracker": "https://github.com/Abhushan187/digital-janitor/issues",
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    entry_points={
        'console_scripts': [
            'janitor=janitor_pkg.cleaner:main',
        ],
    },

)