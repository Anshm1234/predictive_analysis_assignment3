from setuptools import setup, find_packages

setup(
    name='Topsis-Ansh-12345678',
    version='0.1',
    packages=find_packages(),
    install_requires=[
        'pandas',
        'numpy'
    ],
    entry_points={
        'console_scripts': [
            'topsis=topsis_ansh_12345678.topsis:main',
        ],
    },
    author='Ansh',
    description='TOPSIS implementation using Python',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    python_requires='>=3.6',
)
