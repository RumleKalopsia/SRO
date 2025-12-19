import numpy as np
import matplotlib.pyplot as plt


def find_best_interval(n, target_ratio):

    best_r = -1
    min_abs_cent_error = float('inf')
    best_cent_error = float('inf')
    best_ratio_val = -1

    for r in range(1, n):
        ratio = 2 ** (r / n)
        # The cent error can be positive (sharp) or negative (flat)
        cent_error = 1200 * np.log2(ratio / target_ratio)
        abs_cent_error = abs(cent_error)

        if abs_cent_error < min_abs_cent_error:
            min_abs_cent_error = abs_cent_error
            best_cent_error = cent_error
            best_r = r
            best_ratio_val = ratio

    return best_r, best_ratio_val, best_cent_error


def plot_combined_cent_errors(n_values, fifth_errors, third_errors):

    plt.figure(figsize=(15, 7))
    plt.plot(n_values, fifth_errors, label='Kvint (3/2) Afvigelse (Cent)', color='blue', marker='o', markersize=4)
    plt.plot(n_values, third_errors, label='Storterts (5/4) Afvigelse (Cent)', color='red', marker='x', markersize=4)
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--')  # Line for perfect tuning
    plt.axvline(53, color='green', linewidth=0.8, linestyle='--')
    plt.axvline(12, color='green', linewidth=0.8, linestyle='--')
    plt.title('Optimale Kvinter og Stortertser i N-TLTer')
    plt.xlabel('Antal Toner per Oktav (N)')
    plt.ylabel('Centafvigelse')
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.xticks(np.arange(min(n_values), max(n_values) + 1, 5))
    plt.yticks(np.arange(round(min(plt.ylim())), round(max(plt.ylim())) + 1, 5))
    plt.savefig('edo_combined_errors.png')
    plt.close()


def main():

    n_values = range(10, 101)
    fifth_target = 3 / 2
    third_target = 5 / 4

    fifth_cent_errors = []
    third_cent_errors = []

    best_edo = -1
    lowest_combined_error = float('inf')

    print(f"{'N-EDO':<7} | {'Fifth Cent Err':<16} | {'Third Cent Err':<16} | {'Combined Err':<16}")
    print("-" * 60)

    for n in n_values:
        r_fifth, ratio_fifth, cent_error_fifth = find_best_interval(n, fifth_target)
        r_third, ratio_third, cent_error_third = find_best_interval(n, third_target)

        fifth_cent_errors.append(cent_error_fifth)
        third_cent_errors.append(cent_error_third)

        combined_error = abs(cent_error_fifth) + abs(cent_error_third)

        if combined_error < lowest_combined_error:
            lowest_combined_error = combined_error
            best_edo = n

        print(f"{n:<7} | {cent_error_fifth:<16.2f} | {cent_error_third:<16.2f} | {combined_error:<16.2f}")

    print("-" * 60)
    print(f"\nMost optimal EDO for balancing fifths and thirds (5-100): {best_edo}")
    print(f"Lowest combined absolute cent error: {lowest_combined_error:.2f} cents")

    plot_combined_cent_errors(list(n_values), fifth_cent_errors, third_cent_errors)
    print("\nCombined cent error plot saved to edo_combined_errors.png")


if __name__ == "__main__":
    main()
