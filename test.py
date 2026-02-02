from _typeshed import FileDescriptor
from hub import light_matrix
from hub import port
import motor as mt
import color_sensor as cs
import color
import runloop
motor_dir = port.D
motor_esq = port.E
motor_garra = port.B

sensor_mid = port.C
sensor_esq = port.A
sensor_dir = port.F

cor_linha = color.BLACK
vel = 200
dir_rot = 1
rotacao = vel//10

async def main():
    # while True:
    #    await open_garra();
    #    await close_garra();
    while True:
        await choose_dir()

async def open_garra():
    mt.run_for_degrees(motor_garra, -55, 200);
    await runloop.sleep_ms(1000);
async def close_garra():
    mt.run_for_degrees(motor_garra, 55, 100);
    await runloop.sleep_ms(1000);


reto = False


async def choose_dir():
    global reto

    if cs.color(sensor_esq) == cor_linha:
        virar_carro(1)
        return

    if cs.color(sensor_dir) == cor_linha:
        virar_carro(-1)
        return

    if cs.color(sensor_mid) == cor_linha:
        andar_reto()
        return

    if reto and (cs.color(sensor_dir) != cor_linha) and(cs.color(sensor_esq) != cor_linha):
        for i in range(500):
            if(cs.color(sensor_mid)== cor_linha or cs.color(sensor_dir) == cor_linha or cs.color(sensor_esq) == cor_linha):
                return
            await runloop.sleep_ms(1)
        else:
            await rezona()
    rotation()
def virar_carro(dir):
    global rotacao
    global reto

    mt.run(motor_esq, dir*vel)
    mt.stop(motor_dir)
    rotacao = vel//4

    reto = False

def andar_reto(dir=1):
    global reto
    global rotacao

    mt.run(motor_dir, vel* dir)
    mt.run(motor_esq, -vel* dir)
    rotacao = vel//4
    reto = True
    return

def rotation():
    global rotacao

    light_matrix.write("rotacao")

    mt.run(motor_dir,rotacao*dir_rot)
    mt.run(motor_esq,(vel*dir_rot))
    rotacao += 10
    if(rotacao >= vel):
        rotacao = vel//4



async def rezona():
    andar_reto(-1)
    
# Faz o carro virar de costas

runloop.run(main())
