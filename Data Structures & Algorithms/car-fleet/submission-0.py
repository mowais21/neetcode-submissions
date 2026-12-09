class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # a car can only catch-up to another if it can possibly reach it before the end
        # we need to start with the car closest to the target, then work backward

        numCars = len(position)
        
        carMetadata = [] # stores a tuple of [position, speed]

        for i in range(numCars):
            carMetadata.append([position[i], speed[i]])

        # print(carMetadata)
        carMetadata.sort(key=lambda x: x[0])
        # print(carMetadata)

        stack = []

        for i in range(numCars - 1, -1, -1):
            car = carMetadata[i]
            timeToTarget = (target - car[0]) / car[1]
            # print("car: ", car, ", timeToTarget: ", timeToTarget)

            if stack and timeToTarget <= stack[-1]:
                # Forms a fleet if it reaches the target before or at target
                continue
            else:
                # Would form a new fleet
                stack.append(timeToTarget)


        return len(stack)