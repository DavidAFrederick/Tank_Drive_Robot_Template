
#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
#--------------------------------------------------------------------------------------
# 
import wpilib.drive

from commands2 import InstantCommand, Subsystem, Command, cmd
from commands2.button import CommandXboxController


from phoenix6 import controls
from phoenix6 import hardware, controls, signals
from phoenix6.hardware.talon_fx import TalonFX
from phoenix6.controls.follower import Follower
from phoenix6.signals.spn_enums import InvertedValue, NeutralModeValue, ForwardLimitValue, ReverseLimitValue
from phoenix6.configs import TalonFXConfiguration
from phoenix6 import StatusCode

from drivetrain_subsystem import Drivetrain_Subsystem
#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  generic_command.py
#   Class name: Should be the same as the file name but CAMEL CASE:  Generic_Command
#--------------------------------------------------------------------------------------

class DriveTrain_Command(Command):
    def __init__(self, _drivetrain_subsystem: Drivetrain_Subsystem, controller: CommandXboxController):
        super().__init__()
        self._controller = controller
        self._drivetrain_subsystem = _drivetrain_subsystem
        self.addRequirements(self._drivetrain_subsystem)  

    def initialize(self):
        self._forward_speed = self._controller.getLeftY()
        self._turn_speed = self._controller.getLeftX()

    def execute(self):
        self._drivetrain_subsystem.teleop_drive(self._forward_speed, self._turn_speed)
        
    def isFinished(self) -> bool:
        return True

    def end(self, interrupted: bool):
        pass