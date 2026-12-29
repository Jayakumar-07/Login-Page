import math

def calculate_entropy(length, pool):
    entropy = length * math.log2(pool)

    log_combinations = length * math.log10(pool)
    exponent = math.floor(log_combinations)
    mantissa = 10 ** (log_combinations - exponent)

    return entropy, mantissa, exponent


print("=" * 40)
print("       PASSWORD ENTROPY CALCULATOR")
print("=" * 40)

try:
    length = int(input("Enter password length: "))
    pool = int(input("Enter character pool size: "))

    if length <= 0 or pool <= 1:
        print("Error: Enter valid positive values.")

    else:
        entropy, mantissa, exponent = calculate_entropy(
            length, pool
        )

        print("\n--------- RESULTS ---------")
        print("Password Length:", length)
        print("Character Pool:", pool)
        print("Entropy:", round(entropy, 2), "bits")

        print(
            "Possible Combinations: "
            f"{mantissa:.2f} x 10^{exponent}"
        )

        print("\nCalculation:")
        print(f"H = {length} x log2({pool})")
        print("H =", round(entropy, 2), "bits")

except ValueError:
    print("Error: Please enter numbers only.")