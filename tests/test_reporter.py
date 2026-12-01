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

from lsst.ts.dynalenegui import Reporter, SystemState

TIMEOUT = 1000


@pytest.fixture
def reporter() -> Reporter:
    return Reporter(logging.getLogger())


def test_init(reporter: Reporter) -> None:
    assert len(reporter.signals) == 1
    assert reporter.status.system_state == SystemState.INITIALIZED


def test_report_default(qtbot: QtBot, reporter: Reporter) -> None:
    with qtbot.waitSignal(reporter.signals["state"].system_state, timeout=TIMEOUT):
        reporter.report_default()


def test_report_system_state(qtbot: QtBot, reporter: Reporter) -> None:
    with qtbot.waitSignal(reporter.signals["state"].system_state, timeout=TIMEOUT):
        reporter.report_system_state(SystemState.CONNECTED)

    assert reporter.status.system_state == SystemState.CONNECTED


def test_report_system_state_no_change(qtbot: QtBot, reporter: Reporter) -> None:
    with qtbot.assertNotEmitted(reporter.signals["state"].system_state):
        reporter.report_system_state(SystemState.INITIALIZED)

    assert reporter.status.system_state == SystemState.INITIALIZED
