from Bio.Seq import Seq

dna = Seq("TTTATGAAAGGGCCCTAAATGCCCCCTAGTTTATGTAA")

protein = dna.translate()

print("Translated protein:", protein)

parts = protein.split("*")   # split at stop codons

print("\nPossible ORFs:")

for p in parts:
    if len(p) >= 3:   # keep longer proteins only
        print(p)
