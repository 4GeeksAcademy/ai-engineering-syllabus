from bookings import book_seat, cancel_seat
from display import show_free_seats, show_menu, show_room
from room import create_room

room = create_room()
bookings = {}

print("=== Cinema Seat Manager ===")
option = ""
while option != "5":
    show_menu()
    option = input("Choose an option: ")
    if option == "1":
        show_room(room)
    elif option == "2":
        code = input("Seat (for example B7): ").upper()
        customer = input("Customer name: ")
        print(book_seat(room, bookings, code, customer))
    elif option == "3":
        code = input("Seat to cancel: ").upper()
        print(cancel_seat(room, bookings, code))
    elif option == "4":
        show_free_seats(room)
    elif option != "5":
        print("Choose a number from 1 to 5.")
print("Goodbye!")
