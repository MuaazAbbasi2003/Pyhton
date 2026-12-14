import subprocess


def run_command(command):

   result= subprocess.run(command, check=False, capture_output=True,text=True)

   return  result
