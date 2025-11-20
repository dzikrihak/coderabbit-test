# simple_utils.py - A tiny utility library


def reverse_string(text):
    """Reverses the characters in a string."""
    return text[::-1]


def count_words(sentence):
    """
    Count the number of whitespace-separated words in the given sentence.
    
    Parameters:
        sentence (str): Input string whose words will be counted.
    
    Returns:
        int: Number of words found in `sentence`.
    """
    return len(sentence.split())


def celsius_to_fahrenheit(celsius):
    """
    Convert a temperature from Celsius to Fahrenheit.
    
    Parameters:
        celsius (number): Temperature in degrees Celsius.
    
    Returns:
        number: Temperature in degrees Fahrenheit.
    """
    return (celsius * 9 / 5) + 32