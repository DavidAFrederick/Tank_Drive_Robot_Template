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
from commands2 import Subsystem

from phoenix6 import hardware, controls, signals, utils
from phoenix6.hardware.talon_fx import TalonFX
from phoenix6.signals.spn_enums import NeutralModeValue 
from phoenix6.configs import TalonFXConfiguration
from phoenix6 import StatusCode
from phoenix6.signals.spn_enums import InvertedValue, NeutralModeValue

#--(Lesson: Naming Convention)---------------------------------------------------------
#   File names: Should be all LOWER CASE.   example:  brushless_motor_subsystem.py
#   Class name: Should be the same as the file name but CAMEL CASE:  Brushless_Motor_Subsystem
#--------------------------------------------------------------------------------------

class Brushless_Motor_Subsystem(Subsystem):
    def __init__(self):
        super().__init__()
        self._brushless_motor: TalonFX = self.__brushless_motor()
        self._brushless_motor_duty_cycle_out = controls.DutyCycleOut(0.0)

    def __brushless_motor(self) -> TalonFX:
        talon = TalonFX(21)    # CAN Number:    Configure with Phoenix Tuner
        config: TalonFXConfiguration = TalonFXConfiguration()
        config.motor_output.neutral_mode = NeutralModeValue.COAST
        talon.configurator.apply(config)
        return talon

    def spin_brushless_motor(self, speed) -> None:
        self._brushless_motor_duty_cycle_out.output = speed
        self._brushless_motor.set_control(self._brushless_motor_duty_cycle_out)
        print(f"Brushless Motor speed set: {speed}")

    def periodic(self):
        rotor_velocity = self._brushless_motor.get_rotor_velocity()     # Get the _brushless_motor speed
        velocity_value = rotor_velocity.value
        print(f"Brushless Motor Speed:  {velocity_value:6.2f}")
        wpilib.SmartDashboard.putNumber("Brushless Velocity: ", velocity_value)
