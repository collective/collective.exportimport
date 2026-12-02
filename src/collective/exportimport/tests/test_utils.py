# -*- coding: utf-8 -*-
from collective.exportimport.utils import get_distribution_version
from collective.exportimport.utils import is_distribution_installed

import unittest


class TestUtils(unittest.TestCase):
    def test_installed_distribution(self):
        self.assertTrue(is_distribution_installed("plone.api"))
        self.assertIsNotNone(get_distribution_version("plone.api"))

    def test_missing_distribution(self):
        self.assertFalse(is_distribution_installed("does.not.exist"))
        self.assertIsNone(get_distribution_version("does.not.exist"))
