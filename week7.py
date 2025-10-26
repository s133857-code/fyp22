import pygame
import carla
import logging

pygame.init()
pygame.joystick.init()
pygame.display.set_caption(" Joysticks ")

###2 is not complete
joystick= pygame.joystick.Joystick(0)
joystick.init()


#3
axis= joystick.get_numaxes()
button=joystick.get_numbuttons()
hat=joystick.get_numhats()

#4
axis_steer= 0
axis_throttle= 2
axis_brake= 5

##5
client = carla.Client('localhost', 2000)
world = client.get_world()
client.set_timeout(2.0)

#6
blueprint_library = world.get_blueprint_library()
bp = blueprint_library.find('vehicle.jeep.wrangler_rubicon')
spawn_point = world.get_map().get_spawn_points()[0]
vehicle = world.spawn_actor(bp, spawn_point)
logging.info('spawn car successfully started')

#7
##


#8



