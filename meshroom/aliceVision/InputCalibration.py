__version__ = "1.0"

from meshroom.core import desc
from meshroom.core.utils import VERBOSE_LEVEL


def _syncShotSensor(node):
    """If the shot is not cropped, set the shot sensor size to the lens grid sensor size."""
    if node.shotIsCropped.value:
        return
    node.shotSensorWidth.value = node.lensGridSensorWidth.value
    node.shotSensorHeight.value = node.lensGridSensorHeight.value


class InputCalibration(desc.InitNode, desc.InputNode):
    """
Provide the calibration of a camera: the focal length and the sensor sizes used for the lens grid and for the shot.

If "Shot Is Cropped" is disabled, the shot uses the same sensor area as the lens grid:
the shot sensor size is set to the lens grid sensor size and cannot be edited.
"""

    category = "Other"

    inputs = [
        desc.FloatParam(
            name="focalLength",
            label="Focal Length",
            description="Focal length (in mm).",
            value=35.0,
            range=None,
            exposed=True,
        ),
        desc.FloatParam(
            name="lensGridSensorWidth",
            label="Lens Grid Sensor Width",
            description="Width of the sensor area used to shoot the lens grid (in mm).",
            value=36.0,
            range=None,
            exposed=True,
        ),
        desc.FloatParam(
            name="lensGridSensorHeight",
            label="Lens Grid Sensor Height",
            description="Height of the sensor area used to shoot the lens grid (in mm).",
            value=24.0,
            range=None,
            exposed=True,
        ),
        desc.BoolParam(
            name="shotIsCropped",
            label="Shot Is Cropped",
            description="Whether the shot uses a different sensor area than the lens grid.\n"
                        "If disabled, the shot sensor size is set to the lens grid sensor size.",
            value=False,
        ),
        desc.FloatParam(
            name="shotSensorWidth",
            label="Shot Sensor Width",
            description="Width of the sensor area used for the shot (in mm).\n"
                        "Set to the lens grid sensor width if the shot is not cropped.",
            value=36.0,
            range=None,
            exposed=True,
        ),
        desc.FloatParam(
            name="shotSensorHeight",
            label="Shot Sensor Height",
            description="Height of the sensor area used for the shot (in mm).\n"
                        "Set to the lens grid sensor height if the shot is not cropped.",
            value=24.0,
            range=None,
            exposed=True,
        ),
        desc.ChoiceParam(
            name="verboseLevel",
            label="Verbose Level",
            description="Verbosity level (fatal, error, warning, info, debug, trace).",
            values=VERBOSE_LEVEL,
            value="info",
        ),
    ]

    def onNodeCreated(self, node):
        _syncShotSensor(node)

    def onShotIsCroppedChanged(self, node):
        _syncShotSensor(node)

    def onLensGridSensorWidthChanged(self, node):
        _syncShotSensor(node)

    def onLensGridSensorHeightChanged(self, node):
        _syncShotSensor(node)

    # Undo the edits of the shot sensor size while the shot is not cropped
    def onShotSensorWidthChanged(self, node):
        _syncShotSensor(node)

    def onShotSensorHeightChanged(self, node):
        _syncShotSensor(node)
