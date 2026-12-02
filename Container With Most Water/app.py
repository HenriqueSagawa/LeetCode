class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        maior = 0

        esquerda = 0
        direita = len(height) - 1

        while esquerda < direita:
            area = (direita - esquerda) * min(height[esquerda], height[direita])
            if area > maior:
                maior = area

            if height[esquerda] < height[direita]:
                esquerda += 1
            else:
                direita -= 1

        return maior