from Bio import SeqIO

for record in SeqIO.parse("test.fastq", "fastq"):
    print("ID:", record.id)
    print("Sequence:", record.seq)
    print("Length:", len(record.seq))

    qualities = record.letter_annotations["phred_quality"]
    print("Quality scores:", qualities)
    print("Average quality:", sum(qualities)/len(qualities))

    print("-" * 25)
if sum(qualities)/len(qualities) < 30:
    print("Low quality read")
