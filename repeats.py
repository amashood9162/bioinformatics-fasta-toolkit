def find_repeats(sequence, n):

    repeats = {}


    for i in range(len(sequence)-n+1):

        substring = sequence[i:i+n]


        if substring in repeats:
            repeats[substring] += 1

        else:
            repeats[substring] = 1


    return {
        key:value
        for key,value in repeats.items()
        if value > 1
    }



def repeats_in_file(sequences,n):

    all_repeats = {}


    for identifier, sequence in sequences.items():

        repeats = find_repeats(sequence,n)


        for repeat,count in repeats.items():

            if repeat in all_repeats:
                all_repeats[repeat] += count

            else:
                all_repeats[repeat] = count


    return all_repeats



def most_frequent_repeat(sequences,n):

    repeats = repeats_in_file(sequences,n)


    if not repeats:
        return None


    return max(
        repeats,
        key=repeats.get
    )