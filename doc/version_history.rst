.. py:currentmodule:: lsst.ts.dynalenegui

.. _lsst.ts.dynalenegui-version_history:

##################
Version History
##################

.. _lsst.ts.dynalenegui-0.5.0:

-------------
0.5.0
-------------

* Add the **Model**, **Reporter**, **Status** and **SignalState** classes, and the **SystemState** enum.
* Show the system state in **ControlPanel** with the indicator of **ts_guitool**, updated by the ``system_state`` signal.
* Remove the stylesheet of **MainWindow**.
* Connect the **Connect** and **Disconnect** actions of the toolbar to **Model**.
* Add the command line option ``-s`` to run the simulation mode (required for now).
* Add the unit tests of **Model** and **Reporter**.

.. _lsst.ts.dynalenegui-0.4.0:

-------------
0.4.0
-------------

* Move the date and time, summary and user profile widgets from **MainWindow** into the new **ControlPanel** widget.
* Add the logging and the command line options ``-v``, ``-d`` and ``--no-logfile``.
* Rename the callbacks of **MainWindow** to ``_callback_*()``.
* Add the unit tests of **ControlPanel** and the application.

.. _lsst.ts.dynalenegui-0.3.0:

-------------
0.3.0
-------------

* Add the ``Jenkinsfile``.
* Add the documentation published to https://ts-dynalenegui.lsst.io.
* Use **Mermaid** for the class diagrams.
* Move the ``version_history.rst`` into the ``doc/`` directory.

.. _lsst.ts.dynalenegui-0.2.0:

-------------
0.2.0
-------------

* Fix the package name in ``setup.py`` and add the ``pyproject.toml``.
* Add **ts_guitool** as a dependency.
* Add the tab classes based on **TabTemplate** and open them from the command list in **MainWindow**.
* Use the ``create_group_box()`` and ``create_label()`` of **ts_guitool** in **MainWindow**.
* Enable the **ruff** and **insert-license** pre-commit hooks.
* Add the unit tests of **MainWindow**.

-------------
0.1.0
-------------

* Initial framework.