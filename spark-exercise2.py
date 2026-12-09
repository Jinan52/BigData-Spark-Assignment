import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: wordcount <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("python-word-count-exercise2")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("hdfs://" + sys.argv[1])

    all_words = text_file.flatMap(lambda line: line.split(" ")) \
        .map(lambda word: (word, 1)) \
        .reduceByKey(lambda a, b: a + b) \
        .cache()

    counts = all_words.filter(lambda x: len(x[0]) > 5)

    result = counts.takeOrdered(40, key=lambda x: -x[1])

    print("--------------------------------------------")
    print(*result, sep="\n")
    print("--------------------------------------------")

    distinct_count = all_words.count()
    print("Total distinct words:", distinct_count)

    sc.stop()
