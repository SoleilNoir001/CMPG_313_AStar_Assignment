# CMPG 313 - A* Search Algorithm Practical

##  Project Description
This project demonstrates the implementation of the A* Search Algorithm to solve a Truck Logistics Route Optimization problem. The goal is to find the most efficient (lowest cost) route from a starting node to a destination node in a weighted graph representing towns in the Mahikeng local municipality.

---

##  Problem Overview
A logistics company wants to optimize truck delivery routes to reduce travel cost and improve efficiency. The A* algorithm is used to calculate the optimal path using:

- **g(n)** = actual travel cost between nodes  
- **h(n)** = heuristic estimate (traffic values per city)  
- **f(n) = g(n) + h(n)**

---

##  Algorithm Used
- A* Search Algorithm
- Priority Queue (heapq) for node selection
- Graph-based pathfinding

---

##  Files Included
- `A_star_search.py` → Main implementation of A* algorithm  
- `A_star_search_testcase.py` → Runs the algorithm and simulates truck movement  
- Screenshots → Step-by-step debugging and final output

---

##  Goal
Find the optimal route from:
**Disaneng → Coligny**

---

##  Output Example
- Visited Nodes Order
- Optimal Path
- Total Cost (e.g. 110)

---

##  How to Run
1. Open terminal in project folder  
2. Run:
```bash
python A_star_search_testcase.py
