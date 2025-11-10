class SequenceModel:
    def __init__(self, seq=" "):
        self.seq = seq.upper()
 
    def type(self):
        seq = self.seq.strip()
        if not seq:
            return "Unknown"    
        seq_set = set(seq)
        dna = {'A', 'T', 'G', 'C'}
        rna = {'A', 'U', 'G', 'C'}
        for b in self.seq:
            if b not in dna:
                 break
        else:
            return "DNA"
        for b in self.seq:
            if b not in rna:
                break
        else:
            return "RNA"
        return "Unknown"