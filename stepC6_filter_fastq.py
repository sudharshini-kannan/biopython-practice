from Bio import SeqIO

good_reads = []

for record in SeqIO.parse("test.fastq", "fastq"):
    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)

    if avg_q >= 30:   # keep good reads only
        good_reads.append(record)

SeqIO.write(good_reads, "good_reads.fastq", "fastq")

print("Saved", len(good_reads), "good reads")

good_reads = []

for record in SeqIO.parse("test.fastq", "fastq"):
    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)

    if avg_q >= 40:   # keep good reads only
        good_reads.append(record)

SeqIO.write(good_reads, "good_reads.fastq", "fastq")

print("Saved", len(good_reads), "good reads")
