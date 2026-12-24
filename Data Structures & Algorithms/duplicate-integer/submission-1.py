class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_nums = set(nums)
        tamanho_set = len(set_nums)
        tamanho_lista = len(nums)

        if tamanho_set != tamanho_lista:
            return True
        else:
            return False
        