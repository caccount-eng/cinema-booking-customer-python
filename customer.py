def signup():
    while True:
        #this part is for name
        while True:
            name = input("What is your name?\n")
            if name == '':
                print("Error: Name cannot be empty.")
            else:
                break
        #this part is for tpnumber
        while True:
            TPnum = input("What is your TP number?\n")
            TPnum = TPnum.upper()
            if TPnum == '':
                print("Error: TP number cannot be empty.")
            elif TPnum.startswith("TP") and TPnum[2:].isdigit() and len(TPnum)==8:
                break
            else:
                print("Error: TP number must be in format 'TP' followed by numbers.")
        #this part is for phone number
        while True:
            PHONEnum = input("What is your phone number?\n")
            if PHONEnum == '':
                print("Error: Phone number cannot be empty.")
            elif PHONEnum.isdigit():
                break
            else:
                print("Error: Phone number must contain only digits.")
        #this part is for email
        while True:
            email = input("What is your email?\n")
            if email == '':
                print("Error: Email cannot be empty.")
            elif "@" in email:
                break
            else:
                print("Error: Email must contain '@'.")
        #this part is for password 
        while True:
            password = input("What is your password?\n")
            if password == '':
                print("Error: Password cannot be empty.")
            else:
                break
        #after getting all this info i want to add customerID
        try:
            with open("account.txt", "r") as f:
                lines = f.readlines()
                customer_count = len(lines) - 1  
                # Subtract 1 for header
                customer_id = f"C{customer_count + 1}"
                # add back one bcuz of index 
        except FileNotFoundError:
            customer_id = "C1"  # First customer ever
        
        # this will check if there is a account with same info
        try:
            with open("account.txt", 'r') as f:
                header = f.readline()
                for line in f:
                    TPnumb_existing, name_existing, PHONEnum_existing, email_existing, password_existing, customer_id_existing = line.strip().split(",")
                    if TPnum == TPnumb_existing:
                        print("TP number already exists.")
                        return False
                    if email == email_existing:
                        print("Email already exists.")
                        return False
            # if no same info it will just start add info into the txt file
            print("Your account has been created.")
            with open("account.txt", "a") as f:
                f.write(f"{TPnum},{name},{PHONEnum},{email},{password},{customer_id}\n")
            with open("customers.txt", "a") as f:
                f.write(f"{customer_id},{name},{PHONEnum}\n")
            return True
        #if there is no acc.txt file it will make new file and write the info
        except FileNotFoundError:
            customer_id="C1"
            print("Your account has been created.")
            with open("account.txt", "a") as f:
                f.write("TPnumber,Name,PHONEnumber,email,password,CustomerID\n")
                f.write(f"{TPnum},{name},{PHONEnum},{email},{password},{customer_id}\n")
            with open("customers.txt", "a") as f:
                f.write("CustomerID,Name,Contact Number\n")
                f.write(f"{customer_id},{name},{PHONEnum}\n")
            return True
#This part is the login part
def login():
    LOGIN_email = input("What is your email? \n")
    try:
        # it will check if there is any email the same as in the acc.txt
        with open("account.txt", "r") as f:
            next(f)
            for line in f:
                tpnum, name, phone, email, password, customerID= line.strip().split(",")
                if LOGIN_email == email:
                    # after finding the email it will give 3 tries
                    attempts = 4
                    while attempts > 0:
                        LOGIN_password = input("What is the password? \n")
                        if LOGIN_password == password:
                            print(f"\nWelcome, {name}!\n")
                            MAINpage_customer(tpnum, name)
                            return True
                        else:
                            attempts -= 1
                            if attempts >0:
                                print(f"Wrong password. {attempts} attempts remaining.")
                            else:
                                print("Wrong password. No more attempts remaining.")
                                reset_choice = input("Would you like to reset your password? (Y/N)\nSelect: ").upper()
                                if reset_choice == 'Y':
                                    # Password reset with info confirmation
                                    info_attempts = 0
                                    while info_attempts < 3:
                                        confirm_name = input("Please enter your name to confirm: ")
                                        confirm_TPnum = input("Please enter your TP number to confirm: ")
                                            # it will check if info correct or not
                                        if confirm_name == name and confirm_TPnum == tpnum:
                                            new_password = input("Enter your new password: ")
                                            # Update the password in account.txt
                                            users = []
                                            with open("account.txt", "r") as f:
                                                header = f.readline()
                                                users.append(header)
                                                for file_line in f:
                                                    acc_tpnum, acc_name, acc_phone, acc_email, acc_password, acc_customer_id = file_line.strip().split(",")
                                                    if acc_email == LOGIN_email:
                                                        users.append(f"{acc_tpnum},{acc_name},{acc_phone},{acc_email},{new_password},{acc_customer_id}\n")
                                                    else:
                                                        users.append(file_line)
                                            with open("account.txt", "w") as f:
                                                for user in users:
                                                    f.write(user)
                                            print("Password reset successfully! Please login again.")
                                            return False
                                        else:
                                            info_attempts += 1
                                            remaining_info_attempts = 3 - info_attempts
                                            if info_attempts < 3:
                                                print(f"Information does not match. {remaining_info_attempts} attempts remaining.")
                                            else:
                                                print("Too many failed attempts. Returning to main menu.")
                                                return False
                                elif reset_choice == 'N':
                                    print("Ok, thank you.")
                                    return False
                                else:
                                    print("That is not an option.")
                    return False
        # if there is no email in the acc.txt file
        print("No accounts found. Please sign up first.")
        return False
    except FileNotFoundError:
        print("No accounts found. Please sign up first.")
        return False

def view_movie():
    print("Upcoming Movies")
    with open("movies.txt",'r') as f:
        next(f)
        for line in f:
            movieid, title, showtime, hall, price = line.strip().split(",")
            print(f"{movieid} , {title} , {showtime} , {hall} , RM{price}")


#Book movies
def book_ticket(tpnum):
    # this part is to find the customer id based on tp number
    customer_id = ''
    with open("account.txt", 'r') as account_file:
        next(account_file)
        for account_line in account_file:
            file_tpnum, file_name, file_phone, file_email, file_password, file_customer_id = account_line.strip().split(",")
            if file_tpnum == tpnum:
                customer_id = file_customer_id
                break

    # show the available movies before booking
    view_movie()
    print("To Exit type 1.\n")

    while True:
        choose_movie = input("Please select which movie you would like to watch.\nType Movie ID \nSelect:")
        # check if the input starts with M and followed by number
        if choose_movie[:1] == "M" and choose_movie[1:].isdigit():
            chooseMOVIE_int = int(choose_movie[1:])
            movie_found = False

            with open("movies.txt", 'r') as f:
                next(f)
                for line in f:
                    movieid, title, showtime, hall, price = line.strip().split(",")
                    if int(movieid[1:]) == chooseMOVIE_int:
                        movie_found = True
                        print(f"You have selected {title} at {showtime}. RM{price}")
                        clarifyBOOKING = input("Do you want to proceed? [Y/N]\nSelect: ").upper()

                        if clarifyBOOKING == "Y":
                            try:
                                # this section is to check is there a file for it
                                with open(movieid + ".txt", "r") as seatfile:
                                    seats = seatfile.read().splitlines()
                            except FileNotFoundError:
                                # if no seat file then create new file with all seats open
                                seats = ["ooooo" for _ in range(5)]
                                with open(movieid + ".txt", "w") as seatfile:
                                    seatfile.write("\n".join(seats))

                            # show available seats
                            print("\nAvailable Seats (o=open, x=taken):")
                            print("A", seats[0])
                            print("B", seats[1])
                            print("C", seats[2])
                            print("D", seats[3])
                            print("E", seats[4])

                            # this part is for user to choose which seat they want
                            while True:
                                seat_row = input("Choose row letter (A-E): ").upper()
                                if seat_row not in ['A', 'B', 'C', 'D', 'E']:
                                    print("That is not a valid selection. (eg A,B,C,D,E)")
                                    continue

                                try:
                                    seat_col = int(input("Choose seat number (1-5): "))
                                    if seat_col not in [1, 2, 3, 4, 5]:
                                        print("That is not a valid selection. (eg 1,2,3,4,5)")
                                        continue
                                except ValueError:
                                    print("That is not a valid selection. (eg 1,2,3,4,5)")
                                    continue

                                # change row letter to row number
                                if seat_row == "A":
                                    row_index = 0
                                elif seat_row == "B":
                                    row_index = 1
                                elif seat_row == "C":
                                    row_index = 2
                                elif seat_row == "D":
                                    row_index = 3
                                elif seat_row == "E":
                                    row_index = 4

                                seat_col_index = seat_col - 1

                                # check if seat is still open
                                if seats[row_index][seat_col_index] == "o":
                                    break
                                else:
                                    print("That seat is already taken. Please choose another one.")

                            # mark the seat as taken
                            seats[row_index] = seats[row_index][:seat_col_index] + "x" + seats[row_index][seat_col_index + 1:]
                            with open(movieid + ".txt", "w") as seatfile:
                                seatfile.write("\n".join(seats))

                            # check booking file and make booking id
                            try:
                                with open("Booking.txt", "r") as existing_booking_file:
                                    existing_lines = existing_booking_file.readlines()
                                next_booking_number = len(existing_lines) - 1  
                                # minus header
                                booking_id = f"B{next_booking_number + 1}"
                            except FileNotFoundError:
                                # if no booking file then create one and add header
                                with open("Booking.txt", "w") as new_booking_file:
                                    new_booking_file.write("BookingID,CustomerID,MovieID,SeatNumber,PaymentStatus\n")
                                booking_id = "B1"

                            # write the booking into the file
                            with open("Booking.txt", "a") as booking_file:
                                booking_file.write(f"{booking_id},{customer_id},{movieid},{seat_row}{seat_col},Unpaid\n")

                            print("Ticket booked successfully.")
                            return

                        elif clarifyBOOKING == "N":
                            print("Booking is cancelled.")
                            break

                # if user type movie id that doesn’t exist
                if not movie_found:
                    print("That is not an option.")

        elif choose_movie == "1":
            print("Thank you.")
            break
        else:
            print("That is not a selection.")


#Cancel booking
def cancel_ticket(tpnum):
    customer_id = ''
    with open("account.txt",'r') as account_file:
        next(account_file)
        for account_line in account_file:
            file_tpnum, file_name, file_phone, file_email, file_password, file_customer_id = account_line.strip().split(",")
            if file_tpnum == tpnum:
                customer_id=file_customer_id
                break
    while True:
        try:
            with open("Booking.txt", "r") as booking_file:
                header = booking_file.readline()
                all_bookings = booking_file.readlines()
            # it check which line customer got book
            customer_bookings = []
            for booking_line in all_bookings:
                booking_data = booking_line.strip().split(",")
                if booking_data[1] == customer_id:
                    customer_bookings.append(booking_line.strip())

            # see if customer got booking or not
            if not customer_bookings:
                print("You have no bookings.")
                break

            print("\nYour Bookings:")
            for i in range(len(customer_bookings)):
                booking_entry = customer_bookings[i]
                booking_index = i + 1  # Start from 1 instead of 0
                booking_id, customer_id, movie_id, seat_number, payment_status = booking_entry.split(",")
                # it open the movies.txt file because it onlyb knows the movieid and nothing else so it need extract from the file the info 
                with open("movies.txt", "r") as movie_file:
                    next(movie_file)
                    # Skip header
                    for movie_line in movie_file:
                        movie_data_id, movie_data_title, movie_data_showtime, movie_data_hall, movie_data_price = movie_line.strip().split(",")
                        if movie_data_id == movie_id:
                            movie_title = movie_data_title
                            movie_showtime = movie_data_showtime
                            break
                print(f"Ticket {booking_index}: [{movie_id},{movie_title},{movie_showtime},{seat_number},{payment_status}]")
            print("\nWhich movie would you like to cancel booking? (eg 1,2,3...)")
            print("Enter 0 to go back to main menu")
            while True:
                #i needa check if the info they type is real or not
                try:
                    user_choice = int(input("Select: "))
                    break
                except ValueError:
                    print("Please enter a valid number. (eg 1,2,3...)")
            if user_choice == 0:
                break
                
            user_choice_index = user_choice - 1
            #i minus 1 bcuz the index is  0123 but the user choice is 1234 so tat why minus 1 
            if 0 <= user_choice_index < len(customer_bookings):
                selected_booking = customer_bookings[user_choice_index]
                booking_id, customer_id, movie_id, seat_number, payment_status = selected_booking.split(",")
                
                clarify_cancel = input(f"Are you sure you want to cancel your booking? [Y/N]: ").upper()
                if clarify_cancel == "Y":

                    seat_row_letter = seat_number[0]
                    seat_column_number = int(seat_number[1:])
                    #i minus this bcuz to find the column bcuz customer see 123 and the code see 012 
                    seat_column_index = seat_column_number - 1
                    with open(movie_id + ".txt", "r") as seating_file:
                        seating_table = seating_file.read().splitlines()
                    #i do this A = 0 becuz i want to make the thing into index to see the row number 
                    if seat_row_letter == "A": 
                        row_index = 0
                    elif seat_row_letter == "B": 
                        row_index = 1
                    elif seat_row_letter == "C": 
                        row_index = 2
                    elif seat_row_letter == "D": 
                        row_index = 3
                    elif seat_row_letter == "E": 
                        row_index = 4
                    seat_row_data = list(seating_table[row_index])
                    #seating_table[row_index] this thing is to find which row is that
                    #it oso make the list into this ['o','x','o','x','o']
                    seat_row_data[seat_column_index] = "o"
                    seating_table[row_index] = "".join(seat_row_data)
                    with open(movie_id + ".txt", "w") as seating_file:
                        seating_file.write("\n".join(seating_table))
                    with open("Booking.txt", "w") as booking_file:
                        booking_file.write(header)
                        for booking_line in all_bookings:
                            if booking_line.strip() != selected_booking:
                                booking_file.write(booking_line)
                    print("Your ticket has been cancelled.\n")
                elif clarify_cancel == 'N':
                    print("Cancellation aborted.")
                    break
                else:
                    print("That is not a selection.")
                    continue
            else:
                print("That is not an option.")
        except FileNotFoundError:
            print("There are no Bookings.\n")
            break

def view_booking_history(tpnum):
    customer_id = ''
    with open("account.txt",'r') as account_file:
        next(account_file)
        for account_line in account_file:
            file_tpnum, file_name, file_phone, file_email, file_password, file_customer_id = account_line.strip().split(",")
            if file_tpnum == tpnum:
                customer_id=file_customer_id
                break
    try:
        with open("Booking.txt","r") as booking_file:
            next(booking_file)
            booking_count = 0
            print("Booked Movies\nTicket Number, Movie Title, Seat Number, Show Time")
            for booking_line in booking_file:
                BookingID, CustomerID, MovieID, SeatNumber, PaymentStatus = booking_line.strip().split(",")
                if CustomerID == customer_id:
                    try:
                        with open("movies.txt", "r") as movie_file:
                            next(movie_file)
                            for movie_line in movie_file:
                                movie_id, title, showtime, hall, price = movie_line.strip().split(",")
                                if movie_id == MovieID:
                                    booking_count += 1
                                    print(f"Ticket {booking_count}: {title}, {SeatNumber}, {showtime}")
                                    break
                    except FileNotFoundError:
                        print(f"Ticket {booking_count + 1}: Movie details not found, {SeatNumber}")
            if booking_count == 0:
                print("No booking history found.\n")
    except FileNotFoundError:
        print("No booking history found.\n")

def update_account(tpnum):
    with open("account.txt","r") as f:
        next(f)
        lines = f.readlines()
    updated = ["TPnumber,Name,PHONEnumber,email,password,CustomerID\n"]
    for line in lines:
        file_tpnum, file_name, file_phone, file_email, file_password, file_customer_id = line.strip().split(",")
        if file_tpnum == tpnum:
            print(f"\nCurrent Account Details:\nName: {file_name}\nTP Number: {file_tpnum}\nPhone: {file_phone}\nEmail: {file_email}\nPassword: {file_password}\n")
            print("Update Account Details (Leave blank if you want to keep the info)")
            # this is the phone number update
            while True:
                new_phone = input("What is your new phone number?\n")
                if new_phone == "":
                    new_phone = file_phone
                    break
                elif new_phone.isdigit():
                    break
                else:
                    print("Error: Phone number must contain only digits.")
            # this is email update
            while True:
                new_email = input("What is your new email?\n")
                if new_email == "":
                    new_email = file_email
                    break
                elif "@" in new_email:
                    break
                else:
                    print("Error: Email must contain '@'.")
            # this is for password update
            new_password = input("What is your new password?\n")
            if new_password == "":
                new_password = file_password
            updated.append(f"{file_tpnum},{file_name},{new_phone},{new_email},{new_password},{file_customer_id}\n")
        else:
            updated.append(line)
    
    with open("account.txt","w") as f:
        f.writelines(updated)
    print("Account updated.")

def MAINpage_customer(tpnum,name):
    while True:
        print(f"Main Page {name}\n1) View Movies\n2) Book Ticket\n3) Cancel Movie Booking\n4) Booking History\n5) Update account details\n6) Log Out")
        choice = input("Select: ")
        if choice == "1":
            view_movie()
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        elif choice == "2":
            book_ticket(tpnum)
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        elif choice == "3":
            cancel_ticket(tpnum)
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        elif choice == "4":
            view_booking_history(tpnum)
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        elif choice == "5":
            update_account(tpnum)
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        elif choice == "6":
            print(f"Thank you {name}.")
            break
#ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss
        else:
            print("It is not an option.")

while True:
    try:
        n=int(input("1) Sign Up\n2) Login\n3) Exit\nSelect:"))
        if n==1:
            signup()
        elif n==2:
            login()
        elif n==3:
            print("Bye and thank you.")
            break
        else:
            print("That is not a selection.")
    except ValueError:
        print("Please enter a valid number. (eg 1,2,3...)\n")
