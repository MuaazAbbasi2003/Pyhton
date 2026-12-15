import subprocess

from handler import returnable


def run_command(command):
    try:
        result = subprocess.run(command, check=False, capture_output=True, text=True)
        return returnable(success=result.returncode == 0, output=result.stdout.strip(), returncode=result.returncode, error=result.stderr.strip())
    except FileNotFoundError as e:
        return returnable( success=False,output= "",returncode= None, error=f"Command not found: {e}")
    except OSError as e:
        return returnable(
            success=False, output="", returncode=None, error= str(e))




