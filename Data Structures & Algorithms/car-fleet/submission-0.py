class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]
        cars=list(zip(position,speed))
        cars.sort(reverse=True)
        for p,s in cars:
            hours=(target-p)/s
            if not len(stack):
                stack.append(hours)
            elif hours>stack[len(stack)-1]:
                stack.append(hours)
            else: pass
        return len(stack)
