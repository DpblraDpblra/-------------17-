# что импортируем?
import pytest
from string_utils import count_vowels
# что еще импортируем?


class TestVowels:

    def test_lower(self):
        assert count_vowels('aaabbbaaa') == 6

    def test_upper(self):
        assert count_vowels('AAABBBAAA') == 6

    def test_kir(self):
        assert count_vowels('ИИИЛЛЛИИИ') == 6

    def test_not_str(self):
        assert count_vowels([1, 2, 3]) == 0
        
# как нам использовать особенности pytest искать тесты?
