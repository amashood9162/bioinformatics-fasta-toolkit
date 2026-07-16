from pathlib import Path

from parser import read_fasta

from statistics import (
    count_records,
    sequence_lengths,
    longest_sequences,
    shortest_sequences
)

from orf import (
    longest_orf_in_file
)

from repeats import (
    repeats_in_file,
    most_frequent_repeat
)



BASE_DIR = Path(__file__).resolve().parent.parent

file = BASE_DIR / "data" / "dna.example.fasta"



sequences = read_fasta(file)



print("\nTOTAL RECORDS")
print(count_records(sequences))



print("\nSEQUENCE LENGTHS")

for key,value in sequence_lengths(sequences).items():
    print(key,value)



print("\nLONGEST SEQUENCE")

length,ids = longest_sequences(sequences)

print(length)
print(ids)



print("\nSHORTEST SEQUENCE")

length,ids = shortest_sequences(sequences)

print(length)
print(ids)



print("\nLONGEST ORF")

orf_id,orf = longest_orf_in_file(
    sequences,
    frame=1
)


if orf:
    print("Sequence:",orf_id)
    print("Length:",orf["length"])
    print("Start:",orf["start"])
    print("ORF:",orf["sequence"])

else:
    print("No ORF found")



print("\nREPEATS")

repeat_data = repeats_in_file(
    sequences,
    n=6
)

print(repeat_data)



print("\nMOST FREQUENT REPEAT")

print(
    most_frequent_repeat(
        sequences,
        6
    )
)