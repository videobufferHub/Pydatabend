from .codecs import h261, h263, sorenson_h263


def databend(input_file):
    print("Available codecs:\n")
    print("1. Sorenson H.263")
    print("2. H.263")
    print("3. H.261")

    choice = input("\nSelect your codec: ")

    if choice == "1":
        sorenson_h263(input_file)
    elif choice == "2":
        h263(input_file)
    elif choice == "3":
        h261(input_file)
    else:
        print("Invalid codec!")
