package main

import "fmt"

func mean(nums []int) float64 {
	if len(nums) == 0 {
		return 0
	}
	sum := 0
	for _, n := range nums {
		sum += n
	}
	return float64(sum) / float64(len(nums))
}

func max(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	m := nums[0]
	for _, n := range nums[1:] {
		if n > m {
			m = n
		}
	}
	return m
}

func min(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	m := nums[0]
	for _, n := range nums[1:] {
		if n < m {
			m = n
		}
	}
	return m
}

func main() {
	nums := []int{2, 4, 6}
	fmt.Printf("mean(%v)=%.1f\n", nums, mean(nums))
	fmt.Printf("max(%v)=%d\n", nums, max(nums))
	fmt.Printf("min(%v)=%d\n", nums, min(nums))

	// Edge cases
	empty := []int{}
	fmt.Printf("\nmean(%v)=%.1f\n", empty, mean(empty))
	fmt.Printf("max(%v)=%d\n", empty, max(empty))
	fmt.Printf("min(%v)=%d\n", empty, min(empty))

	negatives := []int{-5, 0, 5, 10, -3}
	fmt.Printf("\nmean(%v)=%.1f\n", negatives, mean(negatives))
	fmt.Printf("max(%v)=%d\n", negatives, max(negatives))
	fmt.Printf("min(%v)=%d\n", negatives, min(negatives))
}
