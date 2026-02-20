from setuptools import setup

setup(
    name='smellcheck',
    version='0.1',
    packages=['smellcheck'],
    install_requires=[
        'colorama',
    ],
    entry_points={
        'console_scripts': [
            'smellcheck=smellcheck.cli:main',
        ],
    },
    author='Your Name',
    description='Detect code smells like meaningless names and inconsistent naming in Python and Java files.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    python_requires='>=3.6',
)
