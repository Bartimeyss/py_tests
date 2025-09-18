import time

import matplotlib.pyplot as plt
from findpref import dictFind, bruteForce
from generator import generate


def timer(words, method):
    start_time = time.time()
    method(words)
    end_time = time.time()
    return end_time-start_time
    

def get_times(counts):
    dictFind_times = []
    bruteForce_times = []
    for count in counts:
        words = generate(length=10, total=count, equals=True, answer="Python")
        bruteForce_times.append(timer(words, bruteForce))
        dictFind_times.append(timer(words, dictFind))
    return bruteForce_times, dictFind_times


def main():
    min_count = 5
    max_count = 100
    step = 5
    counts = [x for x in range(min_count,max_count+step,step)]
    brutforce_times, dictFind_times = get_times(counts)
    plt.xlabel('Кол-во слов')
    plt.ylabel('Время выполнения')
    plt.title('Сравнение двух методов')
    plt.plot(counts, brutforce_times, color='green', marker='o', markersize=7, label="brutforce")
    plt.plot(counts, dictFind_times, color='blue', marker='o', markersize=7, label="dictFind")
    plt.show()


if __name__ == '__main__':
    main()
