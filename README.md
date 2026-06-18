# Ridgeline Outdoor Equipment Rentals

A multi-stage Python console application simulating a check-in and rental 
system for an outdoor equipment rental business. Built to practice core 
programming fundamentals: input validation, conditional logic, accumulator 
patterns, and formatted financial reporting.

## Features

- Customer check-in with validated party size and rental day inputs
- Equipment selection menu (kayak, canoe, paddleboard, bike, camping kit)
- Dynamic cost calculation: peak season surcharge, damage waiver, loyalty 
  discount, multi-day discount, and sales tax
- Auto-generated rental ID and confirmation code
- Session loop to process multiple customers in one run
- End-of-session summary report with revenue totals, equipment breakdown, 
  and customer statistics

## Concepts Demonstrated

- Functions with parameters and return values
- While loops for input validation
- If/elif/else conditional logic
- Boolean flag functions
- For loops over lists of tuples
- String formatting (f-strings, alignment, comma separators)
- Accumulator pattern for running totals across a session
- `random` and `math` module usage

## How to Run

```bash
python ridgeline_rental_system.py
```

## Sample Output

```
============================================================
RIDGELINE OUTDOOR EQUIPMENT RENTALS
End-of-Session Summary Report
============================================================
Customers Served: 4
Total Rental Days: 18
............................................................
Equipment Breakdown:
  Kayak rentals          2
  Canoe rentals          1
  Paddleboard rentals    0
  Bike rentals           1
  Camping Kit rentals    0
............................................................
Revenue Summary:
  Gross Revenue: $987.50
  Total Tax Collected: $69.13
  Total Revenue (with tax): $1,056.63
  Average Revenue Per Customer: $264.16
============================================================
Thank you for a great day at Ridgeline! See you on the trail.
============================================================
```
