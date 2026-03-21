
#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
#--------------------------------------------------------------------------------------

from commands2 import InstantCommand, Subsystem, Command, cmd
from commands2.button import CommandXboxController


from phoenix6 import controls
from phoenix6 import hardware, controls, signals
from phoenix6.hardware.talon_fx import TalonFX
from phoenix6.controls.follower import Follower
from phoenix6.signals.spn_enums import InvertedValue, NeutralModeValue, ForwardLimitValue, ReverseLimitValue
from phoenix6.configs import TalonFXConfiguration
from phoenix6 import StatusCode

from brushless_motor_subsystem import Brushless_Motor_Subsystem
#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  generic_command.py
#   Class name: Should be the same as the file name but CAMEL CASE:  Generic_Command
#--------------------------------------------------------------------------------------

class Generic_JoyStick_Command(Command):
    def __init__(self, subsystem: Brushless_Motor_Subsystem, controller: CommandXboxController):
        super().__init__()
        self._controller = controller
        self._subsystem = subsystem
        self.addRequirements(self._subsystem)  

    def initialize(self):
        self._speed = self._controller.getRightY()
        self._subsystem.spin_brushless_motor(self._speed)

    def execute(self):
        pass

    def isFinished(self) -> bool:
        return True

    def end(self, interrupted: bool):
        pass