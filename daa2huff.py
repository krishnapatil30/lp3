# Create a node
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None


# Find frequency of each character
def huffman_encoding(string):
    freq = {}

    for char in string:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    nodes = []

    for char in freq:
        nodes.append(Node(char, freq[char]))

    # Build Huffman tree using greedy strategy
    while len(nodes) > 1:

        nodes.sort(key=lambda x: x.freq)

        left = nodes.pop(0)
        right = nodes.pop(0)

        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right

        nodes.append(new_node)

    # Generate Huffman codes
    codes = {}

    def generate_codes(node, code):
        if node.char is not None:
            codes[node.char] = code if code else "0"
            return

        generate_codes(node.left, code + "0")
        generate_codes(node.right, code + "1")

    generate_codes(nodes[0], "")

    # Display Huffman codes
    print("\nCharacter | Huffman Code")

    for char, code in codes.items():
        print("    ", char, "    |", code)


# Main program
string = input("Enter string to be encoded: ")

if string:
    huffman_encoding(string)
else:
    print("Please enter a valid string.")
'''
Huffman Coding is a lossless data compression technique used to reduce the size of data.

It assigns shorter binary codes to frequently occurring characters and longer codes to less frequent characters.

It uses a Greedy Algorithm to build a Huffman Tree by repeatedly combining the two nodes with the smallest frequencies.

The left branch represents 0 and the right branch represents 1, generating unique binary codes for each character.
'''
