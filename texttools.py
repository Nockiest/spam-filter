import os

# returns num lines and num words

def count_rows_and_words(filename: str):
    num_lines = 0
    count_words = 0
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            num_lines += 1
            count_words += len(line.strip().split())
    return (num_lines, count_words)
    
def compute_word_frequencies(filename: str):
    path = os.path.join(os.path.dirname(__file__), filename)
    word_frequencies = {}
    with open(path, 'r',  encoding="utf-8") as file:
        contents = file.read()
        words = contents.strip().split()
        for word in words:
            if not word in word_frequencies:
                word_frequencies[word] = 1
            else:
                word_frequencies[word] += 1
    return word_frequencies

if __name__ == "__main__":
    path = os.path.join(os.path.dirname(__file__), "text.txt")
    lines, words = count_rows_and_words(path)
    print(f"Lines: {lines}, words: {words}")