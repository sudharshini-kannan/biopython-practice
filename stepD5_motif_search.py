from Bio.Seq import Seq

seq = Seq("ATGCGTATATAGCGATGAAATGCGT")

motif = "ATG"

print("Sequence:", seq)
print("Motif:", motif)

for i in range(len(seq) - len(motif) + 1):
    if seq[i:i+3] == motif:
        print("Found at position:", i)
