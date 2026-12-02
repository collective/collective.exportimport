# -*- coding: utf-8 -*-
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version


def get_distribution_version(name):
    """Return the version of an installed distribution, or None."""
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def is_distribution_installed(name):
    """Return True if the metadata of a distribution is available."""
    return get_distribution_version(name) is not None
