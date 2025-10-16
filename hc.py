import heapq
from collections import Counter

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def generate_huffman_codes(root, code, codes_dict):
    # Base case
    if root is None:
        return
    # Leaf node - store the code
    if root.char is not None:
        codes_dict[root.char] = code if code else "0"
        return
    # Traverse left (0) and right (1)
    generate_huffman_codes(root.left, code + "0", codes_dict)
    generate_huffman_codes(root.right, code + "1", codes_dict)


def huffman_encoding(data):
    if not data:
        return {}
    
    # Count character frequencies
    freq_dict = Counter(data)
    
    # Create min heap
    heap = [Node(char, freq) for char, freq in freq_dict.items()]
    heapq.heapify(heap)
    
    # Handle single character
    if len(heap) == 1:
        return {heap[0].char: "0"}
    
    # Build Huffman Tree
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    
    # Generate codes
    root = heap[0]
    codes_dict = {}
    generate_huffman_codes(root, "", codes_dict)
    return codes_dict


# Driver Code
data = input("Enter the string to encode: ")

if not data:
    print("Error: Empty string!")
else:
    codes = huffman_encoding(data)
    
    print("\nHuffman Codes:")
    for char in sorted(codes):
        print(f"'{char}': {codes[char]}")
    
    encoded_data = "".join([codes[char] for char in data])
    print(f"\nEncoded string:\n{encoded_data}")
    
    # Compression stats
    original_bits = len(data) * 8
    encoded_bits = len(encoded_data)
    ratio = (1 - encoded_bits / original_bits) * 100
    print(f"\nCompression: {original_bits} bits → {encoded_bits} bits ({ratio:.1f}%)")