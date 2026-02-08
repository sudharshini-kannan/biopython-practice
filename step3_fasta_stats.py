from Bio import SeqIO

total_sequences = 0
total_length = 0
longest_length = 0
gc_count = 0

for record in SeqIO.parse("test.fasta", "fasta"):
    
    seq = record.seq
    length = len(seq)

    total_sequences += 1
    total_length += length
    gc_count += seq.count("G") + seq.count("C")

    if length > longest_length:
        longest_length = length


avg_length = total_length / total_sequences
gc_percent = (gc_count / total_length) * 100


print("Total sequences:", total_sequences)
print("Total bases:", total_length)
print("Average length:", round(avg_length, 2))
print("Longest sequence:", longest_length)
print("Overall GC%:", round(gc_percent, 2))
