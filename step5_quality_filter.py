from Bio import SeqIO

threshold = 35

for record in SeqIO.parse("test.fastq", "fastq"):

    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)

    if avg_q >= threshold:
        print(record.id, "PASSED", round(avg_q,2))
    else:
        print(record.id, "FAILED", round(avg_q,2))
