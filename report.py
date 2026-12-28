from datetime import datetime

def get_scan_time():
	return datetime.now().strftime("%d-%m-%Y %H:%M:%S")

def count_ports(results):
    return len(results)

def count_status(results):
    open_count = 0 
    closed_count = 0
    
    for result in results:
        if result['status'] == "OPEN":
            open_count += 1
        else:
            closed_count += 1
        
        return open_count, closed_count
    