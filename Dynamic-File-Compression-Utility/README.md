# 🗜️ Dynamic File Compression Utility

A robust, lossless file compression tool built entirely from scratch using Python. This project utilizes Data Structures and Algorithms (DSA)—specifically **Huffman Coding**, **Min-Heaps**, and **Binary Trees**—to compress standard text files into optimized binary files, significantly reducing file size.

## 🚀 Problem Statement
Data storage and bandwidth are finite resources. Storing text using standard ASCII encoding wastes space because every character (frequent or rare) uses the same 8 bits. This utility solves that by dynamically generating variable-length prefix codes, ensuring frequent characters take up fewer bits.

## 🧠 DSA Concepts Applied
*   **Hash Maps (Dictionaries):** To calculate character frequencies in O(N) time.
*   **Priority Queues (Min-Heap):** To efficiently build the Huffman Tree in O(N log N) time.
*   **Binary Trees:** To represent prefix codes and ensure no binary code is a prefix of another.
*   **Bitwise Manipulation:** To pack binary strings into physical 8-bit bytes for file storage.

## 📂 Folder Structure
\`\`\`text
├── input_files/          # Place your .txt files here
├── compressed_files/     # Output destination for .bin files
├── decompressed_files/   # Output destination for recovered files
├── src/                  # Core algorithmic logic
│   └── huffman.py        
└── main.py               # CLI Entry point
\`\`\`

## 🛠️ How to Run
1. Clone the repository.
2. Place any text file in `input_files/`.
3. Open terminal and run `python main.py`.
4. Follow the terminal prompts to compress or decompress.

## 📊 Sample Output
\`\`\`text
=== Dynamic File Compression Utility ===
Type 'C' to compress or 'D' to decompress: C
Enter the input filename (e.g., sample.txt): sample.txt
Compressing...
Compressed file saved at compressed_files/sample.bin

--- Compression Report ---
Original Size:   10480 bytes
Compressed Size: 5600 bytes
Space Saved:     46.56%
--------------------------
\`\`\`