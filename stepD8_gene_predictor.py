from Bio import SeqIO

output = open("predicted_proteins.fasta", "w")

count = 0

for record in SeqIO.parse("genes.fasta", "fasta"):

    seq = record.seq

    start = seq.find("ATG")   # find start codon

    if start != -1:
        protein = seq[start:].translate(to_stop=True)

        output.write(f">{record.id}\n{protein}\n")
        count += 1

output.close()

print(f"Saved {count} proteins to predicted_proteins.fasta")
