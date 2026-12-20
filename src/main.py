import os
import subprocess
import sys

SCRIPTS_DIRECTORY = 'src/scripts'
VERSION_STRING = "v3.0.4 (2027)"


def find_conversion_scripts():
    return sorted(
        os.path.join(SCRIPTS_DIRECTORY, file_name)
        for file_name in os.listdir(SCRIPTS_DIRECTORY)
        if file_name.endswith('.py')
    )


def main():
    # Run every script at once, with the same interpreter (and installed packages) as this one
    processes = {
        script: subprocess.Popen([sys.executable, script, VERSION_STRING])
        for script in find_conversion_scripts()
    }
    failed_scripts = [script for script, process in processes.items() if process.wait() != 0]

    if failed_scripts:
        sys.exit('Conversion failed for: ' + ', '.join(failed_scripts))


if __name__ == '__main__':
    main()
