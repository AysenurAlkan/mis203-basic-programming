# mis203-basic-programming
- **Name:** Ayşenur Alkan
- **Student Number:** 2404109054
- **Department:** Management Information Systems
- **Course Name:** MIS 203 Basic Programming

### AI Usage Note ~week01
- **AI Tool Used:** Gemini
- **Prompt Used:** "Write a simple Python program that asks the user for their name, department, age, and career goal, then prints a short student profile with header '--- Student Profile ---'.
- **What did you change? :** I updated the print statements to use clean f-string and added input prompts so that the console output matches the assignment format exactly.
  
### AI Usage Note ~week02
- **AI Tool Used:** Gemini
- **Prompt Used:** "I shared my draft code and the assignment requirements to ask where my indentation and logic errors were, and how to fix the grade calculation loop."
- **What did you change?** I fixed the indentation errors inside the while loop so the student counters would update properly. I also corrected the grade conditions and moved the summary statistics outside the loop.
- **What does break do in your program?** "It helps me exit the while loop whenever I am done adding students and type 'q'."

## AI Usage Note ~week03
- **AI Tool Used:** Gemini
- **Prompt Used:** "Write a cinema ticket program with while loop, input validation, and discount rules."
- **What did you change?** I added `.strip()` to clean inputs and fixed summary print formatting.
- **Tests:**
  1. Age 5, Weekend, Student no -> `0.00 TRY (Free)` (boundary: under 6)
  2. Age 12, Weekday, Student yes -> `120.00 TRY (Child)` (boundary: age 12, child before student)
  3. Age 26, Weekday, Student yes -> `200.00 TRY (Standard)` (boundary: age 26, student limit)
- **Why does the order of the rules matter?** Python evaluates from top to bottom. If student was first, a 10-year-old child would wrongly get the lower student discount instead of the child discount.

## AI Usage Note ~week04
- **AI Tool Used:** Gemini
- **Prompt Used:** "Write a Python program using input, loops, conditions, and boundary validation that calculates total travel time across multiple transit modes to see if a student will be late for class."
- **What did you change?** I expanded the travel time calculation to include walking, bus, metro, and tram durations, comparing the total against the time remaining before class.
- **Tests:**
  1. **Input:** Time left: 60 mins, Walk: 10 mins, Bus: 15 mins, Metro: 15 mins, Tram: 10 mins (Total: 50 mins)
     **Result:** YOU'LL MAKE IT! You even have enough time to grab a coffee before class.
  2. **Input:** Time left: 30 mins, Walk: 10 mins, Bus: 15 mins, Metro: 10 mins, Tram: 5 mins (Total: 40 mins)
     **Result:** YOU'RE LATE! Even if the bus flies you won't make it.
  3. **Boundary Test:** Time left: -10 mins (Invalid)
     **Result:** Prints "Invalid time! Must be between 1 and 180 minutes." and restarts the loop.
- **Why does the order of the rules matter?** Validating each transport time immediately after user input prevents invalid negative numbers or unrealistic values from polluting the total travel sum and yielding false status results.


## AI Usage Note ~week08
- **AI Tool Used:** Antigravity (Gemini)
- **Prompt Used:** "Explain the Week 08 Campus Cafe assignment step by step in a basic style."
- **What did you change?** I created `data/menu.txt` and added `cafe.py`, `storage.py`, and `main.py` inside `week08`. I also tested all commands and verified that `orders.txt`, `report.txt`, and stock updates work properly.
- **Tests:**
  1. **Boundary Test (300 TRY):** Ordering `3 x C01` + `1 x T01` (Subtotal `300.00 TRY`) vs ordering `1 x C01` + `3 x C02` (Subtotal `295.00 TRY`).
     **Result:** Subtotal `300.00 TRY` applied a `30.00 TRY` discount and gave `270.00 TRY` total; `295.00 TRY` gave `0.00 TRY` discount and `295.00 TRY` total.
  2. **Input:** Entering `X99` as code and `abc` as quantity.
     **Result:** Printed `Unknown code.` and `Enter a whole number.` without crashing.
  3. **Input:** Adding `Z99|Juice|drink|10|5` to `menu.txt`.
     **Result:** Printed `Skipped line 7: Z99|Juice|drink|10|5` and skipped the invalid line.
- **Why three files?** `cafe.py` defines the `MenuItem` and `Order` classes, `storage.py` reads and writes the text files, and `main.py` handles the user menu and input. Splitting the program into three files is better than one long file because each file has one clear job, making the code easier to read and debug.

