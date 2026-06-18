#  Rental item base rates (per day) 
KAYAK_RATE = 45.00
CANOE_RATE = 35.00
PADDLEBOARD_RATE = 30.00
BIKE_RATE = 25.00
CAMPING_KIT_RATE = 20.00
#  Surcharges and discounts
PEAK_SURCHARGE = 0.15 # 15% added during peak season
DAMAGE_WAIVER_RATE = 0.10 # 10% of base rental cost
LOYALTY_DISCOUNT = 0.12 # 12% off for loyalty members MULTI_DAY_DISCOUNT = 0.08 # 8% off rentals of 4 or more days TAX_RATE = 0.07 # 7% sales tax
MULTI_DAY_DISCOUNT = 0.08 # 8% off rentals of 4 or more days
TAX_RATE = 0.07 # 7% sales tax
#  Business rules
MIN_RENTAL_DAYS = 1
MAX_RENTAL_DAYS = 14
MIN_PARTY_SIZE = 1
MAX_PARTY_SIZE = 20
MULTI_DAY_THRESHOLD = 4 # Days at or above this qualify for multi-day discount
ID_MIN = 10000 # Minimum rental ID number
ID_MAX = 99999 # Maximum rental ID number

import random

def get_customer_name():
    first = input('Enter Your First Name: ')
    last = input('Enter Your Last Name: ')
    return first, last
def build_full_name(first, last):
    full_name = first + " " + last
    return full_name
def get_party_size():
    size = int(input("Enter party size: "))
    while size < MIN_PARTY_SIZE or size > MAX_PARTY_SIZE:
        print("Invalid Party Size")
        size = int(input("Enter Party Size: "))
    return size
def get_yes_no(prompt):
    answer = input(prompt)
    while answer != 'y' and answer != 'n':
        print("Please enter y or n.")
        answer = input(prompt)
    return answer.lower()

def generate_rental_id():
   rental_id = random.randint(ID_MIN, ID_MAX)
   return rental_id
def display_checkin_header(rental_id, full_name, party_size, is_loyalty, is_peak):

    print("=" * 45)
    print("RIDGELINE OUTDOOR EQUIPMENT RENTALS".center(45))
    print("Customer Check-In - Stage 1".center(45))
    print("=" * 45)
    print(f"Rental ID: {rental_id}")
    print(f"Guest: {full_name}")
    print(f"Party Size: {party_size}")
    print(f"Loyalty: {'Yes' if is_loyalty else 'No'}")
    print(f"Peak Season: {'Yes' if is_peak else 'No'}")
    print("=" * 45)

def main():
    first, last = get_customer_name()
    full_name = build_full_name(first, last)
    size = get_party_size()
    is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
    is_peak = get_yes_no("Peak Season? (y/n): ")
    rental_id = generate_rental_id()
    display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)


## Stage 2
def display_equipment_menu():
    print("=" * 60)
    print(" Equipment Selection")
    print("=" * 60)
    print(f"1)  Kayak ${KAYAK_RATE:.2f}/day")
    print(f"2)  Canoe ${CANOE_RATE:.2f}/day")
    print(f"3)  Paddleboard ${PADDLEBOARD_RATE:.2f}/day")
    print(f"4)  Bike ${BIKE_RATE:.2f}/day")
    print(f"5)  Camping Kit ${CAMPING_KIT_RATE:.2f}/day")

def get_equipment_name(choice):
    if choice == 1:
        return "Kayak"
    elif choice == 2:
        return "Canoe"
    elif choice == 3:
        return "Paddleboard"
    elif choice == 4:
        return "Bike"
    elif choice == 5:
        return "Camping Kit"
    else:
        return "Unknown"
    
def get_equipment_choice():
    choice = int(input("Select equipment (1-5): "))
    while choice < 1 or choice > 5:
        print("Invalid choice.")
        choice = int(input("Select equipment (1-5): "))
    return choice    

def get_base_rate(choice):
    if choice == 1:
        return KAYAK_RATE
    elif choice == 2:
        return CANOE_RATE
    elif choice == 3:
        return PADDLEBOARD_RATE
    elif choice == 4:
        return BIKE_RATE
    elif choice == 5:
        return CAMPING_KIT_RATE
    else:
        return 0.0

def check_damage_waiver():
    answer = get_yes_no("Would You Like the Damage Waiver? (y/n): ")
    return answer == 'y'
def display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty):
    print("-" * 45)
    print(f" Selected: {equipment_name}")
    print(f" Base Rate: ${base_rate:.2f}/day")
    print(f" Peak Season Surcharge (15%): {'Yes' if is_peak else 'No'}")
    print(f" Damage Waiver (10%): {'Yes' if wants_waiver else 'No'}")
    print(f" Loyalty Discount (12%): {'Yes' if is_loyalty else 'No'}")
    print("=" * 45)

def main():
    first, last = get_customer_name()
    full_name = build_full_name(first, last)
    size = get_party_size()
    is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
    is_peak = get_yes_no("Peak Season? (y/n): ")
    rental_id = generate_rental_id()
    display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)
    display_equipment_menu()
    choice = get_equipment_choice()
    equipment_name = get_equipment_name(choice)
    base_rate = get_base_rate(choice)
    wants_waiver = check_damage_waiver()
    display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty)


## Stage 3
def get_rental_days():
    rental_days = int(input("Enter Rental Days: "))
    while rental_days < MIN_RENTAL_DAYS or rental_days > MAX_RENTAL_DAYS:
        print("Invalid Rental Days ")
        rental_days = int(input("Enter Rental Days: "))
    return rental_days

def is_multi_day(days):
    flag = False
    if days >= MULTI_DAY_THRESHOLD:
        flag = True
    return flag

def calculate_base_cost(base_rate, days):
    return base_rate * days

def calculate_peak_surcharge(base_cost, is_peak):
    if is_peak:
        return base_cost * PEAK_SURCHARGE
    else:
        return 0.0

def calculate_damage_waiver(base_cost, wants_waiver):
    if wants_waiver:
        return DAMAGE_WAIVER_RATE * base_cost
    else:
        return 0.0

def calculate_loyalty_discount(base_cost, is_loyalty):
    if is_loyalty:
        return LOYALTY_DISCOUNT * base_cost
    else:
        return 0.0

def calculate_multi_day_discount(base_cost, multi_day):
    if multi_day:
        return MULTI_DAY_DISCOUNT * base_cost
    else:
        return 0.0

def calculate_tax(subtotal):
    return subtotal * TAX_RATE

def calculate_rental_total(base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, tax):
    return base_cost + peak_surcharge + waiver_cost - loyalty_disc - multi_disc + tax

def display_cost_breakdown(days, multi_day, base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, subtotal, tax, rental_total):
    print("=" * 60)
    print("  Rental Duration and Cost Breakdown")
    print("=" * 60)
    print(f"  Rental Days: {days}")
    print(f"  Multi-Day Discount (8%): {'Yes' if multi_day else 'No'}")
    print(f"  Base Rental Cost: ${base_cost:.2f}")
    print(f"  Peak Surcharge (15%): ${peak_surcharge:.2f}")
    print(f"  Damage Waiver (10%): ${waiver_cost:.2f}")
    print(f"  Loyalty Discount (12%): -${loyalty_disc:.2f}")
    print(f"  Multi-Day Discount (8%): -${multi_disc:.2f}")
    print("." * 60)
    print(f"  Subtotal: ${subtotal:.2f}")
    print(f"  Tax (7%): ${tax:.2f}")
    print("." * 60)
    print(f"  RENTAL TOTAL: ${rental_total:.2f}")
    print("=" * 60)

def main():
    first, last = get_customer_name()
    full_name = build_full_name(first, last)
    size = get_party_size()
    is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
    is_peak = get_yes_no("Peak Season? (y/n): ")
    rental_id = generate_rental_id()
    display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)

    display_equipment_menu()
    choice = get_equipment_choice()
    equipment_name = get_equipment_name(choice)
    base_rate = get_base_rate(choice)
    wants_waiver = check_damage_waiver()
    display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty)

    days = get_rental_days()
    multi_day = is_multi_day(days)
    base_cost = calculate_base_cost(base_rate, days)
    peak_surcharge = calculate_peak_surcharge(base_cost, is_peak)
    waiver_cost = calculate_damage_waiver(base_cost, wants_waiver)
    loyalty_disc = calculate_loyalty_discount(base_cost, is_loyalty)
    multi_disc = calculate_multi_day_discount(base_cost, multi_day)
    subtotal = base_cost + peak_surcharge + waiver_cost - loyalty_disc - multi_disc
    tax = calculate_tax(subtotal)
    rental_total = calculate_rental_total(base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, tax)

    display_cost_breakdown(days, multi_day, base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, subtotal, tax, rental_total)
## Stage 4
def ask_another_customer():
    answer = get_yes_no("Another Customer?(y/n): ")
    return answer == 'y'

def accumulate_session_totals(gross_revenue, tax, days, choice, is_peak, wants_waiver, is_loyalty, total_revenue, total_tax, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, peak_count, waiver_count,loyalty_count, customer_count):

    total_revenue += gross_revenue
    total_tax += tax
    total_days += days
    customer_count += 1

    if choice == 1:
        kayak_count += 1
    elif choice == 2:
        canoe_count += 1
    elif choice == 3:
        board_count += 1
    elif choice == 4:
        bike_count += 1
    elif choice == 5:
        camp_count += 1

    if is_peak:
        peak_count += 1

    if wants_waiver:
        waiver_count += 1

    if is_loyalty:
        loyalty_count += 1

    return total_revenue, total_tax, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, peak_count, waiver_count, loyalty_count, customer_count

def main():
    
    total_revenue = 0.0
    total_tax = 0.0
    total_days = 0
    kayak_count = 0
    canoe_count = 0
    board_count = 0
    bike_count = 0
    camp_count = 0
    peak_count = 0
    waiver_count = 0
    loyalty_count = 0
    customer_count = 0

    keep_going = True
    while keep_going:
        first, last = get_customer_name()
        full_name = build_full_name(first, last)
        size = get_party_size()
        is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
        is_peak = get_yes_no("Peak Season? (y/n): ")
        rental_id = generate_rental_id()
        display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)

        display_equipment_menu()
        choice = get_equipment_choice()
        equipment_name = get_equipment_name(choice)
        base_rate = get_base_rate(choice)
        wants_waiver = check_damage_waiver()
        display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty)

        days = get_rental_days()
        multi_day = is_multi_day(days)
        base_cost = calculate_base_cost(base_rate, days)
        peak_surcharge = calculate_peak_surcharge(base_cost, is_peak)
        waiver_cost = calculate_damage_waiver(base_cost, wants_waiver)
        loyalty_disc = calculate_loyalty_discount(base_cost, is_loyalty)
        multi_disc = calculate_multi_day_discount(base_cost, multi_day)
        subtotal = base_cost + peak_surcharge + waiver_cost - loyalty_disc - multi_disc
        tax = calculate_tax(subtotal)
        rental_total = calculate_rental_total(base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, tax)

        display_cost_breakdown(days, multi_day, base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, subtotal, tax, rental_total)

        total_revenue, total_tax, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, peak_count, waiver_count, loyalty_count, customer_count = accumulate_session_totals(
            rental_total, tax, days, choice, is_peak, wants_waiver, is_loyalty,
            total_revenue, total_tax, total_days, kayak_count, canoe_count,
            board_count, bike_count, camp_count, peak_count, waiver_count,
            loyalty_count, customer_count
        )

        keep_going = ask_another_customer()

   
## Stage 5
def generate_confirmation_code(last_name, rental_id, party_size):
    code = last_name[:3] + str(party_size) + '-' + str(rental_id)
    return code

def calculate_cost_per_person(rental_total, party_size):
    return rental_total / party_size

def is_large_group(party_size):
    flag = False
    if party_size > 6:
        flag = True
    return flag

def get_group_label(party_size):
    if is_large_group(party_size):
        return 'Large Group'
    else:
        return 'Small Group'

import math

def calculate_hypotenuse(a, b):
    return math.hypot(a, b)

def is_valid_equipment_choice(choice):
    flag = False
    if choice >= 1 and choice <= 5:
        flag = True
    return flag

def is_valid_days(days):
    flag = False
    if days >= MIN_RENTAL_DAYS and days <= MAX_RENTAL_DAYS:
        flag = True
    return flag

def get_equipment_choice():
    choice = int(input("Select equipment (1-5): "))
    while not is_valid_equipment_choice(choice):
        print("Invalid choice.")
        choice = int(input("Select equipment (1-5): "))
    return choice

def get_rental_days():
    rental_days = int(input("Enter Rental Days: "))
    while not is_valid_days(rental_days):
        print("Invalid Rental Days")
        rental_days = int(input("Enter Rental Days: "))
    return rental_days

def display_confirmation(confirmation_code, group_label, cost_per_person):
    print("=" * 60)
    print("  Rental Confirmation")
    print("=" * 60)
    print(f"  Confirmation Code: {confirmation_code}")
    print(f"  Group Type: {group_label}")
    print(f"  Cost Per Person: ${cost_per_person:.2f}")
    print("=" * 60)

def main():
   
    total_revenue = 0.0
    total_tax = 0.0
    total_days = 0
    kayak_count = 0
    canoe_count = 0
    board_count = 0
    bike_count = 0
    camp_count = 0
    peak_count = 0
    waiver_count = 0
    loyalty_count = 0
    customer_count = 0

    keep_going = True
    while keep_going:
        first, last = get_customer_name()
        full_name = build_full_name(first, last)
        size = get_party_size()
        is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
        is_peak = get_yes_no("Peak Season? (y/n): ")
        rental_id = generate_rental_id()
        display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)

        display_equipment_menu()
        choice = get_equipment_choice()
        equipment_name = get_equipment_name(choice)
        base_rate = get_base_rate(choice)
        wants_waiver = check_damage_waiver()
        display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty)

        days = get_rental_days()
        multi_day = is_multi_day(days)
        base_cost = calculate_base_cost(base_rate, days)
        peak_surcharge = calculate_peak_surcharge(base_cost, is_peak)
        waiver_cost = calculate_damage_waiver(base_cost, wants_waiver)
        loyalty_disc = calculate_loyalty_discount(base_cost, is_loyalty)
        multi_disc = calculate_multi_day_discount(base_cost, multi_day)
        subtotal = base_cost + peak_surcharge + waiver_cost - loyalty_disc - multi_disc
        tax = calculate_tax(subtotal)
        rental_total = calculate_rental_total(base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, tax)

        display_cost_breakdown(days, multi_day, base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, subtotal, tax, rental_total)

        
        confirmation_code = generate_confirmation_code(last, rental_id, size)
        cost_per_person = calculate_cost_per_person(rental_total, size)
        group_label = get_group_label(size)
        display_confirmation(confirmation_code, group_label, cost_per_person)
        

        total_revenue, total_tax, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, peak_count, waiver_count, loyalty_count, customer_count = accumulate_session_totals(
            rental_total, tax, days, choice, is_peak, wants_waiver, is_loyalty,
            total_revenue, total_tax, total_days, kayak_count, canoe_count,
            board_count, bike_count, camp_count, peak_count, waiver_count,
            loyalty_count, customer_count
        )

        keep_going = ask_another_customer()

   
## Stage 6
def calculate_average_revenue(total_revenue, customer_count):
    if customer_count == 0:
        return 0.0
    else:
        return total_revenue / customer_count

def display_equipment_breakdown(kayak_count, canoe_count, board_count, bike_count, camp_count):
    print("Equipment Breakdown:")
    items = [
    
        ("Kayak rentals", kayak_count),
        ("Canoe rentals", canoe_count),
        ("Paddleboard rentals", board_count),
        ("Bike rentals", bike_count),
        ("Camping Kit rentals", camp_count)
        ]
    for label, count in items:
        print(f"  {label:<20}{count:>3}")

def display_session_summary(customer_count, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, gross_revenue, total_tax, total_revenue, avg_revenue, loyalty_count, peak_count, waiver_count):
    print("=" * 60)
    print("RIDGELINE OUTDOOR EQUIPMENT RENTALS".center(60))
    print("End-of-Session Summary Report".center(60))
    print("=" * 60)
    print(f"Customers Served: {customer_count}")
    print(f"Total Rental Days: {total_days}")
    print("." * 60)
    display_equipment_breakdown(kayak_count, canoe_count, board_count, bike_count, camp_count)
    print("." * 60)
    print("Revenue Summary:")
    print(f"  Gross Revenue: ${gross_revenue:,.2f}")
    print(f"  Total Tax Collected: ${total_tax:,.2f}")
    print(f"  Total Revenue (with tax): ${total_revenue:,.2f}")
    print(f"  Average Revenue Per Customer: ${avg_revenue:,.2f}")
    print("." * 60)
    print(f"Loyalty Members Served: {loyalty_count}")
    print(f"Peak Season Rentals: {peak_count}")
    print(f"Damage Waivers Purchased: {waiver_count}")
    print("=" * 60)
    print("Thank you for a great day at Ridgeline! See you on the trail.")
    print("=" * 60)

def main():
    
    total_revenue = 0.0
    total_tax = 0.0
    total_days = 0
    kayak_count = 0
    canoe_count = 0
    board_count = 0
    bike_count = 0
    camp_count = 0
    peak_count = 0
    waiver_count = 0
    loyalty_count = 0
    customer_count = 0
    gross_revenue = 0.0

    keep_going = True
    while keep_going:
        first, last = get_customer_name()
        full_name = build_full_name(first, last)
        size = get_party_size()
        is_loyalty = get_yes_no("Loyalty Member? (y/n): ")
        is_peak = get_yes_no("Peak Season? (y/n): ")
        rental_id = generate_rental_id()
        display_checkin_header(rental_id, full_name, size, is_loyalty, is_peak)

        display_equipment_menu()
        choice = get_equipment_choice()
        equipment_name = get_equipment_name(choice)
        base_rate = get_base_rate(choice)
        wants_waiver = check_damage_waiver()
        display_selection_summary(equipment_name, base_rate, is_peak, wants_waiver, is_loyalty)

        days = get_rental_days()
        multi_day = is_multi_day(days)
        base_cost = calculate_base_cost(base_rate, days)
        peak_surcharge = calculate_peak_surcharge(base_cost, is_peak)
        waiver_cost = calculate_damage_waiver(base_cost, wants_waiver)
        loyalty_disc = calculate_loyalty_discount(base_cost, is_loyalty)
        multi_disc = calculate_multi_day_discount(base_cost, multi_day)
        subtotal = base_cost + peak_surcharge + waiver_cost - loyalty_disc - multi_disc
        tax = calculate_tax(subtotal)
        rental_total = calculate_rental_total(base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, tax)

        display_cost_breakdown(days, multi_day, base_cost, peak_surcharge, waiver_cost, loyalty_disc, multi_disc, subtotal, tax, rental_total)

        
        confirmation_code = generate_confirmation_code(last, rental_id, size)
        cost_per_person = calculate_cost_per_person(rental_total, size)
        group_label = get_group_label(size)
        display_confirmation(confirmation_code, group_label, cost_per_person)
        

        gross_revenue += subtotal

        total_revenue, total_tax, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, peak_count, waiver_count, loyalty_count, customer_count = accumulate_session_totals(
            rental_total, tax, days, choice, is_peak, wants_waiver, is_loyalty,
            total_revenue, total_tax, total_days, kayak_count, canoe_count,
            board_count, bike_count, camp_count, peak_count, waiver_count,
            loyalty_count, customer_count
        )

        keep_going = ask_another_customer()

    
    avg_revenue = calculate_average_revenue(total_revenue, customer_count)
    display_session_summary(customer_count, total_days, kayak_count, canoe_count, board_count, bike_count, camp_count, gross_revenue, total_tax, total_revenue, avg_revenue, loyalty_count, peak_count, waiver_count)
    

main()


