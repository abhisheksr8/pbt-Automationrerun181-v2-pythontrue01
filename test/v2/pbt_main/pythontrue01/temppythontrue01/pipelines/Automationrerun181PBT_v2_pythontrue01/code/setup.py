from setuptools import setup, find_packages
setup(
    name = 'Automationrerun181PBT_v2_pythontrue01',
    version = '1.0',
    packages = (
      find_packages(include = ('automationrerun181pbt_v2_pythontrue01*', ))
      + ['prophecy_config_instances.automationrerun181pbt_v2_pythontrue01']
    ),
    package_dir = {
      'prophecy_config_instances.automationrerun181pbt_v2_pythontrue01': 'configs/resources/automationrerun181pbt_v2_pythontrue01'
    },
    package_data = {'prophecy_config_instances.automationrerun181pbt_v2_pythontrue01' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.17'],
    entry_points = {
'console_scripts' : [
'main = automationrerun181pbt_v2_pythontrue01.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
