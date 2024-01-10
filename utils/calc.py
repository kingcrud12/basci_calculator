class Calc:
    
    def menu(self):
        print("\n--- Menu Calculatrice ---")
        print("1. Add | 2. Subtract | 3. Multiply | 4. Divide")
    
    def get_inputs(self):
        while True:
            try:
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))
                return a, b
            except ValueError:
                print(" Erreur : Vous devez saisir des nombres entiers !")

    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("La division par zéro est impossible.")
        return a / b
    
    def run(self):
        self.menu()
        choice = input("Enter choice (1/2/3/4): ")
        
        if choice not in ['1', '2', '3', '4']:
            print("Choix invalide.")
            return

        a, b = self.get_inputs()
        
        try:
            if choice == '1':
                print(f"Result: {self.add(a, b)}")
            elif choice == '2':
                print(f"Result: {self.subtract(a, b)}")
            elif choice == '3':
                print(f"Result: {self.multiply(a, b)}")
            elif choice == '4':
                print(f"Result: {self.divide(a, b)}")
        except ZeroDivisionError as e:
            print(f" {e}")
        except Exception as e:
            print(f" Une erreur inattendue est survenue : {e}")