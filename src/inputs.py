def ask_data(message, validation, read=input):
    while True:
        try:
            return validation(read(message))
        except (TypeError, ValueError) as error:
            print(f"{error} Intenta nuevamente.")

