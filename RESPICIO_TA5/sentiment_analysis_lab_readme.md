# Sentiment Analysis - Laboratory Activity 2

**Course:** CS0065 (Intelligent Systems)    
**Topic:** Technical Assesment 5

## Overview

This repository contains the Python implementations for **Laboratory Activity 2: Sentiment Analysis**. The activity demonstrates basic Natural Language Processing (NLP) techniques for determining the emotional tone of text using two approaches:

1. **TextBlob Polarity Analysis:** Classifies 10 user-provided sentences as Positive, Neutral, or Negative based on sentiment polarity scores and prints a summary count.
2. **Lexicon-Based Tone Analysis (Challenge):** Evaluates the happiness and sadness levels of user-provided sentences by counting matching words against separate public positive and negative word datasets.

## Files Included

* `Respicio_TA5_Sentiment.py` - Implements Part VI (TextBlob Sentiment Analysis) with a 10-sentence loop and sentiment summary.
* `RESPICIO_TA5_CHALLENGE.py` - Implements Part VII (Challenge) using `number_happy(sentence)` and `number_sad(sentence)` backed by the Hu & Liu Opinion Lexicon via NLTK.

## Prerequisites

* Python 3.x
* `textblob` library
* `nltk` library (installed automatically with `textblob`, or installed manually)

## Installation

Install the required Python packages using `pip`:

```bash
pip install textblob nltk
```

Note: When running `RESPICIO_TA5_CHALLENGE.py` for the first time, the script automatically downloads the public `opinion_lexicon` dataset from NLTK.

## Usage

### Part VI: TextBlob Sentiment Analysis

Run the script from your terminal:

```bash
python Respicio_TA5_Sentiment.py
```

The program prompts you to enter 10 sentences one by one. For each sentence, TextBlob computes a polarity score $p$ within the range $[-1, 1]$ and classifies the sentiment as:

* **Negative:** $p < 0$
* **Neutral:** $p = 0$
* **Positive:** $0 < p \le 1$

After the 10th sentence, the program displays a summary of the total Positive, Neutral, and Negative counts.

### Part VII: Challenge (Happy vs. Sad Word Counter)

Run the script from your terminal:

```bash
python RESPICIO_TA5_CHALLENGE.py
```

The program continuously prompts for a sentence and evaluates it using two functions:

* `number_happy(sentence)` - Counts words in the sentence that appear in the positive words dataset.
* `number_sad(sentence)` - Counts words in the sentence that appear in the negative words dataset.

Based on the counts, the program outputs the number of happy words, the number of sad words, and the overall tone:

* **Positive (Happy):** Happy word count is greater than sad word count.
* **Negative (Sad):** Sad word count is greater than happy word count.
* **Neutral:** Both counts are equal.

Type `exit` and press Enter to stop the program.

## Sample Output

### Part VI
```text
Enter sentence 1: I love studying intelligent systems.
Positive
Enter sentence 2: Today is Friday.
Neutral
Enter sentence 3: The weather is terrible today.
Negative
...
Sentiment Analysis Summary
Positive: 4
Neutral: 3
Negative: 3
```

### Part VII
```text
Enter a sentence: I was happy today but then it rained so I was sad
Number of happy words: 1
Number of sad words: 1
Analysis: Neutral (The tone of the sentence is neutral.)

Enter a sentence: exit
```

## References

* Artasanchez, A., & Joshi, P. (2020). *Artificial Intelligence with Python: Your Complete Guide to Building Intelligent Apps Using Python 3.x* (2nd ed.). Packt Publishing.
* Hu, M., & Liu, B. (2004). *Opinion Lexicon* (via NLTK `opinion_lexicon` corpus).
* TextBlob Documentation: https://textblob.readthedocs.io/