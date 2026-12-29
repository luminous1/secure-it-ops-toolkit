import argparse, json
from .health import system_health
from .network import resolve, check_port
from .tls import tls_expiry
from .report import incident_report

def main():
    p=argparse.ArgumentParser(prog="secure-it-ops")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("health")
    n=sub.add_parser("network"); n.add_argument("--host",required=True); n.add_argument("--port",type=int,default=443)
    t=sub.add_parser("tls"); t.add_argument("--host",required=True)
    r=sub.add_parser("report"); r.add_argument("--title",required=True); r.add_argument("--severity",default="medium")
    a=p.parse_args()
    if a.cmd=="health": print(json.dumps(system_health(),indent=2))
    elif a.cmd=="network": print(json.dumps({"host":a.host,"addresses":resolve(a.host),"port":a.port,"open":check_port(a.host,a.port)},indent=2))
    elif a.cmd=="tls": print(json.dumps(tls_expiry(a.host),indent=2,default=str))
    elif a.cmd=="report": print(incident_report(a.title,a.severity))

if __name__=="__main__": main()
