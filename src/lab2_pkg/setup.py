from setuptools import find_packages, setup

package_name = 'lab2_pkg'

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
    maintainer='11',
    maintainer_email='kiritoonell@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'even_printer = lab2_pkg.scripts.even_printer:main',
            'overflow_listener = lab2_pkg.scripts.overflow_messenger:main'
        ],
    },
)
