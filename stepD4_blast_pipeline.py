from Bio import SeqIO
from Bio.Blast import NCBIWWW, NCBIXML
import time

output = open("blast_summary.txt", "w")

for record in SeqIO.parse("genes.fasta", "fasta"):

    print(f"Running BLAST for {record.id} ...")

    result_handle = NCBIWWW.qblast(
        "blastn",
        "nt",
        record.seq
    )

    blast_record = NCBIXML.read(result_handle)

    alignment = blast_record.alignments[0]   # best hit
    hsp = alignment.hsps[0]

    line = f"{record.id}\t{alignment.title}\tScore:{hsp.score}\n"
    output.write(line)

    result_handle.close()

    time.sleep(3)   # polite delay for NCBI

output.close()

print("Finished ✅ Results saved in blast_summary.txt")
