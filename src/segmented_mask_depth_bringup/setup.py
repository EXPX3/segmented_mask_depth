from glob import glob

from setuptools import find_packages, setup


package_name = 'segmented_mask_depth_bringup'


setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config/rigs', glob('config/rigs/*.yaml')),
        ('share/' + package_name + '/config/models', glob('config/models/*.yaml')),
    ],
    install_requires=['setuptools', 'PyYAML'],
    zip_safe=True,
    maintainer='gvb',
    maintainer_email='gvb@local',
    description='Profile-driven rig and model selection for the segmented mask plus depth stack.',
    license='Apache-2.0',
    tests_require=['pytest'],
)
