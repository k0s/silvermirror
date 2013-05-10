from setuptools import setup, find_packages

version = '0.2'

setup(name='silvermirror',
      version=version,
      description="mirror files across hosts",
      long_description="""\
""",
      classifiers=[], # Get strings from http://pypi.python.org/pypi?%3Aaction=list_classifiers
      keywords='mirror unison',
      author='Jeff Hammel',
      author_email='k0scist@gmail.com',
      url='http://explosivedecompression.net',
      license='GPL',
      packages=find_packages(exclude=['ez_setup', 'examples', 'tests']),
      include_package_data=True,
      zip_safe=False,
      install_requires=[
        'martINI',
        'netifaces',
        'pexpect',
      ],
      extras_require={
        'mirror-hg': [ 'lxml' ],
        },
      entry_points="""
      # -*- Entry points: -*-
      [console_scripts]
      silvermirror = silvermirror.unify:main
      mirror-hg = silvermirror.hg:main [mirror-hg]

      [silvermirror.reflectors]
      unison = silvermirror.unison:unison
      """,
      )
