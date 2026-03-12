import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/felipe/Documents/Robotica/Taller_1/ros2_ws/install/lab1_py_pkg'
