from Bio import SeqIO

for record in SeqIO.parse("test.fastq", "fastq"):
    
    print("ID:", record.id)
    print("Sequence:", record.seq)
    print("Length:", len(record.seq))
    
    qualities = record.letter_annotations["phred_quality"]
    avg_q = sum(qualities) / len(qualities)
    
    print("Average Quality:", round(avg_q, 2))
    print("-------------------")
qualities = record.letter_annotations["phred_quality"]
