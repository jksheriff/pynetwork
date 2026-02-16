import subprocess
# so this module let us ask window to run ping.exe for us


def ping(host):
    result = subprocess.run(
        ["ping", host], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode == 0:
        print(f"ping to {host} successful! ")
        print(result.stdout.decode())
    else:
        print(f"Ping to {host} failed.")
        print(result.stderr.decode())


host = input("Enter a host to ping:  ")
ping(host)