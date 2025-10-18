print('This program will check if your old enough to vote')
input_age = input('Please enter your age: ')


def validate(age , newValue = 0) :
    try:
        comfirm = int(age)
        if comfirm < 0 :
            return 'Invalid age: Age cannot be negative.'
        elif comfirm > 200 :
            return 'Invalid age: Age exceeds maximum limit.'
        else :
            pass
    except ValueError or type(age) is float : 
        return 'Invalid age: Age must be a whole number.'

    if comfirm >= 18 :
        return 'You are old enough to vote.'
    else :
            return 'You are not old enough to vote.'

print(validate(input_age))