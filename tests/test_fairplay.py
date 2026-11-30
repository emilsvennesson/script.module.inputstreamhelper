# -*- coding: utf-8 -*-
# MIT License (see LICENSE.txt or https://opensource.org/licenses/MIT)

# pylint: disable=missing-docstring

import unittest

import inputstreamhelper

xbmc = __import__('xbmc')


class FairPlayTests(unittest.TestCase):

    def setUp(self):
        self.cond_visibility = xbmc.getCondVisibility

    def tearDown(self):
        xbmc.getCondVisibility = self.cond_visibility

    def test_supported(self):
        xbmc.getCondVisibility = lambda string: string == 'System.HasFairPlay'
        for drm in ('fairplay', 'com.apple.fps', 'com.apple.fairplay'):
            is_helper = inputstreamhelper.Helper('hls', drm=drm)
            self.assertTrue(is_helper.check_inputstream())

    def test_unsupported_kodi(self):
        xbmc.getCondVisibility = lambda string: False
        is_helper = inputstreamhelper.Helper('hls', drm='com.apple.fps')
        self.assertFalse(is_helper.check_inputstream())

    def test_unsupported_protocol(self):
        xbmc.getCondVisibility = lambda string: string == 'System.HasFairPlay'
        is_helper = inputstreamhelper.Helper('mpd', drm='com.apple.fps')
        self.assertFalse(is_helper.check_inputstream())


if __name__ == '__main__':
    unittest.main()
