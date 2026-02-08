from Bio import SeqIO

input_file = "test.fastq"
output_file = "filtered.fastq"
summary_file = "summary.txt"

threshold = 35

total_reads = 0
passed_reads = 0
total_length = 0
total_quality = 0

passed_records = []


for record in SeqIO.parse(input_file, "fastq"):

    total_reads += 1

    seq_len = len(record.seq)
    total_length += seq_len

    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)
    total_quality += avg_q

    if avg_q >= threshold:
        passed_reads += 1
        passed_records.append(record)


# write filtered FASTQ
SeqIO.write(passed_records, output_file, "fastq")

# calculate stats
avg_length = total_length / total_reads
avg_quality = total_quality / total_reads


# write summary report
with open(summary_file, "w") as f:
    f.write(f"Total reads: {total_reads}\n")
    f.write(f"Passed reads: {passed_reads}\n")
    f.write(f"Average length: {avg_length:.2f}\n")
    f.write(f"Average quality: {avg_quality:.2f}\n")


print("Pipeline finished!")
print("Created:")
print(" - filtered.fastq")
print(" - summary.txt")
