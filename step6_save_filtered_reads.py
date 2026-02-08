from Bio import SeqIO

threshold = 35

output_records = []

for record in SeqIO.parse("test.fastq", "fastq"):

    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)

    if avg_q >= threshold:
        output_records.append(record)


# write filtered reads to new file
SeqIO.write(output_records, "filtered.fastq", "fastq")

print("Filtering complete!")
print("Saved reads:", len(output_records))
print("Output file: filtered.fastq")
