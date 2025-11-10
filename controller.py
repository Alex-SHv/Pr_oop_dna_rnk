from model import SequenceModel
from view import ConsoleView

class Controller:
    def __init__(self):
        self.model = SequenceModel(" ")
        self.view = ConsoleView()

    # ======= Логические методы =======
    def validate(self):
        seq = self.model.seq
        types = self.model.type()
        if types == "Unknown" or not seq:
            return False
        return True

    def transcribe(self):
        types = self.model.type()
        if types == "DNA":
            return self.model.seq.replace("T", "U")
        return "Error: transcription only for DNA!"

    def reverse_transcribe(self):
        types = self.model.type()
        if types == "RNA":
            return self.model.seq.replace("U", "T")
        return "Error: reverse transcription only for RNA!"

    def complement(self):
        pairs = {"A": "T", "T": "A", "G": "C", "C": "G", "U": "A"}
        result = []                     
        for b in self.model.seq:
            if b in pairs:              
                result.append(pairs[b])
            else:                       
                result.append(b)
        return "".join(result)

    def gc_content(self):
        seq = self.model.seq
        if not seq:
            return 0
        gc = seq.count("G") + seq.count("C")
        return round((gc / len(seq)) * 100, 2)

    # ======= Основной цикл программы =======
    def run(self):
        while True:
            self.view.print_menu()
            choice = self.view.prompt("Select an item: ")

            if choice == "1":
                seq = self.view.prompt("Enter the sequence: ").upper()
                self.model = SequenceModel(seq)
                self.view.show("The sequence has been updated.")
            elif choice == "2":
                self.view.show("Valid." if self.validate() else "Error!")
            elif choice == "3":
                self.view.show(self.transcribe())
            elif choice == "4":
                self.view.show(self.reverse_transcribe())
            elif choice == "5":
                self.view.show(f"Complementary circuit: {self.complement()}")
            elif choice == "6":
                gc = self.gc_content()
                self.view.show(f"Type: {self.model.type()}, GC%: {gc}%, length: {len(self.model.seq)}")
            elif choice == "0":
                self.view.show("Exit...")
                break
            else:
                self.view.show("Incorrect entry!")
show = Controller()
show.run()