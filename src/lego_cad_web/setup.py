import os

from setuptools import find_packages, setup


package_name = "lego_cad_web"
static_files = []
static_root = os.path.join(package_name, "static")

for dirpath, _dirnames, filenames in os.walk(static_root):
    if not filenames:
        continue
    rel_dir = os.path.relpath(dirpath, package_name)
    install_dir = os.path.join("share", package_name, rel_dir)
    static_files.append(
        (install_dir, [os.path.join(dirpath, filename) for filename in filenames])
    )

setup(
    name=package_name,
    version="1.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ]
    + static_files,
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="HOME-CRAFT Team",
    maintainer_email="Chan-Hyeok-Kim-git@users.noreply.github.com",
    description="Browser-based LEGO CAD and ROS 2 center-coordinate publisher",
    license="MIT",
    entry_points={
        "console_scripts": [
            "lego_cad_web = lego_cad_web.web_server_node:main",
        ],
    },
)
