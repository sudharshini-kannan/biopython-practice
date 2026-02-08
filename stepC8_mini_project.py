from Bio import SeqIO
from Bio.SeqRecord import SeqRecord

proteins = []

for record in SeqIO.parse("genes.fasta", "fasta"):

     
    protein = record.seq.translate(to_stop=True)

    parts = protein.split("*")

    count = 1

    for p in parts:
        if len(p) >= 3:   # keep longer proteins only
            new_record = SeqRecord(
                p,
                id=f"{record.id}_orf{count}",
                description="predicted protein"
            )
            proteins.append(new_record)
            count += 1

SeqIO.write(proteins, "proteins.fasta", "fasta")

print("Saved", len(proteins), "proteins to proteins.fasta")
