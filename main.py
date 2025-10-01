from hub import light_matrix
from hub import port
import motor as mt
import color_sensor as cs
import color
import runloop
motor_dir = port.D
motor_esq = port.E

sensor_mid = port.C
sensor_esq = port.A
sensor_dir = port.F

cor_linha = color.YELLOW
vel = 500

async def main():
    while True:
        choose_dir()

def choose_dir():
    if cs.color(sensor_mid) == cor_linha:
        mt.run(motor_dir, vel)
        mt.run(motor_esq, -vel)
        return
    if cs.color(sensor_esq) == cor_linha:
        mt.run(motor_dir, vel)
        mt.stop(motor_esq)
        light_matrix.write("esq")
        return
    if cs.color(sensor_dir) == cor_linha:
        mt.run(motor_esq, -vel)
        mt.stop(motor_dir)
        light_matrix.write("dir")
        return
    mt.stop(motor_dir)
    mt.stop(motor_esq)

runloop.run(main())
