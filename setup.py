from setuptools import setup, find_packages

setup(
    name="apistat",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["tabulate", "requests"],
    entry_points={
        "console_scripts": [
            "apistat=cli:main"
        ]
    },
)

 #88e78ff2-b1eb-40fd-8205-6fb5041d0461