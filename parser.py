def read_fasta(filepath):
    """
    Reads multi-FASTA file and returns dictionary:
    
    {
        identifier: sequence
    }
    """

    sequences = {}

    current_id = None
    current_sequence = []

    with open(filepath, "r") as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):

                if current_id is not None:
                    sequences[current_id] = "".join(current_sequence)

                current_id = line[1:].split()[0]
                current_sequence = []

            else:
                current_sequence.append(line)

        if current_id is not None:
            sequences[current_id] = "".join(current_sequence)

    return sequences