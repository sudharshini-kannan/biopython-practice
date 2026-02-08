from Bio import SeqIO

for record in SeqIO.parse("test.fasta", "fasta"):
    print("ID:", record.id)
    print("Sequence:", record.seq)
    print("Length:", len(record.seq))
    print("-" * 20)
print("GC%:", (record.seq.count("G")+record.seq.count("C"))/len(record.seq)*100)
