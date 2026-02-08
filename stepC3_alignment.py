from Bio import Align

seq1 = "ATGCTAG"
seq2 = "ATGATAG"

aligner = Align.PairwiseAligner()

# scoring
aligner.match_score = 1
aligner.mismatch_score = -1
aligner.gap_score = -2

alignments = aligner.align(seq1, seq2)

print("Best score:", alignments.score)
print(alignments[0])
seq1 = "ATGCTAG"
seq2 = "ATGCTGG"

aligner = Align.PairwiseAligner()

# scoring
aligner.match_score = 1
aligner.mismatch_score = -1
aligner.gap_score = -2

alignments = aligner.align(seq1, seq2)

print("Best score:", alignments.score)
print(alignments[0])