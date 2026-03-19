import tkinter as tk

def analyze_text():
    text = entry.get("1.0", tk.END).strip()
    
    if text == "":
        result.config(text="Enter some text")
        return
    
    words = text.split()
    word_count = len(words)
    char_count = len(text)
    
    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for char in text if char in vowels)
    
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    
    most_common = max(freq, key=freq.get)
    
    result.config(
        text=f"Words: {word_count} | Chars: {char_count} | Vowels: {vowel_count} | Common: {most_common}"
    )

root = tk.Tk()
root.title("Text Analyzer")
root.geometry("400x300")

entry = tk.Text(root, font=("Consolas", 12), height=5)
entry.pack(pady=10)

button = tk.Button(root, text="Analyze", font=("Consolas", 12), command=analyze_text)
button.pack(pady=5)

result = tk.Label(root, text="", font=("Consolas", 12), wraplength=350)
result.pack(pady=10)

root.mainloop()