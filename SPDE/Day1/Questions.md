Absolutely. And you're right about the question style: for SP, you shouldn't prepare by memorising standard exercises like reversing an array. You need to recognise the underlying algorithm when it's hidden inside a business scenario, a data-processing task, or a multi-condition problem.

I checked candidate-reported Infosys questions, coding experiences and a community-compiled question bank covering 2018–2026. Arrays, strings, hashing and DP feature prominently. Candidate reports also describe array + prefix-sum combinations and greedy/sliding-window twists.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub+3



**Important:** These are original practice questions designed around previously reported Infosys patterns. They are not claimed to be verbatim past-paper questions. I've deliberately left out the algorithm names and hints so you have to identify the pattern yourself.

# **Day 1 — 15 Infosys SP-style coding challenges**

5 Easy–Medium

7 Medium

3 Hard

Suggested practice: 2–3 hours initially, then review and optimise.

## **Section A — Easy to medium**

### **Q1. The Emergency Power Grid**



Easy–Medium

Arrays



A city has multiple power stations arranged in a line. Each station contributes or consumes electricity, represented by a positive or negative integer.

The city wants to identify the continuous stretch of stations that produces the highest net electricity output.

Given the contributions of N stations, find the maximum possible sum of any non-empty contiguous segment.

**Input**

```
8
-2 3 -1 5 -6 4 2 -1
```

**Output**

```
7
```

**Explanation:** The segment `[3, -1, 5]` produces 7 units.

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(-10^9 \leq A[i] \leq 10^9\\)

### **Q2. Transaction Anomaly Counter**



Medium

Arrays + hashing



A payment gateway records transaction amounts as integers. A continuous sequence of transactions is considered suspicious if its total equals exactly K.

Given N transaction amounts and K, count the number of contiguous sequences whose sum is exactly K.

Negative transaction amounts are possible.

**Input**

```
5
1 -1 1 2 -1
1
```

**Output**

```
5
```

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(-10^9 \leq A[i], K \leq 10^9\\)

### **Q3. Employee Productivity Window**



Medium

Prefix sums + hashing



A company tracks the daily productivity score of an employee. Positive values indicate above-target performance, while negative values indicate below-target performance.

Find the **maximum number of consecutive days** for which the total productivity score equals exactly K.

If no such interval exists, print `0`.

**Input**

```
6
2 -1 2 1 -2 3
3
```

**Output**

```
3
```

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- Values may be negative, zero or positive.

### **Q4. Cloud Storage Replication**



Easy–Medium

Arrays



A cloud platform stores N server load values.

For each server, calculate the product of the load values of every other server. The server's own load must be excluded.

You are not allowed to use division.

Print the resulting array.

**Input**

```
4
1 2 3 4
```

**Output**

```
24 12 8 6
```

**Constraints**

- \\(2 \leq N \leq 10^5\\)
- \\(0 \leq A[i] \leq 100\\)
- Handle zero values correctly.

### **Q5. Warehouse Dispatch Optimisation**



Medium

Sliding window



A warehouse receives packages throughout the day. Each package has a positive weight.

The dispatch team must select a continuous sequence of packages whose combined weight is at least S.

Find the minimum number of consecutive packages needed.

If no such sequence exists, print `-1`.

**Input**

```
6
2 3 1 2 4 3
7
```

**Output**

```
2
```

**Explanation:** Packages weighing `[4, 3]` meet the requirement with only two packages.

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(1 \leq A[i] \leq 10^9\\)

## **Section B — Medium**

### **Q6. Network Traffic Peak**



Medium

Sliding window



A network monitoring system records incoming traffic every minute.

The monitoring team wants to identify the highest total traffic received during any continuous period of exactly K minutes.

Given N traffic readings and K, output the maximum sum over all windows of size K.

**Input**

```
7
4 2 7 1 8 3 5
3
```

**Output**

```
17
```

**Explanation:** The window `[8, 3, 5]` has the maximum sum of 16, while `[7, 1, 8]` sums to 16 too. The actual maximum is 16.

Correction to the example's expected output: the correct output is 16.

**Constraints**

\- \\(1 \leq K \leq N \leq 2 \times 10^5\\)

### **Q7. Secure Username Validator**



Medium

Strings + hashing



A registration system rejects usernames containing repeated characters within a continuous section.

For a given username S, find the length of its longest contiguous substring containing no repeated characters.

Uppercase and lowercase letters are considered different.

**Input**

```
abcaabcd
```

**Output**

```
4
```

**Explanation:** The longest valid substring is `abcd`.

**Constraints**

- \\(1 \leq |S| \leq 2 \times 10^5\\)
- S contains printable English letters and digits.

### **Q8. Live Inventory Monitoring**



Medium

Sliding window + hashing



An e-commerce platform records the product ID sold in each transaction.

For every continuous block of K transactions, management wants to know how many different products were sold.

Output the number of distinct product IDs for every window of size K.

**Input**

```
7
1 2 1 3 4 2 3
4
```

**Output**

```
3 4 4 3
```

**Constraints**

- \\(1 \leq K \leq N \leq 2 \times 10^5\\)
- \\(1 \leq A[i] \leq 10^9\\)

### **Q9. Server Recovery Sequence**



Medium

Hashing + sets



A data centre receives server IDs from different locations. Some IDs are duplicated, and the IDs arrive in random order.

The system needs to identify the longest sequence of consecutive server IDs present in the data, regardless of their original positions.

Find the length of the longest such sequence.

**Input**

```
9
100 4 200 1 3 2 2 5 6
```

**Output**

```
6
```

**Explanation:** The consecutive sequence is `1, 2, 3, 4, 5, 6`.

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(-10^9 \leq A[i] \leq 10^9\\)

### **Q10. Fraudulent Pair Detection**



Medium

Two pointers / hashing



A banking system receives a list of transaction amounts. An alert is triggered if two transactions from different positions add up to exactly a target amount T.

Determine whether such a pair exists.

You cannot use the same transaction twice, even if its amount is equal to T.

Print `YES` if a valid pair exists, otherwise `NO`.

**Input**

```
5
3 8 4 2 9
11
```

**Output**

```
YES
```

**Explanation:** The amounts 3 and 8 form a valid pair.

**Constraints**

- \\(2 \leq N \leq 2 \times 10^5\\)
- \\(-10^9 \leq A[i], T \leq 10^9\\)

### **Q11. Rainwater Collection System**



Medium–Hard

Two pointers



A construction company builds a series of vertical barriers. Each barrier has a height represented by an integer.

After rainfall, water gets trapped between the barriers.

Given the heights, calculate the total amount of water that can be stored. Each barrier has a width of one unit.

**Input**

```
6
4 2 0 3 2 5
```

**Output**

```
9
```

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(0 \leq A[i] \leq 10^9\\)

### **Q12. Stock Portfolio Volatility**



Medium–Hard

Arrays



An investor tracks daily stock price changes rather than actual prices.

A positive value indicates an increase and a negative value indicates a decrease.

The investor wants to find the consecutive period that produces the maximum multiplication of daily change factors.

Given N integers, find the maximum product of any non-empty contiguous subarray.

**Input**

```
5
2 3 -2 4 -1
```

**Output**

```
48
```

**Explanation:** The product of `[2, 3, -2, 4, -1]` is 48.

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(-10 \leq A[i] \leq 10\\)

## **Section C — Harder variations**

### **Q13. Customer Behaviour Analysis**



Hard

Variable sliding window + hashing



An online platform records customer actions using lowercase characters:

- `a` = viewed product
- `b` = added to cart
- `c` = purchased
- Other characters represent other actions.

The analytics team wants to find the longest continuous activity sequence containing **at most K distinct action types**.

Given the activity string S and integer K, output the maximum possible length.

**Input**

```
aabacbebebe
2
```

**Output**

```
6
```

**Explanation:** The substring `bebebe` contains two distinct action types and has length 6.

**Constraints**

- \\(1 \leq |S| \leq 2 \times 10^5\\)
- \\(1 \leq K \leq 26\\)

### **Q14. Circular Electricity Distribution**



Hard

Advanced arrays



A city has N electricity stations arranged in a circular network.

Each station contributes or consumes electricity, represented by positive or negative integers.

The city can choose any continuous sequence of stations. Since the network is circular, a sequence may begin near the end of the array and continue from the beginning.

Find the maximum possible sum of a non-empty circular contiguous segment.

**Input**

```
7
8 -1 3 4 -6 2 1
```

**Output**

```
17
```

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(-10^9 \leq A[i] \leq 10^9\\)

### **Q15. XOR-Based Security Audit**



Hard

Prefix processing + hashing



A security system generates a sequence of integer access codes.

A continuous sequence is considered valid if the bitwise XOR of all its elements equals exactly K.

Count the total number of valid non-empty continuous sequences.

**Input**

```
5
4 2 2 6 4
6
```

**Output**

```
4
```

**Constraints**

- \\(1 \leq N \leq 2 \times 10^5\\)
- \\(0 \leq A[i], K \leq 10^9\\)

## **7. How to approach this assessment**

Don't look up solutions. For each question:

1. Understand the problem and identify the pattern.
2. Think of a brute-force approach first.
3. Work out why brute force may be too slow.
4. Develop an optimised approach.
5. Code in Python using standard input.
6. Test edge cases and calculate complexity.

**Suggested time limits:**

| Difficulty  | Time target |
| ----------- | ----------- |
| Easy–Medium | 10–15 min   |
| Medium      | 15–25 min   |
| Medium–Hard | 25–35 min   |
| Hard        | 35–45 min   |

## **Your submission format**

Send your answers in batches of five. Use this template:

```
# Q1. Emergency Power Grid# Input:# Output:# Your solution here# Q2. Transaction Anomaly Counter# Input:# Output:# Your solution here# Q3. Employee Productivity Window# Input:# Output:# Your solution here# Q4. Cloud Storage Replication# Input:# Output:# Your solution here# Q5. Warehouse Dispatch Optimisation# Input:# Output:# Your solution here
```

I'll evaluate each solution like an assessment reviewer: correctness, edge cases, complexity, optimisation and hidden-test readiness.

**One rule:** Don't sacrifice problem-solving practice by reading solutions too early. Even if you get stuck, show me your approach first.

Useful references for the style and reported question patterns: [Official Infosys sample coding assessment](https://rec-test.infosys.com/iwa-web/public/instructions/Sample_Test_SP_DSE.pdf?utm_source=chatgpt.com) · [Candidate's Power Programmer assessment experience](https://www.geeksforgeeks.org/interview-experiences/infosys-bridge-program-power-programmer-interview-experience-wave-23/?utm_source=chatgpt.com) · [Community Infosys question bank](https://github.com/milinkanu/infosys-qb/blob/main/README.md?utm_source=chatgpt.com).