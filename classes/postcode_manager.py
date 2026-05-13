from classes.postcode import Postcode
import os
import json

class PostcodeManager:
    def __init__(self) -> None:
        self.entries = []

    def __str__(self) -> str:
        if not self.entries:
            return "The postcode list is empty"
        return f"Postcodes currently stored\n{''.join(str(p) for p in self.entries)}"
    
    def create_postcode(self, new_postcode) -> "Postcode":
        return Postcode(new_postcode)
    
    def add_postcode(self, Postcode: "Postcode") -> None:
        self.entries.append(Postcode)
        return
    
    def remove_postcode(self, target_postcode: "Postcode") -> None:
        target = next( (e for e in self.entries if e.postcode == target_postcode.postcode) , None)

        if target:
            self.entries = [e for e in self.entries if e is not target]
            print("*"*40)
            print(f"{target_postcode.postcode.upper()} has been removed")
            print("*"*40)
            return
        else:
            print("Postcode was not found in the list")
            return

    def save_postcode_to_file(self, postcode_obj: "Postcode", filename: str):
        """ logic for saving to json file """
        cleaned_filename = (
            filename
            .replace(' ',"")
            .replace('-',"_")
            .strip()
        )
        if not cleaned_filename.endswith('.json'):
            cleaned_filename += ".json"
        
        try:
            os.makedirs('exports', exist_ok=True)

            with open('exports/' + cleaned_filename, "w") as f:
                json.dump(postcode_obj.info, f, indent=4)
                print("File saved succesfully!")
        except Exception as e:
            raise Exception(f"Error has occured: {e}")
