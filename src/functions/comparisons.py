def is_equal(a, b):
    return a==b

def is_greater(a, b):
    return a>b

def is_less(a, b):
    return a<b


def is_between(value, lower, upper):
    # Check if value is between lower and upper, including both ends.
    if value>=lower:
        if value<=upper:
            return True
        else:
            return False


def compare(a, b):
    # Return whether a is less than, equal to, or greater than b.
    if a < b: 
        return "less"
    elif a==b:
        return "equal"
    else:
        return "greater"


def are_all_equal(values):
    # Check if all values are the same.
    return len(set(values))<=1
        

def max_of_three(a, b, c):
    # Return the largest of the three values.
    return max(a, b, c)
    
