from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, hub_menu

hub = PrimeHub()

left_motor=Motor(Port.B,Direction.COUNTERCLOCKWISE)
right_motor=Motor(Port.F,Direction.CLOCKWISE)

motor_d = Motor(Port.D)
motor_c = Motor(Port.C)
    
wheel_diameter=80    
axle_track=137       
    
robot=DriveBase(left_motor,right_motor,wheel_diameter,axle_track)
robot.settings(straight_speed=700,straight_acceleration=600,turn_rate=350,turn_acceleration=350)

def Semilla():
    #Mision semilla
    robot.straight(220,Stop.HOLD)
    robot.turn(46,Stop.HOLD)
    robot.straight(220,Stop.HOLD)
    wait(100)
    motor_d.run_angle(300,33,Stop.HOLD)
    robot.settings(straight_speed=700,straight_acceleration=600)
    robot.straight(-500,Stop.HOLD)

def Dron():
    #Misión dron
    robot.straight(620,Stop.HOLD)
    robot.turn(-41,Stop.HOLD)
    robot.straight(25,Stop.HOLD)
    wait(100)
    robot.straight(35,Stop.HOLD)
    wait(100)
    #robot.straight(1,Stop.HOLD)
    robot.turn(-170,Stop.HOLD)
    wait(100)
    robot.straight(-25,Stop.HOLD)
    robot.turn(30,Stop.HOLD)
    robot.turn(-50,Stop.HOLD)
    wait(100)
    robot.straight(-83,Stop.HOLD)
    robot.turn(30,Stop.HOLD)
    wait(100)
    robot.arc(-200, angle=-125, then=Stop.HOLD)
    robot.turn(60,Stop.HOLD)
    wait(100)
    robot.straight(-650,Stop.HOLD)

def Roca():
    #Misión de la roca
    robot.straight(350,Stop.HOLD)
    robot.turn(-13,Stop.HOLD)
    motor_c.run_angle(500,60,Stop.HOLD)
    robot.straight(-200,Stop.HOLD)

def Raiz_Hojas():
    robot.straight(500,Stop.HOLD)
    robot.turn(40,Stop.HOLD)
    robot.straight(100,Stop.HOLD)
    robot.turn(-50,Stop.HOLD)
    robot.straight(200,Stop.HOLD)
    robot.turn(13,Stop.HOLD)
    motor_d.run_angle(700,90,Stop.HOLD)

def Arbol():
    #Arbol
    robot.straight(280,Stop.HOLD)
    robot.turn(40,Stop.HOLD)
    robot.straight(350,Stop.HOLD)
    #robot.straight(544,Stop.HOLD)
    #wait(50)
    #robot.turn(-42,Stop.HOLD)
    #robot.settings(straight_speed=350,straight_acceleration=300)
    #robot.straight(900,Stop.HOLD)
    #robot.straight(-200,Stop.HOLD)
    #robot.settings(straight_speed=700,straight_acceleration=600)
    
def Semilla2():
    #misión semilla 
    robot.straight(95,Stop.HOLD)
    robot.turn(-43,Stop.HOLD)
    robot.straight(280,Stop.HOLD)
    robot.turn(25,Stop.HOLD)
    robot.straight(-30,Stop.HOLD)
    robot.turn(-45,Stop.HOLD)
    robot.straight(270,Stop.HOLD)
    robot.turn(110,Stop.HOLD)
    robot.straight(35,Stop.HOLD)
    motor_d.run_angle(200,90,Stop.HOLD)
    robot.straight(-50,Stop.HOLD)
    robot.turn(-110,Stop.HOLD)
    robot.straight(-650,Stop.HOLD)

def Ferrocarril():
    #Misión ferrocarril
    robot.settings(straight_speed=350,straight_acceleration=300)
    robot.straight(725,Stop.HOLD)
    motor_c.run_angle(200,-50,Stop.HOLD)
    robot.straight(25,Stop.HOLD)
    motor_c.run_angle(200,50,Stop.HOLD)
    robot.straight(-100,Stop.HOLD)
    robot.stop()
    wait(250)
    robot.straight(100,Stop.HOLD)
    motor_c.run_angle(200,-75,Stop.HOLD)
    robot.straight(-100,Stop.HOLD)

def Puente():
    robot.straight(870,Stop.HOLD)
    robot.turn(-20,Stop.HOLD)
    robot.straight(347,Stop.HOLD)
    robot.turn(34,Stop.HOLD)    
    robot.straight(666,Stop.HOLD)
    robot.turn(22,Stop.HOLD)
    robot.straight(120,Stop.HOLD)

def Arco():
    robot.arc(100, angle=-90, then=Stop.HOLD)

def main(): 
    while True:
        seleccion=hub_menu("1","2","3","4","5","6","7","8","9")
        
        if seleccion=="1":
            hub.light.on(Color.BLUE)
            Dron()

        elif seleccion=="2":
            hub.light.on(Color.BROWN)
            Roca()

        elif seleccion=="3":
            hub.light.on(Color.CYAN)
            Raiz_Hojas()
        
        elif seleccion=="4":
            hub.light.on(Color.GRAY)
            Arbol()

        elif seleccion=="5":
            hub.light.on(Color.GREEN)
            Semilla()

        elif seleccion=="6":
            hub.light.on(Color.ORANGE)
            Semilla2()

        elif seleccion=="7":
            hub.light.on(Color.MAGENTA)
            Ferrocarril()

        elif seleccion=="8":
            hub.light.on(Color.VIOLET)
            Puente()

        elif seleccion=="9":
            Arco()

if __name__ == "__main__":
    main()