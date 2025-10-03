class Danish:
    def __init__(self, first_param, second_param):
        # The constructor sets initial values using 'self'
        self.first_attribute = first_param
        self.second_attribute = second_param
        self.user_data = {} # An empty dictionary to store user details

    def create_user(self):
        """
        Gathers user name and email from input and stores it.
        """
        print("Please provide the following user details:")
        user_name = input("Enter user name: ")
        user_email = input("Enter user email: ")

        self.user_data['name'] = user_name
        self.user_data['email'] = user_email
        print(f"\nUser '{user_name}' created successfully with email '{user_email}'.")