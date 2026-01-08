# Op-Amp Level Shifter Resistor Calculator
# This script calculates resistor values for an op-amp based level shifter
# that can achieve both positive and negative correlation between input and output voltages.
# Enter the required voltage levels and reference voltage before running.


def sanity_check():
    # checking if output is within supply limits
    if not((VSS < VOL < VDD) and (VSS < VOH < VDD)):
        print("Error: Output out of supply range!")
        exit(1)

def display_error(process):
    print (f"{process} not possible for given specifications!")

def draw_circuit(INP, INN):
    op_amp = f'''
    Architecture:
                 _________RF_________
                |                    |
                |    VDD             | 
                |     |              |
                |     |              |
{INN} ----RIN---------|-\\             |
                      |  \\___________|_ OUT
{INP} ----RIP---------|+/
                |     |
                |     |
               RPD   VSS
                |
                |
               GND '''
    print(op_amp)

def calculate_pcor_resistors():
    # trying to solve for positive correlation between input and output
    # i.e. when VIN = VIH, VOUT = VOH and when VIN = VIL, VOUT = VOL
    try:
        pcor_RIP_by_RPD=(((VIH*(VREF-VOL))+(VIL*(VOH-VREF)))/(VREF*(VOH-VOL)))-1
        pcor_RF_by_RIN=((VIH/(1+pcor_RIP_by_RPD))-VOH)/(VREF-(VIH/(1+pcor_RIP_by_RPD)))
        pcor_RPD=1000 # assumption of lower resistance for low noise and high speed
        pcor_RIN=1000 # assumption of lower resistance for low noise and high speed
        pcor_RF=pcor_RIN*pcor_RF_by_RIN
        pcor_RIP=pcor_RPD*pcor_RIP_by_RPD

        if pcor_RIP_by_RPD < 0 or pcor_RF_by_RIN < 0:
            display_error("Positive correlation")

        draw_circuit("VIN ", "VREF")
        print("Calculated Resistor Values for Positive Correlation:")
        print("RIP: ", round(float(pcor_RIP), 2))
        print("RPD: ", round(float(pcor_RPD), 2))
        print("RIN: ", round(float(pcor_RIN), 2))
        print("RF: ", round(float(pcor_RF), 2))
        print('')
    except:
        display_error("Positive correlation")

def calculate_ncor_resistors():
    # trying to solve for negative correlation between input and output
    # i.e. when VIN = VIH, VOUT = VOL and when VIN = VIL, VOUT = VOH
    try:
        VX = ((VOH*VIH)-(VOL*VIL))/(VIH+VOH-VIL-VOL)
        ncor_RIP_by_RPD=(VREF/VX)-1
        ncor_RF_by_RIN=(VX-VOL)/(VIH-VX)
        ncor_RPD=1000 # assumption of lower resistance for low noise and high speed
        ncor_RIN=1000 # assumption of lower resistance for low noise and high speed
        ncor_RF=ncor_RIN*ncor_RF_by_RIN
        ncor_RIP=ncor_RPD*ncor_RIP_by_RPD

        if ncor_RIP_by_RPD < 0 or ncor_RF_by_RIN < 0:
            display_error("Negative correlation")

        draw_circuit("VREF", "VIN ")
        print("Calculated Resistor Values for Negative Correlation:")
        print("RIP: ", round(float(ncor_RIP), 2))
        print("RPD: ", round(float(ncor_RPD), 2))
        print("RIN: ", round(float(ncor_RIN), 2))
        print("RF: ", round(float(ncor_RF), 2))
        print('')
    except:
        display_error("Negative correlation")

if __name__ == "__main__":
    # Enter manually before running
    # All voltages in Volts and currents in Amperes
    VDD = 15
    VSS = -15
    VIH = 2.5
    VIL = 0
    VOH = 0
    VOL = -2.5
    VREF = 2.5

    sanity_check()
    calculate_pcor_resistors()
    calculate_ncor_resistors()