

from collections import Counter



# 1. 

def longest_consecutive(nums):
    """Длина самой длинной цепочки значений x, x+1, x+2, ...

    Кладём числа в множество (дубликаты схлопываются сами). Цепочку
    начинаем считать только с числа x, для которого нет x-1, поэтому
    каждый элемент посещается не более двух раз.
    Время: O(n), память: O(n).
    """
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:          # x — начало цепочки
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


# 2. 

def three_sum(nums):
    """Все уникальные тройки [a, b, c] с a + b + c = 0.

    Сортируем массив, фиксируем первый элемент и ищем пару двумя
    указателями. Дубликаты пропускаем и для первого элемента, и для
    пары, поэтому одинаковые тройки не попадают в ответ.
    Время: O(n^2), память: O(1) без учёта ответа.
    """
    nums = sorted(nums)
    n = len(nums)
    result = []

    for i in range(n - 2):
        if nums[i] > 0:                 
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue                   

        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
    return result



# 3. 
def longest_two_types(items):
    """Максимальная длина непрерывного участка, где не более 2 разных значений.

    Скользящее окно со словарём количеств: расширяем правую границу,
    а пока в окне больше двух типов — сдвигаем левую.
    Время: O(n), память: O(1) (в словаре не больше трёх ключей).
    """
    counts = {}
    left = 0
    best = 0

    for right, x in enumerate(items):
        counts[x] = counts.get(x, 0) + 1
        while len(counts) > 2:
            y = items[left]
            counts[y] -= 1
            if counts[y] == 0:
                del counts[y]
            left += 1
        best = max(best, right - left + 1)
    return best



# 4.
def count_subarrays_with_sum(nums, k):
    """Количество непрерывных подмассивов с суммой k.

    Сумма nums[i..j] = prefix[j+1] - prefix[i]. Для каждой текущей
    префиксной суммы смотрим, сколько раз раньше встречалась сумма
    prefix - k. Отрицательные числа и нули не мешают (окно не двигаем).
    Начальное {0: 1} учитывает подмассивы, начинающиеся с нулевого индекса.
    Время: O(n), память: O(n).
    """
    seen = {0: 1}
    prefix = 0
    count = 0

    for x in nums:
        prefix += x
        count += seen.get(prefix - k, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return count



# 5.
def max_area(height):
    """Максимальная площадь контейнера из двух стенок.

    Два указателя с краёв. Площадь ограничена меньшей стенкой, поэтому
    сдвигать имеет смысл именно её: сдвиг большей стенки ширину уменьшит,
    а высоту увеличить не сможет.
    Время: O(n), память: O(1).
    """
    left, right = 0, len(height) - 1
    best = 0

    while left < right:
        h = min(height[left], height[right])
        best = max(best, h * (right - left))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best



# 6.
def min_window(source, target):
    """Самая короткая подстрока source, содержащая все символы target с кратностью.

    need[c] — сколько символов c ещё нужно (отрицательное значение = излишек
    в окне), missing — сколько символов всего ещё не хватает. Когда
    missing == 0, окно подходит: убираем лишнее слева, запоминаем длину,
    затем отбрасываем левый символ и продолжаем.
    Время: O(len(source) + len(target)), память: O(алфавит).
    """
    if len(target) > len(source):
        return ""

    need = Counter(target)
    missing = len(target)
    best_start, best_len = 0, float("inf")
    left = 0

    for right, ch in enumerate(source):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1

        if missing == 0:
            while need[source[left]] < 0:      
                need[source[left]] += 1
                left += 1

            if right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1

            need[source[left]] += 1            
            missing += 1
            left += 1

    return "" if best_len == float("inf") else source[best_start:best_start + best_len]



# Примеры из условия

def _normalize(triples):
    return sorted(sorted(t) for t in triples)


def run_examples():
    # 1
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0

    # 2
    assert _normalize(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([1, 2, -2, -1]) == []

    # 3
    assert longest_two_types([1, 2, 1]) == 3
    assert longest_two_types([0, 1, 2, 2]) == 3
    assert longest_two_types([1, 2, 3, 2, 2]) == 4
    assert longest_two_types([]) == 0

    # 4
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3

    # 5
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1

    # 6
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "aa") == ""
    assert min_window("AAABBC", "AABC") == "AABBC"

    print("Все примеры из условия пройдены.")


if __name__ == "__main__":
    run_examples()
