START_CODON = "ATG"

STOP_CODONS = {
    "TAA",
    "TAG",
    "TGA"
}



def find_orfs(sequence, frame):

    if frame not in [1,2,3]:
        raise ValueError("Frame must be 1, 2 or 3")

    start_position = frame - 1

    orfs = []

    i = start_position


    while i <= len(sequence)-3:

        codon = sequence[i:i+3]


        if codon == START_CODON:

            start = i


            j = i + 3


            while j <= len(sequence)-3:

                codon = sequence[j:j+3]


                if codon in STOP_CODONS:

                    end = j + 3


                    orfs.append(
                        {
                            "start": start + 1,
                            "end": end,
                            "length": end-start,
                            "sequence": sequence[start:end]
                        }
                    )

                    i = end
                    break


                j += 3


        i += 3


    return orfs



def longest_orf(sequence, frame):

    orfs = find_orfs(sequence, frame)


    if not orfs:
        return None


    return max(
        orfs,
        key=lambda x:x["length"]
    )



def longest_orf_in_file(sequences, frame):

    longest = None
    longest_id = None


    for identifier, sequence in sequences.items():

        result = longest_orf(sequence, frame)


        if result:

            if longest is None or result["length"] > longest["length"]:

                longest = result
                longest_id = identifier


    return longest_id, longest