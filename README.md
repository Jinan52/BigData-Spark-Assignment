# Big Data – Apache Spark Assignment

This repository contains solutions to all five exercises from the Spark Training assignment.

## Exercise 1 – Spark Repartition
- Code: `spark-exercise1.py`
- Screenshot: `exercise1_spark_5_tasks.png`
- Result: Stage 2 completed with 5 tasks using `repartition(5)`.

## Exercise 2 – Distinct Words and Caching
- Code: `spark-exercise2.py`
- Screenshot: `exercise2_distinct_words.png`
- Result: 77,640 distinct word tokens.
- Used `cache()` to reuse the word-count RDD.

## Exercise 3 – Reading from Amazon S3
- Code: `spark-exercise3.py`
- Screenshot: `Capture3.PNG`
- Input: `s3a://spark-bigdata-204650103637/`
- Result: Successfully processed three books stored in Amazon S3.

## Exercise 4 – Longest Word
- Code: `spark-exercise4.py`
- Screenshot: `exercise4_longest_word.png`
- Result: `straightforwardness` – 19 letters.
- Used `reduce()` to find the longest alphabetic word.

## Exercise 5 – Most Words in a Line
- Code: `count_words_in_line.py`
- Screenshot: `exercise5_max_words_line.png`
- Result: Maximum of 51 words in a single line.

## Technologies
Python, PySpark, Apache Spark, Amazon EMR, HDFS, and Amazon S3.
