

import re
from collections import Counter

# ACME Inc. News Article
ARTICLE_TEXT = """
ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the "Apple Pie Master," this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. "This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results," Doe explained.

Unpacking the Technology

The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, "The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one."

Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

User-Friendly Features

ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. "We want to cater to all taste preferences, from the traditional to the adventurous," said marketing director, Tom Nguyen.

The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

Environmental and Economic Impact

ACME Inc. is also proud of the Apple Pie Master's environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. "Sustainability is at the core of all our product designs," emphasized environmental consultant Lisa Green, who collaborated on the project.

Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

Market Response and Availability

The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, "It's like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings."

ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

The Future of Automated Baking

Looking ahead, ACME Inc. plans to expand its range of automated baking machines. "The Apple Pie Master is just the beginning," said CEO Jane Doe. "We're exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking."

The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations.
"""


# Function 1: Count specific word occurrences
def count_specific_word(text, search_word):
    """
    Counts occurrences of a specific word in text (case-insensitive).
    
    Args:
        text (str): The text to search through
        search_word (str): The word to search for
    
    Returns:
        int: Count of occurrences (0 if none found)
    """
    if not text or not search_word:
        return 0
    
    text_lower = text.lower()
    search_lower = search_word.lower()
    
    pattern = r'\b' + re.escape(search_lower) + r'\b'
    matches = re.findall(pattern, text_lower)
    
    return len(matches)


# Function 2: Identify most common word
def identify_most_common_word(text):
    """
    Identifies the most common word in text.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        str: Most common word (None if text is empty)
    """
    if not text or text.strip() == "":
        return None
    
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    
    if not words:
        return None
    
    word_counts = Counter(words)
    most_common = word_counts.most_common(1)
    
    return most_common[0][0] if most_common else None


# Function 3: Calculate average word length
def calculate_average_word_length(text):
    """
    Calculates average word length excluding punctuation.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        float: Average word length (0 if text is empty)
    """
    if not text or text.strip() == "":
        return 0.0
    
    words = re.findall(r'\b[a-zA-Z]+\b', text)
    
    if not words:
        return 0.0
    
    total_length = sum(len(word) for word in words)
    average = total_length / len(words)
    
    return float(average)


# Function 4: Count paragraphs
def count_paragraphs(text):
    """
    Counts paragraphs based on empty lines between text blocks.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: Number of paragraphs (1 if text is empty)
    """
    if not text or text.strip() == "":
        return 1
    
    paragraphs = re.split(r'\n\s*\n', text.strip())
    non_empty_paragraphs = [p for p in paragraphs if p.strip()]
    
    return len(non_empty_paragraphs) if non_empty_paragraphs else 1


# Function 5: Count sentences
def count_sentences(text):
    """
    Counts sentences based on punctuation marks (. ! ?).
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: Number of sentences (1 if text is empty)
    """
    if not text or text.strip() == "":
        return 1
    
    sentences = re.split(r'[.!?]+', text)
    non_empty_sentences = [s for s in sentences if s.strip()]
    
    return len(non_empty_sentences) if non_empty_sentences else 1


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main function demonstrating all requirements"""
    
    print("=" * 80)
    print("ACME INC. NEWS ARTICLE - TEXT ANALYSIS")
    print("=" * 80)
    print()
    
    # Display article preview
    print("Article Preview:")
    print("-" * 80)
    preview = ARTICLE_TEXT.strip()[:200] + "..."
    print(preview)
    print("-" * 80)
    print()
    
    # ========================================================================
    # BASIC ANALYSIS (Using WHILE LOOP - Required)
    # ========================================================================
    print("COMPREHENSIVE ANALYSIS RESULTS:")
    print("=" * 80)
    
    # Store analysis tasks in a list
    analysis_results = []
    analysis_results.append(("Total Paragraphs", count_paragraphs(ARTICLE_TEXT)))
    analysis_results.append(("Total Sentences", count_sentences(ARTICLE_TEXT)))
    analysis_results.append(("Average Word Length", f"{calculate_average_word_length(ARTICLE_TEXT):.2f} characters"))
    analysis_results.append(("Most Common Word", f"'{identify_most_common_word(ARTICLE_TEXT)}'"))
    
    # WHILE LOOP implementation (REQUIRED)
    index = 0
    while index < len(analysis_results):
        metric, value = analysis_results[index]
        print(f"✓ {metric}: {value}")
        index += 1
    
    print()
    
    # ========================================================================
    # WORD FREQUENCY ANALYSIS (Using FOR LOOP - Required)
    # ========================================================================
    print("WORD FREQUENCY ANALYSIS:")
    print("-" * 80)
    
    # Key terms to search for
    search_terms = [
        "ACME", "Apple", "Pie", "Master", "machine", 
        "baking", "technology", "AI", "Inc"
    ]
    
    # FOR LOOP implementation (REQUIRED)
    for term in search_terms:
        count = count_specific_word(ARTICLE_TEXT, term)
        
        # IF/ELSE statement (REQUIRED)
        if count > 0:
            print(f"  • '{term}': {count} occurrence(s)")
        else:
            print(f"  • '{term}': Not found in article")
    
    print()
    
    # ========================================================================
    # DETAILED STATISTICS
    # ========================================================================
    print("DETAILED STATISTICS:")
    print("-" * 80)
    
    # Extract all words for additional analysis
    all_words = re.findall(r'\b[a-zA-Z]+\b', ARTICLE_TEXT.lower())
    unique_words = len(set(all_words))
    total_words = len(all_words)
    
    print(f"  • Total Words: {total_words}")
    print(f"  • Unique Words: {unique_words}")
    print(f"  • Vocabulary Richness: {(unique_words/total_words)*100:.1f}%")
    
    print()
    
    # ========================================================================
    # TOP 10 MOST COMMON WORDS
    # ========================================================================
    print("TOP 10 MOST COMMON WORDS:")
    print("-" * 80)
    
    word_counts = Counter(all_words)
    
    rank = 1
    for word, count in word_counts.most_common(10):
        print(f"  {rank}. '{word}': {count} times")
        rank += 1
    
    print()
    
    # ========================================================================
    # EDGE CASE TESTING
    # ========================================================================
    print("EDGE CASE VALIDATION:")
    print("=" * 80)
    
    test_cases = {
        "Empty string": "",
        "Single word": "Technology",
        "Single sentence": "ACME Inc. is innovative.",
        "Multiple sentences": "First. Second! Third?"
    }
    
    for test_name, test_text in test_cases.items():
        print(f"\n{test_name}:")
        print(f"  Input: '{test_text}'")
        print(f"  Paragraphs: {count_paragraphs(test_text)}")
        print(f"  Sentences: {count_sentences(test_text)}")
        print(f"  Avg Length: {calculate_average_word_length(test_text):.2f}")
        print(f"  Most Common: {identify_most_common_word(test_text)}")
    
    print()
    print("=" * 80)
    print("ANALYSIS COMPLETE!")
    print("=" * 80)


# Execute the program
if __name__ == "__main__":
    main()
