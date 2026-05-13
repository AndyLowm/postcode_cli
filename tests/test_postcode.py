import unittest
from unittest import mock
from classes.postcode import Postcode

class TestPostcodes(unittest.TestCase):

    def setUp(self):
        """ Runs before each test """
        self.postcode = 'PL9 9EN'
        self.test_instance = Postcode(self.postcode)
        self.test_instance.info = {'country': 'England'}

    def test_initialization(self):
        self.assertEqual(self.test_instance.postcode, 'pl99en')

    def test_blank_postcode(self):
        with self.assertRaises(ValueError):
            home = Postcode('')

    @mock.patch('requests.get')
    def test_get_data(self, mock_get):
        fake_response = mock.Mock()
        fake_response.status_code = 200
        fake_response.json.return_value = {'result': {'country': 'England'}}

        mock_get.return_value = fake_response

        self.test_instance.get_data()
        self.assertEqual(self.test_instance.get_country(), 'England')

    
    def test_get_country(self):

        self.test_instance.info = {'country' : 'England'}
        self.test_instance.get_country()
        self.assertEqual(self.test_instance.get_country(), 'England')

    def test_display_postcode_keys(self):
        self.test_instance.postcode_keys = [(i, 'Hello') for i in range(20)]
        self.assertEqual(self.test_instance.display_postcode_keys(), None)
    
    def test_get_chosen_info(self):
        self.test_instance.target_key = 1

        self.assertEqual(self.test_instance.get_chosen_info(0), 'England')