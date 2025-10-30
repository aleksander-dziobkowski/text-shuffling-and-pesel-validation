import random
def shuffle_word(word):
        if len(word) <= 3:
            return word
        middle = list(word[1:-1])
        random.shuffle(middle)
        return word[0] + ''.join(middle) + word[-1]
    
def process_text(text):
    words = text.split()
    mixed_words = [shuffle_word(word) for word in words]
    return ' '.join(mixed_words)