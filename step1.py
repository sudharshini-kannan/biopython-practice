from Bio.Seq import Seq

# create DNA sequence
dna = Seq("ATGCGTAGCTA")

print("Sequence:", dna)

# length
print("Length:", len(dna))

# base counts
print("A:", dna.count("A"))
print("T:", dna.count("T"))
print("G:", dna.count("G"))
print("C:", dna.count("C"))
# print("C:", dna.count("C"))

# GC content
gc = (dna.count("G") + dna.count("C")) / len(dna) * 100
print("GC%:", round(gc, 2))

# reverse complement
print("Reverse Complement:", dna.reverse_complement())
