from Bio.Seq import Seq

dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")

print("DNA :", dna)

# translate DNA → protein
protein = dna.translate()

print("Protein :", protein)
dna.translate(to_stop=True)
dna.reverse_complement().translate()
dna = Seq("ATGAAATTTGGGCCC")

print("DNA :", dna)

# translate DNA → protein
protein = dna.translate()

print("Protein :", protein)