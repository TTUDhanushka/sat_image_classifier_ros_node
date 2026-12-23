from setuptools import find_packages, setup

package_name = 'sat_image_processing_node'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dhanushka',
    maintainer_email='liyanagedc@gmail.com',
    description='SeeIce optical image classification ROS node. This node peforms semantic segmentation of ice images.',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'sat_image_processing_node = sat_image_processing_node.main:main'
        ],
    },
)
