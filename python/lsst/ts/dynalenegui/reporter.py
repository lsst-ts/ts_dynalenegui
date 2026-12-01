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

__all__ = ["Reporter"]

import logging

from .enums import SystemState
from .signals import SignalState
from .status import Status


class Reporter:
    """Report class to report the system status.

    Parameters
    ----------
    log : `logging.Logger`
        A logger.

    Attributes
    ----------
    log : `logging.Logger`
        A logger.
    status : `Status`
        System status.
    signals : `dict`
        Signals.
    """

    def __init__(self, log: logging.Logger) -> None:
        self.log = log

        self.status = Status()
        self.signals = {"state": SignalState()}

    def report_default(self) -> None:
        """Report the default status."""

        self.signals["state"].system_state.emit(self.status.system_state)

    def report_system_state(self, state: SystemState) -> None:
        """Report the system state.

        Parameters
        ----------
        state : enum `SystemState`
            System state.
        """

        if self.status.system_state != state:
            self.status.system_state = state
            self.signals["state"].system_state.emit(state)
