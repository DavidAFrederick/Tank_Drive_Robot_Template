#--(Lesson: Imports )-----------------------------------------------------------------
# Need to import the WPI libraries 
# Need to import the hardware libraries             
# Need to import any subsystem that is referenced
# Need to import any command that is referenced

# Example Syntax:
#    from filename import classname
#    from folder.filename import classname
#--------------------------------------------------------------------------------------
import wpilib

from commands2.button import CommandXboxController
from dc_motor_subsystem import DC_Motor_Subsystem
from brushless_motor_subsystem import Brushless_Motor_Subsystem
from drivetrain_subsystem import Drivetrain_Subsystem
from generic_joystick_command import Generic_JoyStick_Command
from generic_button_command import Generic_Button_Command
from drivetrain_command import DriveTrain_Command

class RobotContainer:
    """
    This class is where the bulk of the robot should be declared. Since Command-based is a
    "declarative" paradigm, very little robot logic should actually be handled in the :class:`.Robot`
    periodic methods (other than the scheduler calls). Instead, the structure of the robot (including
    subsystems, commands, and button mappings) should be declared here.
    """
    def __init__(self) -> None:
        wpilib.DriverStation.silenceJoystickConnectionWarning(True)

        self._driver_controller = CommandXboxController(0)
        self._dc_motor = DC_Motor_Subsystem()
        self._brushless_motor = Brushless_Motor_Subsystem()
        self._brushless_motor.setDefaultCommand(Generic_JoyStick_Command( self._brushless_motor, self._driver_controller))
        self._drivetrain = Drivetrain_Subsystem()
        self._drivetrain.setDefaultCommand(DriveTrain_Command(self._drivetrain, self._driver_controller))

        # Configure the button bindings
        self.configureButtonBindings()

    def configureButtonBindings(self) -> None:
        """
        Use this method to define your button->command mappings. Buttons can be created by
        instantiating a :GenericHID or one of its subclasses (Joystick or XboxController),
        and then passing it to a JoystickButton.
        """

        self._driver_controller.a().onTrue(Generic_Button_Command(self._dc_motor , 0.5))
        self._driver_controller.b().onTrue(Generic_Button_Command(self._dc_motor , 0.0))


