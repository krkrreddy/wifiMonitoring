import psutil
import time
import csv

def get_network_usage():
    counters = psutil.net_io_counters()
    return counters.bytes_sent, counters.bytes_recv

def monitor_network(log_file='wifi_usage_log.csv', interval=5):
    with open(log_file, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Timestamp', 'Upload_Speed_KBps', 'Download_Speed_KBps', 'Total_Bytes_Sent', 'Total_Bytes_Recv'])
        
        prev_sent, prev_recv = get_network_usage()
        
        try:
            print(f"Monitoring started... logging every {interval} seconds. Press Ctrl+C to stop.")
            while True:
                time.sleep(interval)
                curr_sent, curr_recv = get_network_usage()
                
                upload_speed = (curr_sent - prev_sent) / 1024 / interval  # KB/s
                download_speed = (curr_recv - prev_recv) / 1024 / interval  # KB/s
                
                prev_sent, prev_recv = curr_sent, curr_recv
                
                timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
                writer.writerow([timestamp, f"{upload_speed:.2f}", f"{download_speed:.2f}", curr_sent, curr_recv])
                file.flush()
                
                print(f"[{timestamp}] Upload: {upload_speed:.2f} KB/s | Download: {download_speed:.2f} KB/s")
        
        except KeyboardInterrupt:
            print("\nMonitoring stopped.")

# Example usage
# monitor_network(interval=5)
if __name__ == "__main__":
    monitor_network(interval=5)