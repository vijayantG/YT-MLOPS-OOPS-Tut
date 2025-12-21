class chatbook: 

    __user_id = 1 # Static 

    def __init__(self):
        self.id = chatbook.__user_id
        chatbook.__user_id += 1
        self.__name = "Default User" #Encapsulation
        self.username = ""
        self.password = ""
        self.loggedin = False
        # self.menu()

    @staticmethod
    def get_id(self):
        return chatbook.__user_id

    def set_id(val): 
        chatbook.__user_id = val 

# Getter and Setter 
    def get_name(self):
        return self.__name
    
    def set_name(self, value): 
        self.__name = value
    
    def menu(self): 
        user_input = input("""
                           Welcome to chatbook !! How Would You like to Proceed ?
                            1. Press 1 to signup
                            2. Press 2 to signin
                            3. Press 3 to write a post
                            4. Press 4 to message a friend
                            5. Press any aprt from 1,2,3 and 4 key to exit 
                           
                           -> """)
        
        if user_input == "1":
            self.signup()
        elif user_input == "2": 
            self.signin()
        elif user_input == "3" : 
            self.my_Post()
        elif user_input == "4" : 
            self.send_Message()
        else:
            exit()

    def signup(self): 
        email = input("Enter your emial here -> ")
        pwd = input("Enter your password here -> ")
        self.username = email
        self.password = pwd
        print("You have signedup sucessfully !! ")
        print("\n")
        self.menu()

    def signin(self): 
        if self.username == '' and self.password == '':
            print("Please signup first by pressing 1 in menu")
        else: 
            uname = input("Enter your emial here -> ")
            pwd = input("Enter your password here -> ")
            if self.username == uname and self.password== pwd: 
                print("You have signed in sucessfully !!")
                self.loggedin = True
            else:
                print("Plese provide the correct input credentials..")
        print("\n")
        self.menu()


    def my_Post(self):
        if self.loggedin == True:
            txt = input("Write a post here -> ..")
            print(f"following context has been posted ->{txt}")
        else: 
            print("You need to singin first to post")
        print("\n")
        self.menu()

    def send_Message(self):
        if self.loggedin == True:
            txt = input("Enter your message here -> ")
            frnd = input("Whom to send this message ?")
            print(f"Your message has been sent to {frnd}")
        else:
            print("You need to singin first to send message")
        print("\n")
        self.menu()

# obj = chatbook()