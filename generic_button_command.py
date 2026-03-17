#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
#--------------------------------------------------------------------------------------

from commands2 import Command
from dc_motor_subsystem import DC_Motor_Subsystem

#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  generic_command.py
#   Class name: Should be the same as the file name but CAMEL CASE:  Generic_Command
#--------------------------------------------------------------------------------------

class Generic_Button_Command(Command):
    def __init__(self, subsystem: DC_Motor_Subsystem, speed : float): # pass in parameters
        super().__init__()
        self._speed = speed                         # Map input parameters to instance variables
        self._subsystem = subsystem
        self.addRequirements(self._subsystem)  

    def initialize(self):                   # Runs one time when  command is called
        self._subsystem.spin_dc_motor(self._speed)
        print (f"DC Motor speed: {self._speed:5.1f}")

    def execute(self):                      # Runs 50 times per second
        pass

    def isFinished(self) -> bool:           # Returning True Ends command after one pass
        return True

    def end(self, interrupted: bool):
        pass