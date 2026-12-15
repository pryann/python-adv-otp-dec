import re


class Validator:
    patterns = {"taj": "(\d{3} ){2}\d{3}$", "id": "\d{6}[A-Z]{2}$", "first_name": "^[A-ZÁÉÍÓÚÖŐÜŰ][a-záéíóúöőüű]+$"}

    @staticmethod
    def validate(text, datatype):
        return True if re.search(Validator.patterns[datatype], text) else False


print(Validator.validate("123 456 789", "taj"))
print(Validator.validate("123456AA", "id"))
print(Validator.validate("Ádám", "first_name"))
