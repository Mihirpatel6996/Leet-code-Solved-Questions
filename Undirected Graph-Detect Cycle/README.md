Undirected Graph Cycle
Difficulty: MediumAccuracy: 30.13%Submissions: 802K+Points: 4Average Time: 20m
Given an undirected graph with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.

Return true if the graph contains a cycle; otherwise, return false.

Note: The graph may consist of multiple connected components.

Examples:

Input: adj[][] = [[1, 2], [0, 2], [0, 1, 3], [2]]

<img width="653" height="589" alt="image" src="https://github.com/user-attachments/assets/fcc40f3e-0054-44bd-a029-02cb3e9b7a74" />

Output: true
Explanation: 

1 -> 2 -> 0 -> 1 is a cycle.
