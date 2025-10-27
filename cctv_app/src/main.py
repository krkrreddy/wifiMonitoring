# cctv_local_recorder.py
import subprocess
import datetime
import os
import time
from pathlib import Path
import shutil

class TapoLocalRecorder:
    def __init__(self, camera_rtsp_url, storage_path="C:\\Users\\ravi1\\Development\\wifiMonitoring\\cctv_app\\src\\cctv_recordings", ffmpeg_path="C:\\ffmpeg\\bin\\ffmpeg.exe"):
        self.camera_rtsp_url = camera_rtsp_url

        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
          # locate ffmpeg or use provided path
        self.ffmpeg_path = ffmpeg_path or shutil.which("ffmpeg")
        if not self.ffmpeg_path:
            raise FileNotFoundError("ffmpeg not found. Install ffmpeg and add it to PATH or pass ffmpeg_path to TapoLocalRecorder.")
        
    def start_recording(self, segment_duration=3600):
        """Record video in 1-hour segments"""
        while True:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = self.storage_path / f"recording_{timestamp}.mp4"
            
            # FFmpeg command for recording
            cmd = [
                'ffmpeg',
                '-i', self.camera_rtsp_url,
                '-c', 'copy',
                '-f', 'segment',
                '-segment_time', str(segment_duration),
                '-strftime', '1',
                str(self.storage_path / "recording_%Y-%m-%d_%H-%M-%S.mp4")
            ]
            
            try:
                process = subprocess.Popen(cmd)
                process.wait()
            except Exception as e:
                print(f"Recording error: {e}")
                time.sleep(10)  # Wait before retry
    
    def cleanup_old_recordings(self, retention_days=30):
        """Delete recordings older than retention period"""
        cutoff_time = datetime.datetime.now() - datetime.timedelta(days=retention_days)
        
        for video_file in self.storage_path.glob("*.mp4"):
            if video_file.stat().st_mtime < cutoff_time.timestamp():
                video_file.unlink()
                print(f"Deleted old recording: {video_file}")

if __name__ == "__main__":
    # Your Tapo camera RTSP URL
    rtsp_url = ''
    
    recorder = TapoLocalRecorder(rtsp_url)
    
    # Start recording in background
    import threading
    recording_thread = threading.Thread(target=recorder.start_recording)
    recording_thread.start()
    
    # Regular cleanup
    while True:
        time.sleep(86400)  # 24 hours
        recorder.cleanup_old_recordings()