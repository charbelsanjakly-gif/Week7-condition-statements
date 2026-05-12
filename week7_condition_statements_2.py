# ============================================================
# IT 410 SP2026 - Week 7: Working with Condition Statements
# ============================================================


# ─────────────────────────────────────────────────────────────
# Requirement 1: Create the single raw data list
# ─────────────────────────────────────────────────────────────
raw_data = [
    1121, "Jackie Grainger", 22.22,
    1122, "Jignesh Thrakkar", 25.25,
    1127, "Dion Green", 28.75, False,
    24.32, 1132, "Jacob Gerber",
    "Sarah Sanderson", 23.45, 1137, True,
    "Brandon Heck", 1138, 25.84, True,
    1152, "David Toma", 22.65,
    23.75, 1157, "Charles King", False,
    "Jackie Grainger", 1121, 22.22, False,
    22.65, 1152, "David Toma"
]


# ─────────────────────────────────────────────────────────────
# Requirements 2 & 3: Sort into three lists, no duplicates.
# IMPORTANT: In Python, bool is a subclass of int, meaning
# isinstance(True, int) returns True. We must check for bool
# BEFORE int to correctly exclude True/False from all lists.
# ─────────────────────────────────────────────────────────────
employee_numbers = []
employee_names = []
employee_wages = []

for item in raw_data:
    if isinstance(item, bool):
        pass  # Discard boolean values — not employee data
    elif isinstance(item, int) and item not in employee_numbers:
        employee_numbers.append(item)
    elif isinstance(item, str) and item not in employee_names:
        employee_names.append(item)
    elif isinstance(item, float) and item not in employee_wages:
        employee_wages.append(item)

print("Employee Numbers:", employee_numbers)
print("Employee Names:  ", employee_names)
print("Employee Wages:  ", employee_wages)


# ─────────────────────────────────────────────────────────────
# Requirement 4: Multiply each wage by 1.3 to account for
# benefits (30% of salary), store in total_hourly_rate.
# Warn if the maximum total rate exceeds $37.30.
# ─────────────────────────────────────────────────────────────
total_hourly_rate = []

for wage in employee_wages:
    total_hourly_rate.append(round(wage * 1.3, 2))

max_rate = max(total_hourly_rate)

if max_rate > 37.30:
    print(f"\nWARNING: A total hourly rate of ${max_rate:.2f} may be a budget concern.")

print("\nTotal Hourly Rates:", total_hourly_rate)


# ─────────────────────────────────────────────────────────────
# Requirement 5: Find any total hourly rate between $28.15
# and $30.65 and add it to underpaid_salaries.
# ─────────────────────────────────────────────────────────────
underpaid_salaries = []

for rate in total_hourly_rate:
    if 28.15 <= rate <= 30.65:
        underpaid_salaries.append(rate)

print("\nUnderpaid Salaries (total rate between $28.15–$30.65):", underpaid_salaries)


# ─────────────────────────────────────────────────────────────
# Requirement 6: Calculate a raise for each unmodified wage
# based on its pay band and store results in company_raises.
#   $22.00–$23.99 → 5% raise
#   $24.00–$25.99 → 4% raise
#   $26.00–$27.99 → 3% raise
#   All other ranges → 2% raise
# ─────────────────────────────────────────────────────────────
company_raises = []

for wage in employee_wages:
    if 22 <= wage < 24:
        new_rate = round(wage * 1.05, 2)
    elif 24 <= wage < 26:
        new_rate = round(wage * 1.04, 2)
    elif 26 <= wage < 28:
        new_rate = round(wage * 1.03, 2)
    else:
        new_rate = round(wage * 1.02, 2)
    company_raises.append(new_rate)

print("\nCompany Raises (post-raise hourly rates):", company_raises)


# ─────────────────────────────────────────────────────────────
# Requirement 7: Complex condition with 4+ truth tests on one line.
#
# PURPOSE: Determine whether a given employee qualifies for a
# performance bonus nomination. To qualify, ALL of the following
# must be true:
#   1. The candidate's name exists in the employee_names list
#      (confirms they are a recognized employee).
#   2. Their base wage exists in employee_wages
#      (confirms salary data is on record).
#   3. Their total hourly rate (wage × 1.3) exceeds $30.00
#      (confirms they are compensated above the mid-range threshold).
#   4. Their total hourly rate does NOT appear in underpaid_salaries
#      (confirms they are not flagged as underpaid, which would
#      indicate a data discrepancy before awarding a bonus).
# ─────────────────────────────────────────────────────────────
candidate_name = "Dion Green"
candidate_wage = 28.75
candidate_total = round(candidate_wage * 1.3, 2)

if candidate_name in employee_names and candidate_wage in employee_wages and candidate_total > 30.00 and candidate_total not in underpaid_salaries:
    print(f"\n{candidate_name} qualifies for a performance bonus nomination.")
else:
    print(f"\n{candidate_name} does not meet all bonus eligibility criteria.")
