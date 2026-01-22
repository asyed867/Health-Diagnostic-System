import math

# Constants
ORAL_FEVER_THRESHOLD = 37.8
UNDERARM_FEVER_THRESHOLD = 37.2
HRV_LOW_THRESHOLD = 50
CORTISOL_HIGH_THRESHOLD = 25.0

ORAL = "O"
UNDERARM = "U"
YES = "y"
NO = "n"

# Helper Functions
def get_float_input(prompt: str) -> float:
    """
    Prompt the user for a numeric input and validate it.
    
    Parameters:
        prompt: The message to display to the user.
    
    Returns:
        A valid float entered by the user.
    
    Repeats the prompt until the user provides a valid numeric input.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def compute_hrv(interval1: float, interval2: float, interval3: float) -> float:
    """
    Compute heart rate variability (HRV).
    
    Parameters:
        interval1, interval2, interval3: Three successive heart beat intervals, in ms.
    
    Returns:
        The heart rate variability as a float.
    """
    return math.sqrt(((interval2 - interval1) ** 2 + (interval3 - interval2) ** 2) / 2)


def temperature_is_fever(temperature: float, site: str) -> bool:
    """
    Determine if the given temperature indicates a fever.
    
    Parameters:
        temperature: The body temperature in °C.
        site: The site where the temperature was measured ("O" for oral, "U" for underarm).
    
    Returns:
        True if the temperature indicates a fever, False otherwise.
    """
    
    return (site == ORAL and temperature > ORAL_FEVER_THRESHOLD) or \
           (site == UNDERARM and temperature >= UNDERARM_FEVER_THRESHOLD)

# Core Logic Functions
def check_for_fever() -> bool:
    """
    Ask the user for their body temperature and where it was measured.
    
    Returns:
        True if the user has a fever, False otherwise.
    """
    temperature = get_float_input('Enter your temperature (°C): ')
    
    # Validate the site input
    site = ""
    while site not in {ORAL, UNDERARM}:
        site = input('Was the temperature measured Orally (O) or Underarm (U)? (enter O or U): ').strip().upper()
        if site not in {ORAL, UNDERARM}:
            print("Invalid input. Please enter 'O' for Oral or 'U' for Underarm.")
    
    return temperature_is_fever(temperature, site)


def check_for_nausea() -> bool:
    """
    Ask the user if they are experiencing nausea.
    
    Returns:
        True if the user is experiencing nausea, False otherwise.
    """
    nausea = ""
    while nausea not in {YES, NO}:
        nausea = input("Are you experiencing nausea? (enter y or n): ").strip().lower()
        if nausea not in {YES, NO}:
            print("Invalid input. Please enter 'y' for Yes or 'n' for No.")
    return nausea == YES


def hrv_is_low() -> bool:
    """
    Ask the user to enter three successive heartbeat intervals in ms.
    
    Returns:
        True if the computed HRV is less than 50 ms, False otherwise.
    """
    print("Please enter 3 heartbeat intervals in ms…")
    interval1 = get_float_input("Enter first interval: ")
    interval2 = get_float_input("Enter second interval: ")
    interval3 = get_float_input("Enter third interval: ")
    return compute_hrv(interval1, interval2, interval3) < HRV_LOW_THRESHOLD


def has_high_cortisol() -> bool:
    """
    Ask the user to enter their cortisol level.
    
    Returns:
        True if the cortisol level is above 25.0 mcg/dL, False otherwise.
    """
    cortisol_level = get_float_input("Enter cortisol level in mcg/dL: ")
    return cortisol_level > CORTISOL_HIGH_THRESHOLD

# Diagnostic Functions
def diagnose_fever() -> None:
    """
    Diagnose the user's condition based on fever and nausea symptoms.
    
    Prints:
        "Diagnosis: Flu" if the user has a fever and nausea.
        "Diagnosis: Infection" if the user has a fever but no nausea.
    """
    if check_for_nausea():
        print("Diagnosis: Flu")
    else:
        print("Diagnosis: Infection")


def diagnose_health() -> None:
    """
    Diagnose the user's condition based on HRV and cortisol levels.
    
    Prints:
        "Diagnosis: Stress" if the user has low HRV and high cortisol levels.
        "Diagnosis: Healthy" otherwise.
    """
    if hrv_is_low():
        if has_high_cortisol():
            print("Diagnosis: Stress")
        else:
            print("Diagnosis: Healthy")
    else:
        print("Diagnosis: Healthy")

# Main Function
def main() -> None:
    """
    Main function to run the diagnostic program.
    
    Calls the appropriate diagnostic function based on whether the user has a fever.
    """
    if check_for_fever():
        diagnose_fever()
    else:
        diagnose_health()



main()