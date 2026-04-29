# string_utils.py — модуль для работы со строками
def count_vowels(s):
    """Считает гласные в строке."""
    
    if not isinstance(s , str):
        return 0
    
    vowels = "aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count

def reverse_words(text):
    """Разворачивает порядок слов."""
    words = text.split()
    words.reverse()
    return " ".join(words)

def is_palindrome(s):
    """Проверяет, является ли строка палиндромом."""
    s = s.lower()
    return s == s[::-1]

def remove_duplicates(s):
    """Удаляет повторяющиеся символы, сохраняя порядок."""
    seen = set()
    result = ""
    for ch in s:
        if ch not in seen:
            result += ch
            seen.add(ch)
    return result
