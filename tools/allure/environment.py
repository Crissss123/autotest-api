from config import settings

import platform
import sys

def create_allure_environment_file():

    env_data = settings.model_dump()

    env_data["os_info"]= f"{platform.system()} {platform.release()}"
    env_data["python_version"] = sys.version

    items = [f'{key}={value}' for key, value in env_data.items()]
    properties = '\n'.join(items)

    with open(settings.allure_results_dir.joinpath('environment.properties'), 'w+') as file:
        file.write(properties)