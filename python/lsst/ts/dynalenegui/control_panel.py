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

__all__ = ["ControlPanel"]

from PySide6.QtCore import QDateTime, Qt, QTimer
from PySide6.QtGui import QPalette
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
)

from lsst.ts.guitool import (
    ButtonStatus,
    create_group_box,
    create_label,
    create_radio_indicators,
    set_button,
    update_button_color,
)

from .enums import SystemState
from .model import Model
from .signals import SignalState


class ControlPanel(QWidget):
    """Control panel.

    Parameters
    ----------
    model : `Model`
        Model class.

    Attributes
    ----------
    model : `Model`
        Model class.
    """

    def __init__(self, model: Model) -> None:
        super().__init__()

        self.model = model

        self._labels = {
            "date": create_label(),
            "time": create_label(),
            "system_state": create_label("INITIALIZED"),
            "user_profile": create_label("Operator"),
        }
        self._indicator_state = create_radio_indicators(1)[0]

        self._combo_box_user = QComboBox()
        self._combo_box_user.addItems(["Operator", "Engineer", "Admin"])

        self._button_switch_user = set_button("Switch User", self._callback_switch_user)
        self._button_logout = set_button("Logout", self._callback_logout)

        self.setLayout(self._create_layout())

        self._timer = QTimer(self)
        self._timer.timeout.connect(self._update_clock)
        self._timer.start(1000)
        self._update_clock()

        self._set_signal_state(self.model.reporter.signals["state"])

    def _create_layout(self) -> QVBoxLayout:
        """Create the layout.

        Returns
        -------
        layout : `PySide6.QtWidgets.QVBoxLayout`
            Layout.
        """

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self._create_group_date_time())
        layout.addWidget(self._create_group_summary())
        layout.addWidget(self._button_switch_user)
        layout.addWidget(self._button_logout)

        return layout

    def _create_group_date_time(self) -> QGroupBox:
        """Create the group of date and time.

        Returns
        -------
        `PySide6.QtWidgets.QGroupBox`
            Group.
        """

        layout = QFormLayout()
        layout.setLabelAlignment(Qt.AlignLeft)

        layout.addRow("Date:", self._labels["date"])
        layout.addRow("Time:", self._labels["time"])

        return create_group_box("", layout)

    def _create_group_summary(self) -> QGroupBox:
        """Create the group of summary.

        Returns
        -------
        `PySide6.QtWidgets.QGroupBox`
            Group.
        """

        # System state text + status light, side by side
        status_container = QWidget()
        status_layout = QHBoxLayout(status_container)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)

        status_layout.addWidget(self._labels["system_state"])
        status_layout.addWidget(self._indicator_state)
        status_layout.addStretch()  # Keeps the indicator next to the text

        layout = QFormLayout()
        layout.setLabelAlignment(Qt.AlignLeft)

        layout.addRow("System State:", status_container)
        layout.addRow("User Profile:", self._labels["user_profile"])
        layout.addRow("Users:", self._combo_box_user)

        return create_group_box("Summary", layout)

    def _update_clock(self) -> None:
        """Update the clock."""

        now = QDateTime.currentDateTime()
        self._labels["date"].setText(now.toString("MM/dd/yy"))
        self._labels["time"].setText(now.toString("hh:mm AP"))

    def _callback_switch_user(self) -> None:
        """Callback to switch user profile."""

        user = self._combo_box_user.currentText()
        self._labels["user_profile"].setText(user)
        self.model.log.info(f"Switched user to {user}.")

    def _callback_logout(self) -> None:
        """Callback to logout."""

        self.model.log.info("Logout clicked.")

    def _set_signal_state(self, signal_state: SignalState) -> None:
        """Set the signal state.

        Parameters
        ----------
        signal_state : `SignalState`
            Signal state.
        """

        signal_state.system_state.connect(self._callback_system_state)

    def _callback_system_state(self, state: int) -> None:
        """Callback to update the system state.

        Parameters
        ----------
        state : `int`
            System state.
        """

        system_state = SystemState(state)
        self._labels["system_state"].setText(system_state.name)

        button_status = {
            SystemState.INITIALIZED: ButtonStatus.Default,
            SystemState.CONNECTED: ButtonStatus.Normal,
            SystemState.FAULT: ButtonStatus.Error,
        }[system_state]

        update_button_color(self._indicator_state, QPalette.Base, button_status)
