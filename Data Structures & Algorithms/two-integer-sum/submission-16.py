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
        vistos = {}  # Guardaremos {numero: indice}
        
        for i in range(len(nums)):
            necesito = target - nums[i]
            
            # ¿El número que necesito ya está en el diccionario?
            if necesito in vistos:
                return [vistos[necesito], i]
                
            # Si no, me guardo a mí mismo para los que vengan después
            vistos[nums[i]] = i