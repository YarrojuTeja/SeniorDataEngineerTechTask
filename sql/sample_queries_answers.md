
# JSONPlaceholder ETL – SQL Query Answers

## Q1. Top 5 users with the longest posts

**Approach:** Ranked users based on the maximum length of their individual post bodies, excluding titles.

| User ID | User Name | Longest Post Length |
|---:|---|---:|
| 2 | Ervin Howell | 225 |
| 7 | Kurtis Weissnat | 218 |
| 10 | Clementina DuBuque | 215 |
| 4 | Patricia Lebsack | 212 |
| 1 | Leanne Graham | 206 |

## Q2. Average post length for the top 5 users

**Approach:** Calculated the average length of all posts belonging to the five users identified in Q1. The calculation includes both title and body, including the separating space.

| User ID | User Name | Average Post Length |
|---:|---|---:|
| 4 | Patricia Lebsack | 218.40 |
| 2 | Ervin Howell | 203.90 |
| 7 | Kurtis Weissnat | 201.90 |
| 1 | Leanne Graham | 199.30 |
| 10 | Clementina DuBuque | 191.10 |

## Q3. Day of the week with the most lengthy posts

**Approach:** Generated a mock date by adding each post ID as a day offset to January 1, 1970 (Unix epoch). Counted posts classified as `lengthy` for each weekday.

| Day of Week | Lengthy Post Count |
|---|---:|
| Wednesday | 12 |

**Conclusion:** Wednesday has the highest number of lengthy posts in the dataset, with 12 posts.
