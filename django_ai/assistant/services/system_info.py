import platform, psutil
def get_system_status():
    disk=psutil.disk_usage("/")
    mem=psutil.virtual_memory()
    return {"platform":platform.platform(),"processor":platform.processor() or "Not reported","cpu_percent":psutil.cpu_percent(interval=0.15),"memory_percent":mem.percent,"memory_total_gb":round(mem.total/(1024**3),2),"disk_percent":disk.percent,"disk_free_gb":round(disk.free/(1024**3),2)}
