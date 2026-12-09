import sys
from pyspark import SparkConf, SparkContext

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: spark-exercise4.py <input_folder>")
        sys.exit(1)

    conf = SparkConf().setAppName("spark-exercise4-longest-word")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])

    words = text_file.flatMap(lambda line: line.split())

    clean_words = words.map(lambda word: word.rstrip(",.")) \
        .filter(lambda word: word.isalpha())

    longest_word = clean_words.reduce(
        lambda a, b: a if len(a) >= len(b) else b
    )

    print("--------------------------------------------")
    print("Longest word:", longest_word)
    print("Number of letters:", len(longest_word))
    print("--------------------------------------------")

    sc.stop()
