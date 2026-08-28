def check_number(password):

    for char in password:
        if char.isdigit():
            return True

    return False


def check_special(password):

    special_characters = "!@#%^&*?~$()_-><"

    for char in password:
        if char in special_characters:
            return True

    return False


def check_uppercase(password):

    for char in password:
        if char.isupper():
            return True

    return False


def check_lowercase(password):

    for char in password:
        if char.islower():
            return True

    return False


def calculate_score(number_found, special_found, uppercase_found, lowercase_found, length_score):

    score = 0 

    if number_found:
        score += 1
    if special_found:
        score += 1
    if uppercase_found:
        score += 1
    if lowercase_found:
        score += 1
    
    score += length_score

    return score

def calculate_length_score(password):
    if len(password) < 8:
        return 0
    elif len(password) <= 11:
        return 1
    elif len(password) <= 15:
        return 2
    else:
        return 3

def get_strength(score):
    if score <= 1:
        return "Very Weak"
    if score <= 3:
        return "Weak"
    if score <= 5:
        return "Moderate"
    if score <= 6:
        return "Strong"
    else:
        return "Very Strong"
    
def get_feedback(number_found, special_found, uppercase_found, lowercase_found, length_score):

    feedback = []

    if not number_found:
        feedback.append("Add a number to your password.")

    if not special_found:
        feedback.append("Add a special character to your password.")

    if not uppercase_found:
        feedback.append("Add an uppercase letter to your password.")

    if not lowercase_found:
        feedback.append("Add a lowercase letter to your password.")

    if length_score == 0:
        feedback.append("Make your password longer.")

    if length_score == 1:
        feedback.append("Consider making your password longer for better security.")

    return feedback

def analyze_password(password):

    number_found = check_number(password)
    special_found = check_special(password) 
    uppercase_found = check_uppercase(password)
    lowercase_found = check_lowercase(password)
    length_score = calculate_length_score(password) 

    score = calculate_score(
        number_found,
        special_found,
        uppercase_found,
        lowercase_found,
        length_score
    )

    strength = get_strength(score)

    feedback = get_feedback(
        number_found,
        special_found,
        uppercase_found,
        lowercase_found,
        length_score
    )

    return {
        "number_found": number_found,
        "special_found": special_found,
        "uppercase_found": uppercase_found,
        "lowercase_found": lowercase_found,
        "length_score": length_score,
        "score": score,
        "strength": strength,
        "feedback": feedback,

    "checks" : [
        ("Password contains a number", "number_found"),
        ("Password contains a special character", "special_found"),
        ("Password contains an uppercase letter", "uppercase_found"),
        ("Password contains a lowercase letter", "lowercase_found")
                    ]
        
    }
    

         

while True:
   
    password = input("Enter your password: ")

    result = analyze_password(password)


    print("\nPassword Analysis")
    print("-----------------")

    for message, found in result["checks"]:

        if found:
            print(f"✓ {message}")
        else:
            print(f"✗ {message}")

    print(f"✓ Password length score: {result['length_score']}/3")
        
    print(f"Password score: {result['score']}/7")

    print(f"Password strength: {result['strength']}")

    if result['feedback']:

        for suggestion in result['feedback']:
            print(f" - {suggestion}")
    else:
        print("\nNo suggestions. Excellent password!")
   
    again = input("\nCheck another password? (yes/no): ")

    if again == "no":
        break

print("Goodbye!")