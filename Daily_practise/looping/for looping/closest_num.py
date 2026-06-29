class Closesttozero:
    def solution(self,arr):
        closest = arr[0]

        for num in arr:
            if num < abs(closest):
                closest =  num

        if closest < 0 and abs(closest) in arr:
            print(abs(closest))
        else:
            print(closest)

cls = Closesttozero()
cls.solution([2,-1,1,3])