import subprocess
# so this module let us ask window to run ping.exe for us
host = input("Enter a host to ping:  ")
subprocess.run(["ping", host])
    