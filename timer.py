#!/usr/bin/env python3
import tkinter as tk
from datetime import datetime
import socket
import time

class HighPrecisionTimeDisplay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("RK3588 高精度时间显示")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='#0a0a0a')
        
        # 绑定退出快捷键
        self.root.bind('<Escape>', self.quit_app)
        self.root.bind('<Control-c>', self.quit_app)
        self.root.bind('<q>', self.quit_app)
        
        self.running = True
        self.setup_ui()
        self.start_time_loop()
        
    def setup_ui(self):
        # 主容器
        main_frame = tk.Frame(self.root, bg='#0a0a0a')
        main_frame.pack(expand=True, fill='both', padx=50, pady=50)
        
        # 主标题
        self.title_label = tk.Label(
            main_frame, 
            text="当前系统时间",
            font=('Arial', 28, 'bold'),
            fg='#ffffff',
            bg='#0a0a0a'
        )
        self.title_label.pack(pady=20)
        
        # 时间显示区域
        time_frame = tk.Frame(main_frame, bg='#0a0a0a')
        time_frame.pack(pady=30)
        
        # 毫秒级时间显示
        self.time_label = tk.Label(
            time_frame,
            text="00:00:00.000",
            font=('Courier New', 168, 'bold'),
            fg='#00ff88',
            bg='#0a0a0a'
        )
        self.time_label.pack()
        
        # 日期显示
        self.date_label = tk.Label(
            time_frame,
            text="0000年00月00日 星期X",
            font=('Arial', 32),
            fg='#ffaa00',
            bg='#0a0a0a'
        )
        self.date_label.pack(pady=10)
        
        # 信息显示区域
        info_frame = tk.Frame(main_frame, bg='#0a0a0a')
        info_frame.pack(pady=20)
        
        # 设备信息
        self.info_label = tk.Label(
            info_frame,
            text=f"  IP地址: {self.get_ip()}   |   主机名: {socket.gethostname()}",
            font=('Arial', 16),
            fg='#88ccff',
            bg='#0a0a0a'
        )
        self.info_label.pack(pady=5)
        
        # 退出提示
        self.quit_label = tk.Label(
            main_frame,
            text="⏏️ 按 ESC 或 Q 键退出全屏显示",
            font=('Arial', 14),
            fg='#888888',
            bg='#0a0a0a'
        )
        self.quit_label.pack(side=tk.BOTTOM, pady=20)
    
    def get_ip(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "未知"
    
    def update_display(self):
        if not self.running:
            return
            
        now = datetime.now()
        milliseconds = now.microsecond // 1000
        
        # 更新时间显示（包含毫秒）
        time_str = now.strftime("%H:%M:%S") + f".{milliseconds:03d}"
        self.time_label.config(text=time_str)
        
        # 更新日期显示
        weekday_map = ["一", "二", "三", "四", "五", "六", "日"]
        weekday = weekday_map[now.weekday()]
        date_str = now.strftime(f"%Y年%m月%d日 星期{weekday}")
        self.date_label.config(text=date_str)
        
        # 使用after_idle实现更流畅的更新
        self.root.after_idle(self.start_time_loop)
    
    def start_time_loop(self):
        if self.running:
            self.root.after(1, self.update_display)  # 1ms后更新
    
    def quit_app(self, event=None):
        self.running = False
        self.root.quit()
        self.root.destroy()
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = HighPrecisionTimeDisplay()
    app.run()