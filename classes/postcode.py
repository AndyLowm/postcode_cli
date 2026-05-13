import os 
import requests

class Postcode():
    def __init__(self, postcode: str) -> None:
        """ Initialize class """
        if not postcode:
            raise ValueError("Postcode cannot be blank")
        if not isinstance(postcode, str):
            raise ValueError("Postcode must be a string")
        if isinstance(postcode, str):
            postcode = postcode.lower().replace(" ", "")

        self.postcode = postcode
        self.info = {}
        self.postcode_keys = []
        self.created = True

    def __str__(self) -> str:
        """ Prints Postcode """
        return f"\npostcode: {self.postcode.upper()}"
    
    def get_data(self) -> None:
        """ collects the data from the api """
        postcode = self.postcode 
        BASE_URL = 'https://api.postcodes.io/postcodes/'
        url = BASE_URL + postcode
        
        #collect data from api
        try:
            data = requests.get(url)
            data.raise_for_status()
            self.info = data.json()['result']

        except requests.exceptions.HTTPError as e:
            if data.status_code == 404:
                raise ValueError("Postcode not found")
            raise
        except requests.exceptions.ConnectionError:
            raise ConnectionError('Network connection fault')
        except Exception as e:
            raise Exception(f"unknown error occurred: {e}")
    # Future method
    def get_country(self) -> str:
        if not self.info:
            raise ValueError('Please run get_data() first')
        return self.info['country']

    def get_postcode_keys(self) -> None:
        """ Sets the postcode keys """
        if not self.info:
            raise ValueError("please run get data as no postcode data retrieved")
        self.postcode_keys = list( enumerate(self.info.keys()) )

    def display_postcode_keys(self) -> None:
        """ Prints the post code keys in the terminal """
        if not self.postcode_keys:
            raise ValueError("please populate postcode keys with get_postcode_keys function")
        key_list = []
        for i in range(0, len(self.postcode_keys), 3):
            chunk = [ f" {num:<4}-> {key:<30}" for num, key in self.postcode_keys[i:i+3] ]
            key_list.append(chunk)
        print("\n" + "\n".join( " ".join(x) for x in key_list ) )
        return None
    # Future method
    def get_chosen_info(self, target_key: int) -> str:
        """ Retrieves desired info """
        self._check_info_valid()
        if not self.postcode_keys:
            self.get_postcode_keys()
        if isinstance(target_key, int) and 0 <= target_key <= len(self.postcode_keys)-1:
            target_key = self.postcode_keys[target_key][1]
            print(self.info[target_key])
            return self.info[target_key]
        
    def _check_info_valid(self):
        """ Checks if api has populated the info variable """
        if not self.info:
            raise ValueError("please use get_data() to get info")
        