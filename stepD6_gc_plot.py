from Bio.Seq import Seq
import matplotlib.pyplot as plt

seq = Seq("ATGCGCGCGTTTATATATGCGCGCGATATATATGCGC")

window = 5
gc_values = []

for i in range(len(seq) - window + 1):
    fragment = seq[i:i+window]
    gc = (fragment.count("G") + fragment.count("C")) / window * 100
    gc_values.append(gc)

plt.plot(gc_values)
plt.xlabel("Window position")
plt.ylabel("GC %")
plt.title("GC Content Plot")
plt.show()
