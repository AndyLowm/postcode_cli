import unittest
from unittest import mock
from classes.postcode import Postcode
from classes.postcode_manager import PostcodeManager

class TestManager(unittest.TestCase):
    def setUp(self):
        self.home = Postcode('pl99en')
        self.filename = 'test'
        self.manager = PostcodeManager()

    def test_save_to_file(self):
        postcode_obj = mock.Mock()
        postcode_obj.info = {
            "info": {
                "postcode": "PL9 9EN",
                "quality": 1,
                "eastings": 251069,
                "northings": 52858,
                "country": "England",
                "nhs_ha": "South West",
                "longitude": -4.095034,
                "latitude": 50.356727,
                "european_electoral_region": "South West",
                "primary_care_trust": "Plymouth Teaching",
                "region": "South West"
            }
         }
        result = self.manager.save_postcode_to_file(postcode_obj, self.filename)
        self.assertEqual(result, None)