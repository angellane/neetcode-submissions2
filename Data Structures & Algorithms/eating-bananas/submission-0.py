class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        #[1, 4, 3, 2] h = 9, k = banana eating rate

        speed = 1
        while True:
            totalTime = 0
            for pile in piles:
                totalTime += (pile + speed - 1) // speed #math.ceil() as an alternative to this (rounding up, we can't eat 0.2 of a banana)
            
            if totalTime <= h:
                return speed
            speed += 1
        return speed
        