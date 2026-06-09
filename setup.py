from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="dabc-wallet-analyzer",
    version="1.0.0",
    author="Jonathan Carbiere",
    author_email="102275916+jonacarbi@users.noreply.github.com",
    description="Professional analyzer for Drooling Ape Bus Club (DABC) assets in Counterparty wallets",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/jonacarbi/drooler",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    package_data={
        "": ["data/dabc_assets.txt"],
    },
    include_package_data=True,
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "dabc-analyzer=dabc_analyzer.cli:main",
        ],
    },
    keywords="bitcoin counterparty nft blockchain cryptocurrency wallet analysis dabc",
    project_urls={
        "Bug Reports": "https://github.com/jonacarbi/drooler/issues",
        "Source": "https://github.com/jonacarbi/drooler",
        "Documentation": "https://github.com/jonacarbi/drooler/tree/main/docs",
    },
)
