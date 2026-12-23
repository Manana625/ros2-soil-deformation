import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'soil_deformation'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            os.path.join('share', package_name),
            ['package.xml']
        ),
        (
            os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')
        ),
        (
            os.path.join('share', package_name, 'images'),
            [
                file for file in glob('images/*')
                if os.path.isfile(file)
            ]
        ),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='manano',
    maintainer_email='manano@todo.todo',
    description='ROS 2 soil deformation detection prototype',
    license='Apache-2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'sensor_simulator = soil_deformation.sensor_simulator:main',
            'data_logger = soil_deformation.data_logger:main',
            'image_analyzer = soil_deformation.image_analyzer:main',
            'soil_monitor = soil_deformation.soil_monitor:main',
        ],
    },
)
