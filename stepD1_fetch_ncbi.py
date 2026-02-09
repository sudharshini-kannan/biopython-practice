from Bio import Entrez, SeqIO

# IMPORTANT: put your email here
Entrez.email = "thoughtnebula30@gmail.com"

# Example accession
accession = "NM_000551"

# fetch from NCBI nucleotide database
handle = Entrez.efetch(db="nucleotide", id=accession, rettype="fasta", retmode="text")

record = SeqIO.read(handle, "fasta")
handle.close()

print("ID      :", record.id)
print("Name    :", record.name)
print("Length  :", len(record.seq))
print("Sequence:\n", record.seq)
