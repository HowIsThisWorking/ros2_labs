import sys
if sys.prefix == 'C:\\pixi_ws\\.pixi\\envs\\default':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = 'C:\\ros2\\ros2_labs\\lab1\\install\\lab3_pkg'
