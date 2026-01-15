import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing is a fundamental skill for computer users.",
    "Practice makes perfect when it comes to typing speed.",
    "Consistency is key to improving your typing abilities.",
    "Accuracy is more important than speed in typing.",
]

def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()
    test_words = test_sentence.split()
    correct_words = 0

    for uw, tw in zip(user_words, test_words):
        if uw == tw:
            correct_words += 1

    accuracy = (correct_words / len(test_words)) * 100
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can!\n")
    print(test_sentence)
    print()
    input("Press Enter when you are ready!\n")
    start_time = time.time()
    user_input = input("Start typing....\n")
    end_time = time.time()
    time_taken = end_time - start_time
    word_count = len(user_input.split())

    print("Results: ")
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words typed: {word_count} words")
    print(f"Typing speed: {(word_count / (time_taken/60)):.2f} words per minute")
    accuracy = measure_accuracy(user_input, test_sentence)
    print(f"Accuracy: {accuracy:.2f}%")

typing_test()