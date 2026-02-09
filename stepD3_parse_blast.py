from Bio.Blast import NCBIXML

with open("blast_result.xml") as result_handle:
    blast_record = NCBIXML.read(result_handle)

print("Top BLAST hits:\n")

for alignment in blast_record.alignments[:3]:   # top 3 hits
    hsp = alignment.hsps[0]

    print("Title    :", alignment.title)
    print("Length   :", alignment.length)
    print("Score    :", hsp.score)
    print("Identity :", hsp.identities)
    print("-" * 40)
