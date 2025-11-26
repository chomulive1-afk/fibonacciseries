def fibonacci_series_and_sum(n):
    fib_series = [0, 1]
    for i in range(2, n):
        next_number = fib_series[-1] + fib_series[-2]
        fib_series.append(next_number)
    series_sum = sum(fib_series)
    
    return fib_series, series_sum
n = int(input("Enter the number of Fibonacci terms: "))

# Get the series and its sum
fib_series, series_sum = fibonacci_series_and_sum(n)

# Display the results
print(f"Fibonacci Series (first {n} terms): {fib_series}")
print(f"Sum of the Fibonacci Series: {series_sum}")