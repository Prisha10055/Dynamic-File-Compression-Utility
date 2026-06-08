import os
import sys
from src.huffman import HuffmanCoding

def calculate_ratio(original_path, compressed_path):
    original_size = os.path.getsize(original_path)
    compressed_size = os.path.getsize(compressed_path)
    ratio = (1 - (compressed_size / original_size)) * 100
    
    print("\n--- Compression Report ---")
    print(f"Original Size:   {original_size} bytes")
    print(f"Compressed Size: {compressed_size} bytes")
    print(f"Space Saved:     {ratio:.2f}%")
    print("--------------------------\n")

if __name__ == "__main__":
    print("=== Dynamic File Compression Utility ===")
    
    # Ensure directories exist
    os.makedirs("input_files", exist_ok=True)
    os.makedirs("compressed_files", exist_ok=True)
    os.makedirs("decompressed_files", exist_ok=True)

    print("Starting Full Cycle: Compression -> Decompression")
    input_file = input("Enter the input filename (e.g., sample.txt): ")
    input_path = os.path.join("input_files", input_file)
    
    if not os.path.exists(input_path):
        print(f"Error: File '{input_file}' not found in 'input_files' directory.")
        sys.exit()

    # 1. Setup paths
    compressed_path = os.path.join("compressed_files", input_file.replace('.txt', '.bin'))
    decompressed_path = os.path.join("decompressed_files", input_file.replace('.txt', '_recovered.txt'))
    
    # 2. Run Compression
    huffman = HuffmanCoding(input_path)
    huffman.compress(compressed_path)
    
    # 3. Print Report
    calculate_ratio(input_path, compressed_path)

    # 4. Run Decompression immediately while the dictionary is still in memory!
    huffman.decompress(compressed_path, decompressed_path)
    print("\nSuccess! Check your folders for the outputs.")