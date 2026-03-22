import re

def extract_numbers(text):
    """
    Extract numbers like revenue, profit etc.
    """
    numbers = re.findall(r'\d+(?:\.\d+)?', text)
    return [float(num) for num in numbers]


def detect_contradictions(financial_text):
    """
    Very basic contradiction detection:
    - Extract numbers
    - Check if values differ significantly
    """

    numbers = extract_numbers(financial_text)

    if len(numbers) < 2:
        return []

    contradictions = []

    # compare all numbers (simple logic)
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) > 0.1 * max(numbers[i], numbers[j]):
                contradictions.append(
                    f"Mismatch detected: {numbers[i]} vs {numbers[j]}"
                )

    return list(set(contradictions))  # remove duplicates