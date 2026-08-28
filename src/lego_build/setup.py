import os
from glob import glob

from setuptools import find_packages, setup


package_name = "lego_build"

setup(
    name=package_name,
    version="1.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.launch.py")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Chan Hyeok Kim",
    maintainer_email="Chan-Hyeok-Kim-git@users.noreply.github.com",
    description="ROS 2 controller for HOME-CRAFT LEGO assembly",
    license="MIT",
    entry_points={
        "console_scripts": [
            "homecraft_controller = lego_build.homecraft_controller:main",
        ],
    },
)
