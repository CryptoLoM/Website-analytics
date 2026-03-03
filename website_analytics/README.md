# Website Product Analytics CLI

A high-performance CLI application designed to analyze user behavior across two separate days of website activity. The tool identifies users who visited the site on both days and discovered at least one new product on the second day.

## Features
- Fast CSV processing using Python's native `csv` module.
- Memory-efficient data handling using hash sets.
- Detailed execution time tracking.

## Efficiency & Big O Notation

The solution is optimized for speed and can handle large datasets.

### Time Complexity: $O(N + M)$
- **Reading Data:** We traverse each file exactly once. If `day1.csv` has $N$ rows and `day2.csv` has $M$ rows, the reading phase is $O(N + M)$.
- **Lookups:** We use Python `set` structures (hash tables) for storing user IDs and user-product pairs. Checking if an item exists in a set takes $O(1)$ on average.
- **Intersection:** Set intersection performance is $O(\min(len1, len2))$, which remains linear.
- **Overall:** The total time complexity is linear, **$O(N + M)$**, making it the most efficient approach for this type of task.

### Space Complexity: $O(N)$
- We store unique user IDs and unique `user_product` strings from the first day in memory. In the worst case (all visits are unique), the space complexity is proportional to the number of rows in the first file, **$O(N)$**.



---

## How to Run

### 1. Prerequisites
Ensure you have Python 3.x installed.

### 2. Input File Format
The program expects two CSV files with the following header structure:
`user_id,product_id,timestamp`

### 3. Execution
Run the application via terminal by passing the paths to your CSV files:

```bash
python main.py day1.csv day2.csv
```
## Example


### `day1.csv`
```csv
user_id,product_id,timestamp
1,laptop,2026-03-01T10:00:00
2,phone,2026-03-01T11:00:00
```
### `day2.csv`

```csv
user_id,product_id,timestamp
1,laptop,2026-03-02T09:00:00
1,mouse,2026-03-02T10:00:00
```
### Output
```
Users found: 1
1
Execution time: 0.0003 sec