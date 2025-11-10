class ConsoleView:
    def print_menu(self):
        print("\n DNA/RNA Console :")
        print("1) Enter sequence")
        print("2) Check validity")
        print("3) DNA → RNA (transcription)")
        print("4) RNA → DNA (reverse transcription)")
        print("5) Complementary strand")
        print("6) Show GC% and length")
        print("0) Output")

    def prompt(self, ms):
        return input(ms)

    def show(self, ms):
        print(ms)