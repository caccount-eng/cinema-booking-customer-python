# Cinema Ticket Booking System (Customer Module)

This was my first ever coding project. I built it in Year 1 Semester 1 of my degree at APU (Introduction to Python Programming), and I had never coded before. It is the customer module of a 4 person group assignment. I used what I learned in class: functions, loops, file handling and input validation. The program uses only functions and text files. No classes and no external libraries.

## My contribution

I built the whole customer module (`customer.py`). The other roles (Ticketing Clerk, Cinema Manager, Technician) were done by my groupmates, so it is not in this repo.

## Features

- Sign up with checks for name, TP number, phone number and email
- Log in, with a password reset if you fail too many times
- View movies that are showing
- Book a ticket by choosing a seat from a seat map
- Cancel a booking (the seat becomes free again)
- View booking history
- Update phone number, email and password
- All data is saved in text files

## How to run

You need Python 3 installed. Open the project folder in a terminal and run:

```
python customer.py
```

The repo has fake sample data so you can try it straight away. You can sign up for a new account, or log in with:

- Email: `test@example.com`
- Password: `testpass`

## Files

|--------------------------| ---------------------------------------------------|
| File                     | What it stores                                     |
|--------------------------| ---------------------------------------------------|
| `customer.py`            | The program                                        |
| `account.txt`            | Login accounts                                     |
| `customers.txt`          | Customer ID, name, phone                           |
| `movies.txt`             | Movie list, showtimes, prices                      |
| `Booking.txt`            | All bookings                                       |
| `M001.txt`, `M...txt`    | Seat map for each movie (`o` = open, `x` = taken)  |
|--------------------------| ---------------------------------------------------|

## Known limitations

- Passwords are saved as plain text. This is fine for a learning project, but not for a real system.
- Booking IDs are made from the number of lines in the file, so they can repeat after a cancellation.
- I plan to rebuild this project in the future with what I have learned since, and compare it with this first version.
