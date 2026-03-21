#===(Hardware Notes)==================================================================
'''
Common FIRST Robotics Brushless "Smart" Motor are Falcon 500s and Krakens.
'''
#=====================================================================================

#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
#--------------------------------------------------------------------------------------

import wpilib
import wpilib.drive
from commands2 import Subsystem

from phoenix6 import hardware, controls, signals, utils
from phoenix6.hardware.talon_fx import TalonFX
from phoenix6.signals.spn_enums import NeutralModeValue, InvertedValue
from phoenix6.configs import TalonFXConfiguration
from phoenix6.signals.spn_enums import InvertedValue, NeutralModeValue

#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  brushless_motor_subsystem.py
#   Class name: Should be the same as the file name but CAMEL CASE:  Brushless_Motor_Subsystem
#--------------------------------------------------------------------------------------

class Drivetrain_Subsystem(Subsystem):
    def __init__(self):
        super().__init__()
        self._left_motor: TalonFX = self._left_brushless_motor_config()
        self._left_motor_duty_cycle_out = controls.DutyCycleOut(0.0)
        self._right_motor: TalonFX = self._right_brushless_motor_config()
        self._right_motor_duty_cycle_out = controls.DutyCycleOut(0.0)
        self._robot_drivetrain = wpilib.drive.DifferentialDrive(self._left_motor.set, self._right_motor.set)
        
    def _left_brushless_motor_config(self) -> TalonFX:
        talon = TalonFX(1)    # CAN Number:    Configure with Phoenix Tuner
        config: TalonFXConfiguration = TalonFXConfiguration()
        config.motor_output.neutral_mode = NeutralModeValue.BRAKE
        config.motor_output.inverted = InvertedValue.COUNTER_CLOCKWISE_POSITIVE # (standard)
        talon.configurator.apply(config)
        return talon

    def _right_brushless_motor_config(self) -> TalonFX:
        talon = TalonFX(2)    # CAN Number:    Configure with Phoenix Tuner
        config: TalonFXConfiguration = TalonFXConfiguration()
        config.motor_output.neutral_mode = NeutralModeValue.BRAKE
        config.motor_output.inverted = InvertedValue.CLOCKWISE_POSITIVE #(inverted)
        talon.configurator.apply(config)
        return talon

    def teleop_drive (self, _forward_speed : float, _turn_speed : float) -> None:
        self._robot_drivetrain.arcadeDrive(_forward_speed, _turn_speed)
