from Bio.Blast import NCBIWWW
from Bio import SeqIO

# read your sequence from fasta (from D1 or any fasta)
# SeqIO.read() for ONLY ONE sequence
# SeqIO.parse()for MULTIPLE sequences

#record = SeqIO.read("genes.fasta", "fasta")
record = next(SeqIO.parse("genes.fasta", "fasta"))


print("Running BLAST... please wait ⏳")

result_handle = NCBIWWW.qblast(
    program="blastn",        # nucleotide BLAST
    database="nt",           # NCBI nucleotide database
    sequence=record.seq
)

with open("blast_result.xml", "w") as out_handle:
    out_handle.write(result_handle.read())

result_handle.close()

print("BLAST finished ✅")
print("Results saved to blast_result.xml")
