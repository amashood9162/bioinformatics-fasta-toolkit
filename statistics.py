def count_records(sequences):
    return len(sequences)



def sequence_lengths(sequences):

    lengths = {}

    for identifier, sequence in sequences.items():
        lengths[identifier] = len(sequence)

    return lengths



def longest_sequences(sequences):

    lengths = sequence_lengths(sequences)

    longest_length = max(lengths.values())

    identifiers = [
        key for key,value in lengths.items()
        if value == longest_length
    ]

    return longest_length, identifiers



def shortest_sequences(sequences):

    lengths = sequence_lengths(sequences)

    shortest_length = min(lengths.values())

    identifiers = [
        key for key,value in lengths.items()
        if value == shortest_length
    ]

    return shortest_length, identifiers