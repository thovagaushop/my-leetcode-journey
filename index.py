def calculate(employess, id: int):
    if len(employess) == 0:
        return 0
    managers = {}
    
    for i, val, subs in employess:
        managers[i] = (val, subs)
    # res = 0
    def dfs(eid):
        res = 0
        res += managers[eid][0]
        print("Res: ", res)
        
        for s in managers[eid][1]:
            res += dfs(s)
        return res
    
    return dfs(id)

def main():
    input = [
        [1, 5, [2, 3]],
        [2, 3, []],
        [3, 3, []],
    ]
    
    input2 = [
    ]
    
    input3 = [
        [1, 5, [2, 3]], # n
        [2, 1, [3, 4]],
        [3, 3, []],
        [4, 4, []]
    ]
    id = 1
    print("Result: ", calculate(input, id))
    print("Result 2: ", calculate(input2, id))
    print("Result 3: ", calculate(input3, id))
    
if __name__ == "__main__":
    main()
    
# Space complexity O(n)
# Time complexity O(n2)