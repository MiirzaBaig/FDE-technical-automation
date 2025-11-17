"""
FDE Technical Screen - Package Sorting System
==============================================
A production-ready solution for classifying packages based on size and mass criteria.
Author: Mirza Baig
"""


def sort(width, height, length, mass):
    """
    Classify packages into stacks based on size and mass.

    Args:
        width (float): Package width in cm
        height (float): Package height in cm
        length (float): Package length in cm
        mass (float): Package mass in kg

    Returns:
        str: Classification result - "STANDARD", "SPECIAL", or "REJECTED"

    Classification Rules:
        - BULKY: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - HEAVY: mass >= 20 kg
        - STANDARD: not bulky AND not heavy
        - SPECIAL: bulky OR heavy (but not both)
        - REJECTED: both bulky AND heavy
    """
    # Define classification thresholds
    VOLUME_THRESHOLD = 1_000_000  # cm³
    DIMENSION_THRESHOLD = 150      # cm
    MASS_THRESHOLD = 20            # kg

    # Calculate volume
    volume = width * height * length

    # Determine if package is bulky (using ternary operator as required)
    is_bulky = True if (volume >= VOLUME_THRESHOLD or
                        width >= DIMENSION_THRESHOLD or
                        height >= DIMENSION_THRESHOLD or
                        length >= DIMENSION_THRESHOLD) else False

    # Determine if package is heavy (using ternary operator as required)
    is_heavy = True if mass >= MASS_THRESHOLD else False

    # Classify package based on bulky and heavy status
    # Using ternary operator for final classification
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def run_tests():
    """
    Comprehensive test suite for the package sorting function.
    Tests various edge cases and normal scenarios.
    """
    print("Running Package Sorter Tests...")
    print("=" * 50)

    # Test 1: STANDARD package (small and light)
    result = sort(50, 50, 50, 10)
    assert result == "STANDARD", f"Test 1 Failed: Expected STANDARD, got {result}"
    print("✓ Test 1 Passed: Small, light package → STANDARD")

    # Test 2: SPECIAL package (bulky by volume)
    result = sort(100, 100, 100, 10)  # volume = 1,000,000
    assert result == "SPECIAL", f"Test 2 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 2 Passed: Bulky by volume (exactly 1M cm³) → SPECIAL")

    # Test 3: SPECIAL package (bulky by volume, exceeds threshold)
    result = sort(150, 100, 100, 10)  # volume = 1,500,000
    assert result == "SPECIAL", f"Test 3 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 3 Passed: Bulky by volume (>1M cm³) → SPECIAL")

    # Test 4: SPECIAL package (bulky by single dimension - width)
    result = sort(150, 50, 50, 10)
    assert result == "SPECIAL", f"Test 4 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 4 Passed: Bulky by width (150 cm) → SPECIAL")

    # Test 5: SPECIAL package (bulky by single dimension - height)
    result = sort(50, 150, 50, 10)
    assert result == "SPECIAL", f"Test 5 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 5 Passed: Bulky by height (150 cm) → SPECIAL")

    # Test 6: SPECIAL package (bulky by single dimension - length)
    result = sort(50, 50, 150, 10)
    assert result == "SPECIAL", f"Test 6 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 6 Passed: Bulky by length (150 cm) → SPECIAL")

    # Test 7: SPECIAL package (heavy but not bulky)
    result = sort(50, 50, 50, 20)
    assert result == "SPECIAL", f"Test 7 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 7 Passed: Heavy (exactly 20 kg) but not bulky → SPECIAL")

    # Test 8: SPECIAL package (very heavy but not bulky)
    result = sort(50, 50, 50, 30)
    assert result == "SPECIAL", f"Test 8 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 8 Passed: Very heavy (30 kg) but not bulky → SPECIAL")

    # Test 9: REJECTED package (bulky by volume AND heavy)
    result = sort(150, 100, 100, 25)
    assert result == "REJECTED", f"Test 9 Failed: Expected REJECTED, got {result}"
    print("✓ Test 9 Passed: Bulky by volume AND heavy → REJECTED")

    # Test 10: REJECTED package (bulky by dimension AND heavy)
    result = sort(200, 50, 50, 20)
    assert result == "REJECTED", f"Test 10 Failed: Expected REJECTED, got {result}"
    print("✓ Test 10 Passed: Bulky by dimension AND heavy → REJECTED")

    # Test 11: Edge case - just under bulky threshold
    result = sort(149, 50, 50, 10)  # All dimensions < 150, volume = 372,500
    assert result == "STANDARD", f"Test 11 Failed: Expected STANDARD, got {result}"
    print("✓ Test 11 Passed: Just under bulky thresholds → STANDARD")

    # Test 12: Edge case - just under heavy threshold
    result = sort(50, 50, 50, 19.9)
    assert result == "STANDARD", f"Test 12 Failed: Expected STANDARD, got {result}"
    print("✓ Test 12 Passed: Just under heavy threshold (19.9 kg) → STANDARD")

    # Test 13: Edge case - tiny package
    result = sort(1, 1, 1, 0.1)
    assert result == "STANDARD", f"Test 13 Failed: Expected STANDARD, got {result}"
    print("✓ Test 13 Passed: Tiny package → STANDARD")

    # Test 14: Edge case - large dimension but low volume
    result = sort(151, 1, 1, 5)  # volume = 151, but width = 151
    assert result == "SPECIAL", f"Test 14 Failed: Expected SPECIAL, got {result}"
    print("✓ Test 14 Passed: Large dimension but low volume → SPECIAL")

    print("=" * 50)
    print("✓ All tests passed successfully!")


if __name__ == "__main__":
    # Run the test suite
    run_tests()

    # Interactive example
    print("\n" + "=" * 50)
    print("Example Usage:")
    print("=" * 50)

    examples = [
        (50, 50, 50, 10, "Small standard package"),
        (100, 100, 100, 10, "Bulky package by volume"),
        (50, 50, 50, 25, "Heavy but not bulky package"),
        (150, 150, 150, 30, "Both bulky and heavy package")
    ]

    for width, height, length, mass, description in examples:
        result = sort(width, height, length, mass)
        volume = width * height * length
        print(f"\n{description}:")
        print(f"  Dimensions: {width} × {height} × {length} cm (volume: {volume:,} cm³)")
        print(f"  Mass: {mass} kg")
        print(f"  → Classification: {result}")
