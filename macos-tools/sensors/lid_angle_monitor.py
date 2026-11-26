from pybooklid import LidSensor


with LidSensor() as sensor:
    for angle in sensor.monitor(interval=0):
        x = angle