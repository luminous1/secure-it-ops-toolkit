import socket

def resolve(host):
    return sorted({x[4][0] for x in socket.getaddrinfo(host,None)})

def check_port(host,port,timeout=3):
    try:
        with socket.create_connection((host,port),timeout=timeout): return True
    except OSError:
        return False
