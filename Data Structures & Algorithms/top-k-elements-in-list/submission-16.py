class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        "[0,1,2,3,0,0,0]"
        counts = {}
        for number in nums:
            counts[number] = 1 + counts.get(number, 0)

        freqList = [[] for _ in range(len(nums) + 1)]
        for number, count in counts.items():
            freqList[count].append(number)

        result = []
        for i in range(len(freqList) - 1, 0, -1):
            for num in freqList[i]:
                result.append(num)
                if len(result) == k:
                    return result
        return result

        """counts = {}
        for number in nums:
            counts[number] = 1 + counts.get(number, 0)

        sortedCounts = sorted(counts.items(), key=lambda p : p[1], reverse=True)
        return [key for key, value in sortedCounts][:k]  Total de esa línea: O(m) + O(k) = O(m): m de list comprehension que se recorre lista entera y k del slicing que copia k"

        "sorted(counts.items(), ...) no ordena los n números originales. Ordena counts.items(), que tiene una entrada por valor distinto, no por elemento del array. Si nums tiene repetidos, ese diccionario es más pequeño que n.

Dale nombre a eso: sea m el número de valores distintos (m = len(counts)). El coste real de la ordenación es O(m log m), no O(n log n)."""

