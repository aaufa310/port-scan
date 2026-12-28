from datetime import datetime

def get_scan_time():
	return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def count_ports(results):
    return len(results)
