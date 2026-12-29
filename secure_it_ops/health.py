import os, platform, shutil, time

def system_health():
    disk=shutil.disk_usage("/")
    return {"platform":platform.platform(),"python":platform.python_version(),"hostname":platform.node(),"disk_total_gb":round(disk.total/1e9,2),"disk_free_gb":round(disk.free/1e9,2),"disk_used_percent":round(disk.used/disk.total*100,1),"uptime_seconds":int(time.time()-os.stat("/proc/1").st_ctime) if os.path.exists("/proc/1") else None}
