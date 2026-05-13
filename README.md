# Postcode CLI managing tool

This CLI application lets you create a postcode instance, retrieve the data from an external api, then manage mutiple postcode instances with the option to save each postcode to a json file.

This serves as a demonstration for seperation of concerns. Three different class were created to:
- Postcode: Create and retrieve the Postcode data
- PostcodeManager: Logic to handle mutiple postcodes and save to file
- Interface: The logic for navigating the application

# Technical Info
- Language Python3 utilizing type hints
- requests module, using 'requests.get' to retrieve postcode data and 'raise_for_status()' to error handle
- Using context manager with to safely open and save new json files

# Installation & Running Locally

1. Clone the repository 
    ``` 
    git clone github.com/reponame 
    cd postcode_cli
    ```
2. Create .venv and activate 
   ``` 
   python3 -m venv .venv 
   source .venv/bin/activate
   ```
3. Install Dependencies
   ```
   pip install -r requirements.txt
   ```
4. Run application
   ```
   python3 main.py
   ```
