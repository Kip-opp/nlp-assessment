# NLP Assessment

This repository contains a Python script designed to perform a series of natural language processing (NLP) analyses on a sample news article. The objective of the assessment is to demonstrate proficiency with Python programming constructs while implementing text processing functions and iterating through data using loops and conditionals.

## 📌 Features

- **Article Preview**: Displays a truncated view of the sample text.
- **Basic Text Analysis** (using a `while` loop):
  - Paragraph count
  - Sentence count
  - Average word length (excluding punctuation)
  - Most common word
- **Word Frequency Search** (using a `for` loop and `if/else` statements):
  - Checks occurrence of predefined keywords (e.g. "ACME", "Apple", "technology").
- **Detailed Statistics**:
  - Total word count
  - Unique word count
  - Vocabulary richness percentage
- **Top 10 Most Common Words**: Ranks the most frequent words in the article.
- **Edge Case Validation**: Exercises functions with special input values (empty string, single word, etc.) to ensure robustness.

## 🛠️ Technical Details

- Written in Python 3
- Leverages the `re` module for regular expressions and `collections.Counter` for counting word occurrences.
- Functions are modular and include docstrings for clarity.
- Demonstrates required control flow structures (`while`, `for`, `if/else`) as part of the assignment.

## 🚀 Usage

1. **Clone the repository**
   ```bash
   git clone <repository_url>
   cd nlp-assessment
   ```

2. **Run the script**
   ```bash
   python pythonAssessment.py
   ```

   The program will output various analyses to the terminal, accompanied by separators and descriptive messages.

## ✅ Expected Output

Running the script produces a comprehensive breakdown of the sample article, including statistics, keyword occurrences, and edge case results. All messages are printed in a human-readable format using simple text-based separators.

## 🧪 Extending or Modifying

- To replace the sample article, update the `ARTICLE_TEXT` constant.
- New analysis functions can be added and invoked in the `main()` demonstration block.
- Additional keywords for frequency checks can be edited in `search_terms`.

## 📄 License

This project is provided for educational and assessment purposes. Feel free to adapt and build upon the code.

---
*Prepared as part of an NLP programming assessment in Python.*
