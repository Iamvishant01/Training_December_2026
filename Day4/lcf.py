# Find LCF (Lowest Common Factor) of two numbers using loop
def lcf(a, b):
	factors_a = set(i for i in range(2, a + 1) if a % i == 0)
	factors_b = set(i for i in range(2, b + 1) if b % i == 0)
	common_factors = sorted(factors_a & factors_b)
	if common_factors:
		return common_factors[0]
	return 1  # 1 is the LCF if no other common factor exists

if __name__ == "__main__":
	num1 = int(input("Enter first number: "))
	num2 = int(input("Enter second number: "))
	result = lcf(num1, num2)
	print(f"The LCF of {num1} and {num2} is {result}")