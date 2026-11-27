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

import logging

import pytest
from pytestqt.qtbot import QtBot

from lsst.ts.dynalenegui import Model, SystemState

TIMEOUT = 1000


@pytest.fixture
def model() -> Model:
    return Model(logging.getLogger(), is_simulation_mode=True)


def test_init(model: Model) -> None:
    assert model._is_simulation_mode is True
    assert model.reporter.status.system_state == SystemState.INITIALIZED


def test_connect(qtbot: QtBot, model: Model) -> None:
    with qtbot.waitSignal(model.reporter.signals["state"].system_state, timeout=TIMEOUT):
        model.connect()

    assert model.reporter.status.system_state == SystemState.CONNECTED


def test_connect_no_simulation(qtbot: QtBot) -> None:
    model = Model(logging.getLogger())

    with qtbot.assertNotEmitted(model.reporter.signals["state"].system_state):
        model.connect()

    assert model.reporter.status.system_state == SystemState.INITIALIZED


def test_disconnect(qtbot: QtBot, model: Model) -> None:
    model.connect()

    with qtbot.waitSignal(model.reporter.signals["state"].system_state, timeout=TIMEOUT):
        model.disconnect()

    assert model.reporter.status.system_state == SystemState.INITIALIZED


def test_disconnect_without_connect(qtbot: QtBot) -> None:
    model = Model(logging.getLogger())

    with qtbot.assertNotEmitted(model.reporter.signals["state"].system_state):
        model.disconnect()

    assert model.reporter.status.system_state == SystemState.INITIALIZED
