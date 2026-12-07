class UserInputValidator:

    def __init__(self, name):
        self._name = name
        self._valid_numbers = []

    @property
    def name(self):
        return self._name

    @property
    def valid_numbers(self):
        return self._valid_numbers

    def validate_positive_integers(self, values):
        result = []
        for value in values:
            text = value.strip()
            if text.isdecimal() and int(text) > 0:
                result.append(int(text))
        self._valid_numbers = result
        self.display_message()
        return result

    def display_message(self):
        print(f"{self._name}: found {len(self._valid_numbers)} positive integer(s).")
