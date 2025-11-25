from setuptools import setup, find_packages

setup(
    name="DevExplainPro",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn",
        "tensorflow",
        "joblib",
        "regex",
        "requests",
        "psutil",
    ],
)
