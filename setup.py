from setuptools import setup

requires = [
    'pyramid==1.9.2',
    'pyramid_jinja2==2.7',
    'requests==2.34.2',
    'waitress==3.0.2'
]

setup(
    name='webapp',
    install_requires=requires,
    entry_points="""\
    [paste.app_factory]
    main = webapp:main
    """
)
