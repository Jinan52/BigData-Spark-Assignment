import sys
from pyspark import SparkConf, SparkContext

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: count_words_in_line.py <input_folder>")
        sys.exit(1)

    conf = SparkConf().setAppName("count_words_in_line")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])

    non_empty_lines = text_file.filter(lambda line: len(line.split()) > 0)

    longest_line = non_empty_lines.map(
        lambda line: (len(line.split()), line)
    ).reduce(
        lambda a, b: a if a[0] >= b[0] else b
    )

    print("--------------------------------------------")
    print("Maximum number of words in a line:", longest_line[0])
    print("Line:", longest_line[1])
    print("--------------------------------------------")

    sc.stop()
