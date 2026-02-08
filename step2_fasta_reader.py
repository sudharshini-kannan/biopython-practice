from Bio import SeqIO

# read fasta file
for record in SeqIO.parse("test.fasta", "fasta"):
    
    seq = record.seq
    
    print("ID:", record.id)
    print("Sequence:", seq)
    print("Length:", len(seq))
    
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
    print("GC%:", round(gc, 2))
    
    print("-------------------")
