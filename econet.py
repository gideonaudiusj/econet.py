"""
Econet Wireless USSD Simulator
A clean, self-explaning console application.
"""

# Constants
WELCOME = "Welcome to Econet Wireless"
USSD_PROMPT = "Enter a USSD Code (*143#): "
USSD_CODE = "*143#"
TITLE = "PLEASE SELECT"

MAIN_MENU = (
    f"{TITLE}\n"
    "1. USD Bundles\n"
    "2. ZWG Bundles\n"
    "3. Exit\n"
)

SERVICES_MENU = (
    f"{TITLE}\n"
    "1. Check Balance\n"
    "2. My Favourite\n"
    "3. Data Bundles\n"
    "4. Voice Bundles\n"
    "5. SMS Bundles\n"
    "6. Back to Main Menu\n"
)

FAVOURITE_USD = (
    "Your favourite USD services:\n"
    "- Daily Data Bundle (USD 1.00)\n"
    "- Weekly Voice Pack (USD 3.00)\n"
    "- SMS Bulk Pack (USD 2.00)"
)
FAVOURITE_ZWG = (
    "Your favourite ZWG services:\n"
    "- Daily Data Bundle (ZWG 1.00)\n"
    "- Weekly Voice Pack (ZWG 3.00)\n"
    "- SMS Bulk Pack (ZWG 2.00)"
)

# Bundle definitions: (display string, option code, price)
DATA_OPTIONS = [
    ("1. 1GB – $2.00", "1", 2.0),
    ("2. 5GB – $8.00", "2", 8.0),
    ("3. 10GB – $15.00", "3", 15.0)
]

VOICE_OPTIONS = [
    ("1. 100 mins – $3.00", "1", 3.0),
    ("2. 300 mins – $7.00", "2", 7.0),
    ("3. 500 mins – $12.00", "3", 12.0)
]

SMS_OPTIONS = [
    ("1. 50 SMS – $1.00", "1", 1.0),
    ("2. 200 SMS – $3.50", "2", 3.5),
    ("3. 500 SMS – $7.00", "3", 7.0)
]

BUNDLE_PROMPT = "Select bundle (1-3) or 0 to cancel: "
PURCHASE_SUCCESS = "Bundle {} purchased successfully!"
INSUFFICIENT_FUNDS = "Insufficient balance. Bundle purchase failed."
CANCEL_MSG = "Purchase cancelled."

INVALID_OPTION = "Invalid option. Please choose 1–6."
INVALID_USSD = "Invalid USSD code. Try again."
EXIT_MSG = "Thank you for using Econet Wireless. Goodbye!"

# User balances
BALANCES = {"USD": 10.0, "ZWG": 10.0}  # Initial balances

def get_input(prompt):
    # Get user input and exit on 'x'
    user_input = input(prompt)
    if user_input.lower() == 'x':
        print(EXIT_MSG)
        exit()
    return user_input

def get_balance_msg(currency):
    # Return formatted balance message with current balance
    balance = BALANCES[currency]
    symbol = "$" if currency == "USD" else "ZW$"
    return f"Your balance is {symbol}{balance:.2f}, You have 2GB of data and 100 minutes"

def display_welcome():
    #Print welcome message
    print(WELCOME)
    print()

def get_ussd():
    #Prompt for USSD code
    return get_input(USSD_PROMPT)

def handle_main_menu():
    #Display currency selection and handle choices
    while True:
        choice = get_input(MAIN_MENU)

        if choice == "1":
            handle_services_menu("USD")
        elif choice == "2":
            handle_services_menu("ZWG")
        elif choice == "3":
            print(EXIT_MSG)
            exit()
        else:
            print(INVALID_OPTION)
            print()

def handle_services_menu(currency):
    #Display services menu for a given currency
    while True:
        print(f"\n--- {currency} Services ---")
        choice = get_input(SERVICES_MENU)

        if choice == "1":
            print(get_balance_msg(currency))
            print()
        elif choice == "2":
            favourite = FAVOURITE_USD if currency == "USD" else FAVOURITE_ZWG
            print(favourite)
            print()
        elif choice == "3":
            show_bundles("Data", DATA_OPTIONS, currency)
        elif choice == "4":
            show_bundles("Voice", VOICE_OPTIONS, currency)
        elif choice == "5":
            show_bundles("SMS", SMS_OPTIONS, currency)
        elif choice == "6":
            break
        else:
            print(INVALID_OPTION)
            print()

def show_bundles(bundle_type, options, currency):
    #Display a list of bundles and handle purchase with balance check
    header = f"Available {currency} {bundle_type} Bundles:"
    print(header)
    for desc, _, _ in options:
        print(desc)

    choice = get_input(BUNDLE_PROMPT)

    if choice == "0":
        print(CANCEL_MSG)
        print()
        return

    # Find selected option
    selected = None
    for desc, code, price in options:
        if code == choice:
            selected = (desc, code, price)
            break

    if selected is None:
        print(INVALID_OPTION)
        print()
        return

    # Check balance
    balance = BALANCES[currency]
    price = selected[2]

    if balance >= price:
        BALANCES[currency] -= price
        print(PURCHASE_SUCCESS.format(selected[1]))
    else:
        print(INSUFFICIENT_FUNDS)
    print()

def main():
    """Main application loop."""
    display_welcome()

    while True:
        ussd = get_ussd()
        if ussd == USSD_CODE:
            handle_main_menu()
        else:
            print(INVALID_USSD)
            print()

main()