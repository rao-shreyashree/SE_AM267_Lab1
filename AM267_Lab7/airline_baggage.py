def parse_booking(code):
    if not isinstance(code, str):
        raise TypeError("Booking code must be a string")
    
    parts = code.split('-')
    if len(parts) != 3:
        raise ValueError("Booking code must have three parts separated by hyphens")
        
    airline, flight_str, seat = parts
    
    if not airline:
        raise ValueError("Airline code cannot be empty")
        
    try:
        flight = int(flight_str)
    except ValueError:
        raise ValueError(f"Flight number must be an integer, got: {flight_str}")
        
    if not seat:
        raise ValueError("Seat cannot be empty")
        
    return airline.upper(), flight, seat[-1].upper()


def total_weight(weights_csv):
    if not isinstance(weights_csv, str):
        raise TypeError("Weights must be a string")
        
    if weights_csv == '':
        return 0.0  # Handle empty input gracefully
        
    total = 0.0
    for w in weights_csv.split(','):
        if w == '':
            raise ValueError("Empty weight value found")
        try:
            total += float(w)
        except ValueError:
            raise ValueError(f"Invalid weight: '{w}'")
            
    return total


def tag_label(name):
    if not isinstance(name, str):
        raise TypeError("Name must be a string")
        
    parts = name.split()
    if len(parts) < 2:
        raise ValueError("Name must contain at least a first and last name")
        
    first_initial = parts[0][0].upper() if parts[0] else ''
    last_name = parts[1].upper()
    
    return f"{first_initial}. {last_name}"


def main():
    print("==== Running parse_booking ====")
    user_input = input("Enter a booking code (e.g. AI-203-12A): ")
    try:
        result = parse_booking(user_input)
        print("Airline, Flight and Seat Letter:", result)
    except Exception as e:
        print(f"Error: {e}")

    print("\n==== Running total_weight ====")
    user_input = input("Enter bag weights in kg as CSV (e.g. 12.5,7,23): ")
    try:
        result = total_weight(user_input)
        print("Total Weight:", result)
    except Exception as e:
        print(f"Error: {e}")

    print("\n==== Running tag_label ====")
    user_input = input("Enter a passenger name (first and last): ")
    try:
        result = tag_label(user_input)
        print("Tag Label:", result)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()