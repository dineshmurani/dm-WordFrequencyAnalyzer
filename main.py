'''
Enter your text: hello there how are hellos in this hello sentence

=== Word Frequency Analysis ===
Total words: 9
Unique words: 8
Average word length: 4.6

Top 5 Most Common Words:
1. hello: 2 times (22.22%)
2. there: 1 times (11.11%)
3. how: 1 times (11.11%)
4. are: 1 times (11.11%)
5. hellos: 1 times (11.11%)

Longest word: sentence (8 letters)
Shortest word: in (2 letters)
'''
## Solution1 Basic Implementation
import string
from collections import Counter

def analyze_text(text):
    # Clean the text
    cleaned = text.lower().translate(str.maketrans('', '', string.punctuation))
    words = cleaned.split()

    # Calculate statistics
    total_words = len(words)
    unique_words = len(set(words))
    avg_length = sum(len(word) for word in words) / total_words if total_words > 0 else 0

    # Count frequencies
    word_count = Counter(words)
    most_common = word_count.most_common(5)

    # Find longest and shortest words
    if words:
        longest = max(words, key=len)
        shortest = min(words, key=len)
    else:
        longest = shortest = ""

    return {
        'total': total_words,
        'unique': unique_words,
        'avg_length': avg_length,
        'most_common': most_common,
        'longest': longest,
        'shortest': shortest
    }

# Get user input
text = input("Enter your text: ")

# Analyze the text
results = analyze_text(text)

# Display results
print("\n=== Word Frequency Analysis ===")
print(f"Total words: {results['total']}")
print(f"Unique words: {results['unique']}")
print(f"Average word length: {results['avg_length']:.1f}")

print("\nTop 5 Most Common Words:")
for i, (word,count) in enumerate(results['most_common'], 1):
    percentage = (count / results['total']) * 100
    print(f"{i}. {word}: {count} times ({percentage:.2f}%)")

if results['longest']:
    print(f"\nLongest word: {results['longest']} ({len(results['longest'])} letters)")
    print(f"Shortest word: {results['shortest']} ({len(results['shortest'])} letters)")