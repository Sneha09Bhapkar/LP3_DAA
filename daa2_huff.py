import heapq

# Node structure for Huffman Tree
class Node:
    def _init_(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # For priority queue comparison
    def _lt_(self, other):
        return self.freq < other.freq


# Function to generate Huffman codes
def generate_codes(root, code, huffman_codes):
    if root is None:
        return

    # If leaf node → store the code
    if root.char is not None:
        huffman_codes[root.char] = code

    generate_codes(root.left, code + "0", huffman_codes)
    generate_codes(root.right, code + "1", huffman_codes)


# Huffman Encoding main function
def huffman_encoding(text):
    # Step 1: Count frequency of each character
    freq = {}
    for char in text:
        freq[char] = freq.get(char, 0) + 1

    # Step 2: Create a priority queue (min-heap)
    heap = []
    for char, frequency in freq.items():
        heap.append(Node(char, frequency))
        
    heapq.heapify(heap)

    # Step 3: Build Huffman Tree using greedy approach
    while len(heap) > 1:
        node1 = heapq.heappop(heap)
        node2 = heapq.heappop(heap)

        merged = Node(None, node1.freq + node2.freq)
        merged.left = node1
        merged.right = node2

        heapq.heappush(heap, merged)

    root = heap[0]

    # Step 4: Generate Huffman Codes
    huffman_codes = {}
    generate_codes(root, "", huffman_codes)

    return huffman_codes


# -------- MAIN PROGRAM --------
text = "hello world"
codes = huffman_encoding(text)

print("Character\tHuffman Code")
for char, code in codes.items():
    print(char, "\t\t", code)
