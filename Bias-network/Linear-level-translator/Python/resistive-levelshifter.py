# Concept of design-
#        VDD
#         | 
#        RCC
#         | 
# VIN -- RIN  -- VOUT
#         |
#        RSS
#         | 
#        VSS

# Aim is to create equations for currents and solve for RCC, RIN, RSS
# For two extremes of VIN (VIL and VIH), two VOUTs and IOUTs would exist and hence two equations.
# Since we need to solve for three resistors, keeping third variable free
# Solving approach - Ax = B for x where x = [1/RCC, 1/RIN, 1/RSS]
# Ener the required voltage levels and reference voltage before running.

import sympy as sp
global VDD, VSS, VIL, VIH, VOL, VOH, RIN, RD, RS, Ilow, Ihigh

"""
Calculate the resistor values for a resistive level shifter.

Parameters:
VDD (float): Supply voltage for the high voltage side.
VSS (float): Ground voltage for the low voltage side.
VIL (float): Input low voltage threshold.
VIH (float): Input high voltage threshold.
VOL (float): Output low voltage level.
VOH (float): Output high voltage level.
Ilow (float): Output current at low voltage level.
Ihigh (float): Output current at high voltage level.

Returns: RD, RS, RIN
"""

def create_expressions():
    # creating KCL equations
    A2x3 = sp.Matrix([
        [VDD - VOL, VIL - VOL, VSS - VOL],
        [VDD - VOH, VIH - VOH, VSS - VOH]
        ])
    B1x2 = sp.Matrix([Ilow, Ihigh])

    GD, GIN, GS = sp.symbols('GD GIN GS')  # Conductances
    GD_expr, GIN_expr, GS_expr = list(sp.linsolve((A2x3, B1x2), (GD, GIN, GS)))[0]
    RS = sp.symbols('RS') #1/GS

    RD_expr = (1/GD_expr).subs(GS, 1/RS)
    RIN_expr = (1/GIN_expr).subs(GS, 1/RS)

    return RD_expr, RIN_expr, RS

def solve_given_RS(RD_expr, RIN_expr, RS):
    # range deciding criteria = all resistors being positive
    constraint_RD = sp.simplify(RD_expr) > 0
    constraint_RIN = sp.simplify(RIN_expr) > 0
    constraint_RS = RS > 0

    RS_range = sp.reduce_inequalities([constraint_RD, constraint_RIN, constraint_RS], [RS])
    print("RS Range: ", sp.simplify_logic(RS_range, form='dnf'))

    # taking user input for RS
    RS_value = float(input("Enter a value for RS within the range: "))

    # Validate user input against the range
    if not RS_range.subs(RS, RS_value):
        print(f"Error: RS value {RS_value} is outside the valid range!")
        exit(1)
    
    RD_value = RD_expr.subs(RS, RS_value)
    RIN_value = RIN_expr.subs(RS, RS_value)
    print("Calculated Resistor Values:")
    print("RD: ", round(float(RD_value), 2))
    print("RIN: ", round(float(RIN_value), 2))
    print("RS: ", round(float(RS_value), 2))

def solve_given_RD(RD_expr, RIN_expr, RS):
    RD = sp.symbols('RD') #1/GD
    RS_from_RD = sp.solve(sp.Eq(RD_expr, RD), RS)[0]
    RIN_from_RD = RIN_expr.subs(RS, RS_from_RD)

    constraint_RD = RD > 0
    constraint_RIN = sp.simplify(RIN_from_RD) > 0
    constraint_RS = sp.simplify(RS_from_RD) > 0

    RD_range = sp.reduce_inequalities([constraint_RD,constraint_RIN, constraint_RS], [RD])
    print("RD Range: ", sp.simplify_logic(RD_range, form='dnf'))

    # taking user input for RS
    RD_value = float(input("Enter a value for RD within the range: "))

    # Validate user input against the range
    if not RD_range.subs(RD, RD_value):
        print(f"Error: RD value {RD_value} is outside the valid range!")
        exit(1)

    RIN_value = RIN_from_RD.subs(RD, RD_value)
    RS_value = RS_from_RD.subs(RD, RD_value)
    print("Calculated Resistor Values:")
    print("RD: ", round(float(RD_value), 2))
    print("RIN: ", round(float(RIN_value), 2))
    print("RS: ", round(float(RS_value), 2))

def solve_given_RIN(RD_expr, RIN_expr, RS):
    RIN = sp.symbols('RIN') #1/GIN
    RS_from_RIN = sp.solve(sp.Eq(RIN_expr, RIN), RS)[0]
    RD_from_RIN = RD_expr.subs(RS, RS_from_RIN)

    constraint_RD = sp.simplify(RD_from_RIN) > 0
    constraint_RIN = RIN > 0
    constraint_RS = sp.simplify(RS_from_RIN) > 0

    RIN_range = sp.reduce_inequalities([constraint_RD,constraint_RIN, constraint_RS], [RIN])
    print("RIN Range: ", sp.simplify_logic(RIN_range, form='dnf'))

    # taking user input for RS
    RIN_value = float(input("Enter a value for RIN within the range: "))

    # Validate user input against the range
    if not RIN_range.subs(RIN, RIN_value):
        print(f"Error: RIN value {RIN_value} is outside the valid range!")
        exit(1)

    RD_value = RD_from_RIN.subs(RIN, RIN_value)
    RS_value = RS_from_RIN.subs(RIN, RIN_value)
    print("Calculated Resistor Values:")
    print("RD: ", round(float(RD_value), 2))
    print("RIN: ", round(float(RIN_value), 2))
    print("RS: ", round(float(RS_value), 2))

def sanity_check():
    # checking if output is within supply limits
    if not(((VSS < VOL < VDD) or (VSS < VOL < VIL)) and ((VSS < VOH < VDD) or (VSS < VOH < VIH))):
        print("Error: Output out of range!")
        exit(1)


if __name__ == "__main__":
    # Enter manually before running
    # All voltages in Volts and currents in Amperes
    VDD = 3
    VSS = 0.0
    VIH = 3
    VIL = 0
    VOH = 2.25
    VOL = 1.5
    Ilow = 1e-10
    Ihigh = 1e-10

    RD_expr, RIN_expr, RS = create_expressions()
    sanity_check()
    print("Choose which resistor value to provide:")
    print("1. RS")
    print("2. RD")
    print("3. RIN")
    choice = int(input("Enter choice (1/2/3): "))

    if choice == 1:
        solve_given_RS(RD_expr, RIN_expr, RS)
    elif choice == 2:
        solve_given_RD(RD_expr, RIN_expr, RS)
    elif choice == 3:
        solve_given_RIN(RD_expr, RIN_expr, RS)
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")