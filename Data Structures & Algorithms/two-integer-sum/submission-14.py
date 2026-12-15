class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i != j:
                    if nums[i] + nums[j] == target:
                        if i < j:
                            return [i, j]
                        else:
                            return [j,i]
        """
        missingVal = {}
        for i in range(len(nums)):
            neededVal = target - nums[i]
            
            # ¿Alguien me estaba buscando a MÍ?
            if nums[i] in missingVal:
                # Si alguien me buscaba, ese alguien guardó su índice aquí:
                indice_del_otro = missingVal[nums[i]]
                
                # Como el otro número pasó antes que yo, su índice siempre es menor.
                # Así que devuelvo primero el suyo y luego el mío.
                return [indice_del_otro, i]

            else:
                # Si nadie me buscaba, calculo lo que YO necesito y lo cuelgo en el tablón
                missingVal[neededVal] = i