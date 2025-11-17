'''
NAME: SHIVIKA BHAWSAR
ENROLLMENT NO. : 0176CD231134
BATCH: 5
BATCH TIME: 10:30 - 12:10
ASSIGNMENT 2: (student registration system)
'''


students = {}
logged_user = ''
logged = False

def register():
    global students
    print("REGISTRATION PANEL")

    while True:
        username = input("Enter Username:").lower()
        if not username:
            print("Username cannot be empty")
            continue
        if username in students:
            print("Username already exists, please choose another")
        else:
            break

    password = input("Enter Password:").lower()
    fullname = input("Enter Full Name:").lower()
    rollnumber = input("Enter Roll Number:")
    course = input("Enter Course:")
    year = int(input("Enter Year of Study:"))
    email = input("Enter Email Address:")
    phone = int(input("Enter Phone Number:"))
    address = input("Enter Permanent Address:")
    dob = input("Enter Date of Birth (DD/MM/YYYY):")

    students[username] = {
        'password': password,
        'fullname': fullname,
        'rollnumber': rollnumber,
        'course': course,
        'year': year,
        'email': email,
        'phone': phone,
        'address': address,
        'dob': dob,
    }

    print(f"Registration successful for {fullname}")

    main()

def login():
    global logged
    global logged_user
    global students

    if logged:
        print(f"You are already logged in as {logged_user} please log out first")
        main()
        return

    print("\nSTUDENT LOGIN PANEL")
    username = input("Enter Username: ").lower()
    password = input("Enter Password: ").lower()

    if username in students:
        if students[username]['password'] == password:
            logged = True
            logged_user = username
            print(f"Login successful! Welcome {students[username]['fullname']}")
        else:
            print("Incorrect password")
    else:
        print("Username not found")

    main()

def show_profile():
    global logged
    global logged_user
    global students

    if not logged:
        print("login to view your profile")
        main()
        return

    print(f"PROFILE FOR {students[logged_user]['fullname']}:")
    profile = students[logged_user]

    print(f"Username:         {logged_user}")
    print(f"Full Name:        {profile['fullname']}")
    print(f"Roll Number:      {profile['rollnumber']}")
    print(f"Course:           {profile['course']}")
    print(f"Year of Study:    {profile['year']}")
    print(f"Email:            {profile['email']}")
    print(f"Phone:            {profile['phone']}")
    print(f"DOB:              {profile['dob']}")
    print(f"Address:          {profile['address']}")

    main()

def update_profile():
    global logged
    global logged_user
    global students
    if not logged:
        print("login to update your profile")
        main()
        return
    
    print(f"UPDATE PROFILE FOR {students[logged_user]['fullname']}:")
    print('''
    Select field to update:
    1. Password
    2. Email
    3. Phone Number
    4. Address
    5. Back to Main Menu
    ''')

    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == '1':
        new_password = input("Enter new password: ").lower()
        students[logged_user]['password'] = new_password
        print("Password updated successfully")
    elif choice == '2':
        new_email = input("Enter new email: ").lower()
        students[logged_user]['email'] = new_email
        print("Email updated successfully")
    elif choice == '3':
        new_phone = int(input("Enter new phone number: "))
        students[logged_user]['phone'] = new_phone
        print("Phone number updated successfully")
    elif choice == '4':
        new_address = input("Enter new address: ")
        students[logged_user]['address'] = new_address
        print("Address updated successfully")
    elif choice == '5':
        main()
        return
    else:
        print("Invalid choice")

    main()

def logout():
    global logged
    global logged_user

    if logged:
        print(f"Logging out user:{logged_user}")
        logged = False
        logged_user = ''
        print("Logout successful")
    else:
        print("no user is currently logged in")

    main()

def terminate():
    exit()

def main():
    print("Welcome in LNCT")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice, Please select correct option")
        main()
main()