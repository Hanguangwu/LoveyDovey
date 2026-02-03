from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="lovey-dovey",
    version="1.0.0",
    author="Hanguangwu",
    author_email="tianhandiguofuxingren@outlook.com",
    description="A Python library for image filters, sketch generation, and QR code creation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/hanguangwu/lovey-dovey",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Graphics",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=22.0",
            "flake8>=5.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "lovey-dovey=lovey_dovey.cli:main",
        ],
    },
    keywords="image processing, filters, sketch, qr code, opencv, computer vision",
    project_urls={
        "Bug Reports": "https://github.com/hanguangwu/lovey-dovey/issues",
        "Source": "https://github.com/hanguangwu/lovey-dovey",
        "Documentation": "https://lovey-dovey.readthedocs.io/",
    },
)