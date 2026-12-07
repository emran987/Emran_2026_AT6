from user_input_validator import UserInputValidator

validator_a = UserInputValidator("Validator A")
validator_b = UserInputValidator("Validator B")

result_a = validator_a.validate_positive_integers(["5", "-3", "0", "12", "abc", "7.5"])
result_b = validator_b.validate_positive_integers([" 8 ", "100", "-1", "4x", "42"])

print("Result A:", result_a)
print("Result B:", result_b)