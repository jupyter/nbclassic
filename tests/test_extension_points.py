"""Tests for nbclassic Jupyter Server extension discovery."""

# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.

import logging

from jupyter_server.extension.utils import get_metadata

import nbclassic
from nbclassic.notebookapp import NotebookApp


def test_jupyter_server_extension_points():
    points = nbclassic._jupyter_server_extension_points()
    assert points == [
        {
            "module": "nbclassic.notebookapp",
            "app": NotebookApp,
            "name": "jupyter-nbclassic",
        }
    ]
    assert nbclassic._jupyter_server_extension_paths() == points


def test_get_metadata_no_missing_extension_points_warning(caplog):
    logger = logging.getLogger("nbclassic.test.extension_points")
    with caplog.at_level(logging.WARNING, logger=logger.name):
        module, extension_points = get_metadata("nbclassic", logger=logger)
    assert module is nbclassic
    assert extension_points == nbclassic._jupyter_server_extension_points()
    assert not caplog.records
