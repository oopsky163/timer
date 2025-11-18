# 先停止旧的进程
ps aux | grep "timer.py" | grep -v grep | awk '{print $2}' | xargs kill -9

#同步时间
sudo apt install ntpdate
sudo ntpdate -s ntp.aliyun.com
sudo ntpdate -q ntp.aliyun.com

# 停止播放器
sudo systemctl stop zx_app_player

#启动时间显示
sudo apt update
sudo apt install python3-tk -y
nohup python3 timer.py  > /dev/null 2>&1 &