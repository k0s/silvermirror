from setuptools import setup, find_packages

version = '0.2.1'

setup(name='silvermirror',
      version=version,
      description="mirror files across hosts",
      long_description="""\
""",
      classifiers=[],
      keywords='mirror unison',
      author='Jeff Hammel',
      author_email='k0scist@gmail.com',
      url='http://k0s.org/hg/silvermirror',
      license='GPL',
      packages=['silvermirror'],
      include_package_data=True,
      zip_safe=False,
      install_requires=[
          'martINI',
          'netifaces',
          'pexpect',
          'python-hglib',
      ],
      entry_points="""
      # -*- Entry points: -*-
      [console_scripts]
      silvermirror = silvermirror.unify:main
      mirror-hg = silvermirror.hg:main

      [silvermirror.reflectors]
      unison = silvermirror.unison:unison
      """,
      )
