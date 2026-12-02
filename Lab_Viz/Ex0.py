import importlib.util

def check_package_installed(package_name):
    spec = importlib.util.find_spec(package_name)
    return spec is not None

packages = ["scipy", "statsmodels", "matplotlib"]

for package in packages:
    if check_package_installed(package):
        print(f"{package} is installed.")
    else:
        print(f"{package} is not installed.")