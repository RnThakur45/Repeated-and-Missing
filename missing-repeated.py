class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        n = len(grid)
        hashmap = {}
        actual_sum = 0
        repeated = -1

        for i in range(n):
            for j in range(n):
                val = grid[i][j]
                actual_sum += val

                if val in hashmap:
                    repeated = val
                else:
                    hashmap[val] = 1

        expected_sum = (n*n * (n*n + 1)) // 2
        missing = expected_sum - (actual_sum - repeated)

        return [repeated, missing]


if __name__ == "__main__":
    sample_grid = [
        [1, 2, 2],
        [3, 4, 5],
        [6, 7, 8]
    ]
    solution = Solution()
    missing_repeated = solution.findMissingAndRepeatedValues(sample_grid)
    print("Missing and Repeated Values:", missing_repeated)