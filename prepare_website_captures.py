import os
import subprocess
import time

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BASE_DIR = r"D:\ANTIGRAVITY files\NOURISH NETWORK"

def capture_page(html_path, output_png):
    abs_html = os.path.abspath(html_path)
    abs_out = os.path.abspath(output_png)
    file_url = "file:///" + abs_html.replace("\\", "/")
    
    cmd = [
        EDGE_PATH,
        "--headless=new",
        f"--screenshot={abs_out}",
        "--window-size=1920,1080",
        "--hide-scrollbars",
        "--virtual-time-budget=2000",
        file_url
    ]
    subprocess.run(cmd, check=True)
    print(f"Captured: {output_png} (Size: {os.path.getsize(abs_out):,} bytes)")

if __name__ == "__main__":
    print("Capturing website screens...")
