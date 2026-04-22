from setuptools import setup, find_packages
setup(
    name = 'Automationrerun181PBTNo_v2-pythontrue01',
    version = '1.0',
    packages = find_packages(include = ('automationrerun181pbtno_v2pythontrue01*', )) + ['prophecy_config_instances'],
    package_dir = {'prophecy_config_instances' : 'configs/resources/config'},
    package_data = {'prophecy_config_instances' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.17'],
    entry_points = {
'console_scripts' : [
'main = automationrerun181pbtno_v2pythontrue01.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
