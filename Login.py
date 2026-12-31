def login():
    print("======= Login  to IRIBSAS system #######")

    crt_username = "ravi"
    crt_passowrd ="Grace@123"

    attempts = 3
    while attempts > 0:
         username = input("Enter your username: ")
         password = input("Enter your password: ")

         if username ==crt_username and password ==crt_passowrd:
            print ("\nLogin Susscess")
            print("Welcome ",crt_username)
            return True
         else:
            attempts -= 1
            print("Invalid username & Password")
            print("\n Try again")
            print(attempts)
            print ("\n Maximun attemps Reached")
         return False