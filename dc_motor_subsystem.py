
#===(Hardware Notes)==================================================================
'''
A common FIRST Robotics Motor is the 775 motor controlled by a Talon SRX Motor controller.
'''
#=====================================================================================

#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
#--------------------------------------------------------------------------------------
from commands2 import Subsystem
from wpilib import SmartDashboard
from phoenix5 import TalonSRX, TalonSRXConfiguration, ControlMode, TalonSRXControlMode

#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  dc_motor_subsystem.py
#   Class name: Should be the same as the file name but CAMEL CASE:  DC_Motor_Subsystem
#--------------------------------------------------------------------------------------


class DC_Motor_Subsystem(Subsystem):
    """
    Class to control the single old style DC motor
    """

    def __init__(self):
        super().__init__()
        self._DC_Motor: TalonSRX = TalonSRX(31)  ## CAN Address (Set with Phoenix Tuner Application)
        self._DC_Motor.configFactoryDefault()

    def spin_dc_motor(self, speed: float) -> None:
        self._DC_Motor.set(TalonSRXControlMode.PercentOutput, speed)

    def stop_motor(self) -> None:
        self._DC_Motor.set(ControlMode.PercentOutput, 0)

    def periodic(self) -> None:
        # SmartDashboard.putNumber("Climber_Speed", self._DC_Motor.getMotorOutputPercent)
        pass
