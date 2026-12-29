import ssl, socket
from datetime import datetime, timezone

def tls_expiry(host,port=443):
    ctx=ssl.create_default_context()
    with socket.create_connection((host,port),timeout=5) as sock:
        with ctx.wrap_socket(sock,server_hostname=host) as ssock:
            cert=ssock.getpeercert()
    expiry=datetime.strptime(cert["notAfter"],"%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    return {"host":host,"expires":expiry.isoformat(),"days_remaining":(expiry-datetime.now(timezone.utc)).days,"issuer":dict(x[0] for x in cert.get("issuer",[]))}
