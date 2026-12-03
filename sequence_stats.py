
def read_fasta(filename):
    sequences = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []
            else:
                sequence.append(line.upper())

        if header is not None:
            sequences.append((header, "".join(sequence)))

    return sequences


def analyze_sequence(header, seq):
    bases = ["A", "T", "G", "C"]

    counts = {base: seq.count(base) for base in bases}

    length = sum(counts.values())

    gc = counts["G"] + counts["C"]

    gc_content = (gc / length * 100) if length else 0

    print("\nSequence:", header)
    print("Length:", length)
    print("GC Content:", round(gc_content, 2), "%")
    print("Base Composition:", counts)


def main():
    filename = input("Enter FASTA filename: ")

    sequences = read_fasta(filename)

    if not sequences:
        print("No sequences found!")
        return

    for header, seq in sequences:
        analyze_sequence(header, seq)


if __name__ == "__main__":
    main()
