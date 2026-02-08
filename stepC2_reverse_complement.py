from Bio.Seq import Seq

dna = Seq("TTTATGAAACCCGGGTTTAA")

print("Original DNA        :", dna)

# reverse complement
rev = dna.reverse_complement()
print("Reverse Complement :", rev)

# translate both strands
print("Protein (forward)  :", dna.translate())
print("Protein (reverse)  :", rev.translate())
