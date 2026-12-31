Number of Distinct Islands
Solved
Difficulty: MediumAccuracy: 62.29%Submissions: 147K+Points: 4Average Time: 20m
Given a grid grid[][] of size n × m, consisting of characters ‘L’ and ‘W’, where ‘L’ represents land and ‘W’ represents water, find the number of distinct islands in the grid. An island is a group of one or more land cells connected horizontally or vertically.

Two islands are considered distinct if their shapes are different.
Two islands have the same shape if one can be translated to match the other exactly. Rotation and reflection are not allowed.
Examples :

Input: grid[][] = [['L', 'W', 'W'], ['W', 'W', 'L'], ['L', 'W', 'W']]
Output: 1
Explanation: The grid contains three islands. All these islands have the same shape (a 1 × 1 block of land), so they are counted as a single distinct island.

<img width="160" height="159" alt="image" src="https://github.com/user-attachments/assets/d7fb0cdf-6f91-4881-bd46-742944ded740" />
