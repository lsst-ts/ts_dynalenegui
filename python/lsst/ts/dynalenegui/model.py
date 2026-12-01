# This file is part of ts_dynalenegui.
#
# Developed for the Vera C. Rubin Observatory Telescope and Site Systems.
# This product includes software developed by the LSST Project
# (https://www.lsst.org).
# See the COPYRIGHT file at the top-level directory of this distribution
# for details of code ownership.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

__all__ = ["Model"]

import logging

from .enums import SystemState
from .reporter import Reporter


class Model:
    """Model class of the application.

    Parameters
    ----------
    log : `logging.Logger`
        A logger.
    is_simulation_mode : `bool`, optional
        True if running in simulation mode. (the default is False)

    Attributes
    ----------
    log : `logging.Logger`
        A logger.
    reporter : `Reporter`
        Reporter to report the status of the system.
    """

    def __init__(self, log: logging.Logger, is_simulation_mode: bool = False) -> None:
        self.log = log
        self._is_simulation_mode = is_simulation_mode

        self.reporter = Reporter(log)

    def connect(self) -> None:
        """Connect to the controller.

        Raises
        ------
        RuntimeError
            If not running in simulation mode.
        """

        if self._is_simulation_mode:
            self.log.info("Connected to the controller in simulation mode.")
            self.reporter.report_system_state(SystemState.CONNECTED)
        else:
            raise RuntimeError(
                "Connection to the real controller is not supported yet. Use the simulation mode (-s)."
            )

    def disconnect(self) -> None:
        """Disconnect from the controller.

        This function is safe to call even if the controller is not connected.
        It will simply log a message and report the system state
        as INITIALIZED.
        """

        self.log.info("Disconnected from the controller.")
        self.reporter.report_system_state(SystemState.INITIALIZED)
