import subprocess

def run_cmd(cmd):
    # Implementación segura sin shell=True
    if isinstance(cmd, str):
        cmd = cmd.split()
    return subprocess.check_output(cmd, shell=False).decode().strip()
