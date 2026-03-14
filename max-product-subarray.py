def compute_max_subarray(nums):
	max_p = 1
	min_p = 1
	res = nums[0]
	for int in nums:
		tmp = max_p * int
		max_p = max(int, min_p*int, max_p*int)
		min_p = min(tmp, min_p*int, int)
		max_p = max(res, max_p)
	return max_p  

if __name__ == "__main__":
	nums = [0, 10, 0]
	print(compute_max_subarray(nums))
