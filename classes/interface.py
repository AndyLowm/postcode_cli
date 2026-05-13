import os
from classes.postcode_manager import PostcodeManager

class Interface():
    def __init__(self) -> None:
        pass

    def start(self) -> None:
        """ starts the app """
        app_running = True
        manager = PostcodeManager()
        while app_running:
            os.system('clear')
            self.display_main_menu()
            choice = input("\n Please choose option from 1-4: ").strip()

            if choice == '1':
                self.add_postcode_flow(manager)
            elif choice == '2':
                self.remove_postcode_flow(manager)
            elif choice == '3':
                self.save_to_file_flow(manager)
            elif choice == '4':
                print('Ending programme goodbye!')
                app_running = False
            else:
                print("\nInvalid option!")
                input("Press Enter to return to the main menu...")

    def display_main_menu(self) -> None:
        """ builds the main menu """
        menu = { 
            1: "Add Postcode to manager",
            2: "Remove Postcode from manager",
            3: "Save Postcode data to file",
            4: "Exit Programme"
            }
        build_menu = '\n'.join(f"{num:>2} -> {option:>10}" for num, option in menu.items() )
        print('*'*10 + '  Main Menu  ' + '*'*10 + '\n')
        print(build_menu)

    def save_to_file_flow(self, manager: "PostcodeManager"):
        os.system('clear')
        print('*'*40)
        print('\nPlease choose postcode')
        print(manager)
        print('\n' + '*'*40)
        if not manager.entries:
            input('\n No postcodes in Postcode manager hit enter to return to main menu')
            return
        pc = input(f"\nPlease enter postcode that is in list: ")
        cleaned_pc = (
            pc
            .replace(" ", "")
            .replace("-", "")
            .strip()
            .lower()
        )
        filename = input('\nPlease enter a filename to save postcode data in: ')

        target_pc = next((pc for pc in manager.entries if pc.postcode == cleaned_pc), None)
        if not target_pc:
            print('postcode is not found in list')
            input("Hit enter to return to main menu")
            return
        else:
            manager.save_postcode_to_file(target_pc, filename)


    def add_postcode_flow(self, manager: "PostcodeManager"):
        """ handles the flow to create new postcode + add to manager list"""
        os.system('clear')
        print('*'*40)
        print("\nLets Create a New Postcode Instance")
        print("\nOr press 'b' to go back to main menu\n")
        print('*'*40)

        new_postcode = input('\nPlease enter a postcode: ')

        cleaned_new_postcode = (
            new_postcode
            .replace(" ", "")
            .replace("-", "")
            .strip()
            .upper()
        )

        if new_postcode.strip().lower() == 'b':
            return
        
        new_pc = manager.create_postcode(cleaned_new_postcode)

        if new_pc.created:
            manager.add_postcode(new_pc)
            print('-'*40)
            print('Sucessfully Created Postcode Instance and added to manager\n')
            print('-'*40)
            new_pc.get_data()
            print(manager)
            input("\nHit enter to return to main menu")
            return

        else:
            print('Post code was not created or add to manager')
            input('Press enter to return to main menu')
            return

    def remove_postcode_flow(self, manager: "PostcodeManager"):
        """ Flow for removing postcode from manager """
        os.system('clear')
        if not manager.entries:
            print("\nThe Postcode list is currently empty!")
            print("*"*40)
            input("\nHit enter to return to the main menu")
            return
        
        print(manager)
        pc = input("\nPlease enter postcode you wish to remove: ")
        pc_cleaned = (
            pc
            .strip()
            .replace(" ","")
            .replace("-","")
            .lower()
        )

        pc_to_delete = next((pc for pc in manager.entries if pc.postcode == pc_cleaned), None)
        if pc_to_delete:
            manager.remove_postcode(pc_to_delete)
            print(manager)
            input("hit enter to return to main menu")
            return
        else:
            print(f"\nPostcode: {pc.upper()} Not Found In Manager")
            input("\nHit enter to return to main menu")
            return
if __name__ == "__main__":
    app = Interface()
    app.start()
